import os
import re
import sqlite3
from flask import session as flask_session


def _default_db_path() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    parent = os.path.dirname(here)
    grandparent = os.path.dirname(parent)
    candidates = [
        os.path.join(here, "govassist.db"),
        os.path.join(here, "schemes.db"),
        os.path.join(here, "app.db"),
        os.path.join(parent, "govassist.db"),
        os.path.join(grandparent, "govassist.db"),
        "govassist.db",
        "schemes.db",
        "app.db",
        "database.db",
    ]
    for path in candidates:
        if path and os.path.exists(path):
            return path
    return candidates[0]


def _normalize_lang(lang: str | None, fallback_text: str = "") -> str:
    if lang:
        val = str(lang).strip().lower()
        if val in ("ta", "tam", "tamil"):
            return "ta"
        if val in ("tanglish", "ta-latn", "ta_en", "thanglish"):
            return "tanglish"
        if val in ("en", "eng", "english"):
            return "en"
    return detect_language(fallback_text)


def detect_language(text: str) -> str:
    """Detect Tamil ('ta'), Tanglish ('tanglish'), or English ('en')."""
    if re.search(r"[\u0B80-\u0BFF]", text or ""):
        return "ta"

    lowered = (text or "").lower()
    tanglish_markers = {
        "enna", "epdi", "eppadi", "sollunga", "sollu", "venum", "vendum",
        "irukka", "iruka", "kidaikkum", "kidaikuma", "pannanum", "panradhu",
        "yaarukku", "yarukku", "indha", "andha", "panni", "kudunga",
        "theriyuma", "solla", "scheme", "eligibility", "documents", "apply",
        "palan", "thakuthi", "taguthi", "aavanam", "aavangal"
    }
    english_markers = {
        "what", "who", "how", "is", "are", "the", "for", "can", "i",
        "apply", "documents", "benefit", "benefits", "eligible", "compare",
        "age", "income", "limit", "website", "portal"
    }
    words = re.findall(r"[a-z]+", lowered)
    ta_hits = sum(1 for w in words if w in tanglish_markers)
    en_hits = sum(1 for w in words if w in english_markers)

    if ta_hits >= 2 and ta_hits >= en_hits:
        return "tanglish"
    if ta_hits == 1 and en_hits == 0:
        return "tanglish"
    return "en"


def load_schemes(db_path: str | None = None) -> list[dict]:
    """Load and normalize scheme records from SQLite without mutating existing records."""
    path = db_path or _default_db_path()
    schemes: list[dict] = []
    if not path or not os.path.exists(path):
        return schemes

    conn = sqlite3.connect(path)
    try:
        cur = conn.cursor()
        cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [r[0] for r in cur.fetchall()]
        scheme_tables = [t for t in tables if "scheme" in t.lower()]

        for tbl in scheme_tables:
            cur.execute(f"PRAGMA table_info({tbl})")
            cols = [c[1] for c in cur.fetchall()]
            if not cols:
                continue
            cur.execute(f"SELECT * FROM {tbl}")
            for r in cur.fetchall():
                row = {cols[i]: r[i] for i in range(min(len(cols), len(r)))}
                name = (
                    row.get("name_en")
                    or row.get("name")
                    or row.get("scheme_name")
                    or row.get("title")
                    or (str(r[1]) if len(r) > 1 else "")
                )
                category = row.get("category") or row.get("sector") or (str(r[2]) if len(r) > 2 else "General")
                level = row.get("level") or row.get("govt_level") or (str(r[3]) if len(r) > 3 else "State")
                benefit = row.get("benefit") or row.get("benefits") or (str(r[5]) if len(r) > 5 else "")
                eligibility = row.get("eligibility") or row.get("eligibility_criteria") or ""
                age_limit = row.get("age_limit") or row.get("min_age") or ""
                income_limit = row.get("income_limit") or row.get("max_income") or ""
                documents = row.get("documents") or row.get("required_documents") or ""
                portal_url = row.get("official_url") or row.get("portal_url") or row.get("website") or ""

                clean_name = str(name or "").strip()
                if clean_name:
                    schemes.append({
                        "id": str(row.get("id") or (r[0] if len(r) > 0 else "")).strip(),
                        "name": clean_name,
                        "category": str(category or "General").strip(),
                        "level": str(level or "State").strip(),
                        "benefit": str(benefit or "").strip(),
                        "eligibility": str(eligibility or "").strip(),
                        "age_limit": str(age_limit if age_limit is not None else "").strip(),
                        "income_limit": str(income_limit if income_limit is not None else "").strip(),
                        "documents": str(documents or "").strip(),
                        "portal_url": str(portal_url or "").strip(),
                    })
    finally:
        conn.close()

    unique: list[dict] = []
    seen = set()
    for s in schemes:
        key = s["name"].lower()
        if key not in seen:
            seen.add(key)
            unique.append(s)
    return unique


def match_schemes(query: str, schemes: list[dict]) -> list[dict]:
    """Match only the scheme(s) explicitly referenced in the user query."""
    q = (query or "").lower()
    q_tokens = [t for t in re.sub(r"[^a-z0-9\s]", " ", q).split() if len(t) > 2]
    stop_tokens = {"scheme", "yojana", "thittam", "tn", "pm", "for", "and", "the", "with"}

    matched: list[dict] = []
    for s in schemes:
        name_l = s["name"].lower()
        name_tokens = [t for t in re.sub(r"[^a-z0-9\s]", " ", name_l).split() if len(t) > 2]
        meaningful = [t for t in name_tokens if t not in stop_tokens]

        if name_l and name_l in q:
            matched.append(s)
            continue
        if meaningful and all(tok in q_tokens for tok in meaningful):
            matched.append(s)
            continue
        if len(meaningful) >= 2 and sum(1 for tok in meaningful if tok in q_tokens) >= 2:
            matched.append(s)
    return matched


def _is_comparison(query: str) -> bool:
    q = (query or "").lower()
    return any(w in q for w in ["compare", "comparison", "difference", "vs", "versus", "oppidu"])


def _is_followup(query: str) -> bool:
    q = (query or "").lower().strip()
    phrases = [
        "what is the benefit", "what are the benefits", "benefit enna", "palan enna",
        "who is eligible", "who can apply", "yaarukku kidaikkum", "yarukku kidaikkum", "eligibility enna",
        "how can i apply", "how to apply", "epdi apply", "eppadi apply", "apply panradhu epdi",
        "what documents are required", "required documents", "documents enna", "enna documents",
        "age limit", "income limit", "official website", "website enna"
    ]
    return any(p in q for p in phrases) and len(q.split()) <= 8


def _detect_focus(query: str) -> str:
    q = (query or "").lower()
    if any(k in q for k in ["benefit", "palan", "amount", "stipend", "kidaikkum"]):
        return "benefit"
    if any(k in q for k in ["eligib", "thakuthi", "taguthi", "age", "income", "yaarukku", "yarukku"]):
        return "eligibility"
    if any(k in q for k in ["document", "aavanam", "aavangal", "proof", "certificate"]):
        return "documents"
    if any(k in q for k in ["apply", "vinappam", "portal", "website", "url", "link"]):
        return "apply"
    return "all"


def _format_scheme(s: dict, lang: str, focus: str = "all") -> str:
    if lang == "ta":
        na = "தகவல் கிடைக்கவில்லை (அதிகாரப்பூர்வ இணையதளத்தில் சரிபார்க்கவும்)"
    elif lang == "tanglish":
        na = "Database-la info illa (official website-la check pannunga)"
    else:
        na = "Not specified in database (verify on official portal)"

    benefit = s["benefit"] or na
    eligibility = s["eligibility"] or na
    age_lim = s["age_limit"] or na
    inc_lim = s["income_limit"] or na
    docs = s["documents"] or na
    url = s["portal_url"] or na

    if lang == "ta":
        if focus == "benefit":
            return f"### {s['name']}\n* **பயன்கள்:** {benefit}"
        if focus == "eligibility":
            return f"### {s['name']}\n* **தகுதி:** {eligibility}\n* **வயது வரம்பு:** {age_lim}\n* **வருமான வரம்பு:** {inc_lim}"
        if focus == "documents":
            return f"### {s['name']}\n* **தேவையான ஆவணங்கள்:** {docs}"
        if focus == "apply":
            return (
                f"### {s['name']} - விண்ணப்பிக்கும் முறை\n"
                f"* **படி 1:** தகுதி மற்றும் தேவையான ஆவணங்களை உறுதி செய்யவும்.\n"
                f"* **படி 2:** அதிகாரப்பூர்வ இணையதளத்தில் விண்ணப்பத்தை சமர்ப்பிக்கவும்.\n"
                f"* **அதிகாரப்பூர்வ இணையதளம்:** {url}"
            )
        return (
            f"### {s['name']}\n"
            f"* **பயன்கள்:** {benefit}\n"
            f"* **தகுதி:** {eligibility}\n"
            f"* **வயது வரம்பு:** {age_lim}\n"
            f"* **வருமான வரம்பு:** {inc_lim}\n"
            f"* **தேவையான ஆவணங்கள்:** {docs}\n"
            f"* **விண்ணப்பிக்கும் முறை:** அதிகாரப்பூர்வ இணையதளம் மூலம் விண்ணப்பிக்கவும்.\n"
            f"* **அதிகாரப்பூர்வ இணையதளம்:** {url}"
        )

    if lang == "tanglish":
        if focus == "benefit":
            return f"### {s['name']}\n* **Benefits:** {benefit}"
        if focus == "eligibility":
            return f"### {s['name']}\n* **Eligibility:** {eligibility}\n* **Age Limit:** {age_lim}\n* **Income Limit:** {inc_lim}"
        if focus == "documents":
            return f"### {s['name']}\n* **Required Documents:** {docs}"
        if focus == "apply":
            return (
                f"### {s['name']} - Epdi Apply Panradhu\n"
                f"* **Step 1:** Ungal eligibility matrum documents ready-ah irukka-nu check pannunga.\n"
                f"* **Step 2:** Official website-la details fill panni apply pannunga.\n"
                f"* **Official Website:** {url}"
            )
        return (
            f"### {s['name']}\n"
            f"* **Benefits:** {benefit}\n"
            f"* **Eligibility:** {eligibility}\n"
            f"* **Age Limit:** {age_lim}\n"
            f"* **Income Limit:** {inc_lim}\n"
            f"* **Required Documents:** {docs}\n"
            f"* **How to Apply:** Official website moolama apply pannunga.\n"
            f"* **Official Website:** {url}"
        )

    if focus == "benefit":
        return f"### {s['name']}\n* **Benefits:** {benefit}"
    if focus == "eligibility":
        return f"### {s['name']}\n* **Eligibility:** {eligibility}\n* **Age Limit:** {age_lim}\n* **Income Limit:** {inc_lim}"
    if focus == "documents":
        return f"### {s['name']}\n* **Required Documents:** {docs}"
    if focus == "apply":
        return (
            f"### {s['name']} - Application Steps\n"
            f"* **Step 1:** Confirm eligibility and keep required documents ready.\n"
            f"* **Step 2:** Submit your application through the official portal.\n"
            f"* **Official Website:** {url}"
        )
    return (
        f"### {s['name']}\n"
        f"* **Benefits:** {benefit}\n"
        f"* **Eligibility:** {eligibility}\n"
        f"* **Age Limit:** {age_lim}\n"
        f"* **Income Limit:** {inc_lim}\n"
        f"* **Required Documents:** {docs}\n"
        f"* **How to Apply:** Apply via the official application portal.\n"
        f"* **Official Website:** {url}"
    )


def process_chat_message(
    message: str,
    session_state: dict | None = None,
    db_path: str | None = None,
    lang: str | None = None,
) -> str:
    """Main entry point for generating scheme-accurate chatbot responses."""
    target = session_state if session_state is not None else flask_session
    text = (message or "").strip()
    resolved_lang = _normalize_lang(lang, text)
    schemes = load_schemes(db_path)

    if not text:
        if resolved_lang == "ta":
            return "தயவுசெய்து உங்களுக்குத் தேவையான திட்டத்தின் பெயர் அல்லது கேள்வியை உள்ளிடவும்."
        if resolved_lang == "tanglish":
            return "Ungalukku vendiya scheme name illa kelvi-ah type pannunga."
        return "Please enter a scheme name or question."

    q_low = text.lower()
    if any(k in q_low for k in ["check my eligibility", "am i eligible", "eligible ah", "thakuthi check"]):
        has_age = bool(re.search(r"\b\d{1,2}\b", text))
        has_income = bool(re.search(r"\b\d{4,7}\b", text))
        if not (has_age and has_income):
            if resolved_lang == "ta":
                return (
                    "### கூடுதல் தகவல் தேவை\n"
                    "தகுதியைச் சரிபார்க்க கீழே உள்ள விவரங்களைத் தரவும்:\n"
                    "* **வயது**\n"
                    "* **மாநிலம்**\n"
                    "* **ஆண்டு குடும்ப வருமானம்**\n"
                    "* **தொழில் / கல்வி விவரம்**"
                )
            if resolved_lang == "tanglish":
                return (
                    "### Konjam details venum\n"
                    "Eligibility check panna indha details sollunga:\n"
                    "* **Age**\n"
                    "* **State**\n"
                    "* **Annual family income**\n"
                    "* **Occupation / Education**"
                )
            return (
                "### Needs More Information\n"
                "Please provide these details before checking eligibility:\n"
                "* **Age**\n"
                "* **State**\n"
                "* **Annual family income**\n"
                "* **Occupation / Education details**"
            )

    matched = match_schemes(text, schemes)
    focus = _detect_focus(text)

    if matched:
        if _is_comparison(text) and len(matched) >= 2:
            target["last_scheme_name"] = matched[0]["name"]
            return "\n\n---\n\n".join(_format_scheme(s, resolved_lang, focus="all") for s in matched)

        scheme_obj = matched[0]
        target["last_scheme_name"] = scheme_obj["name"]
        return _format_scheme(scheme_obj, resolved_lang, focus=focus)

    if _is_followup(text) and target.get("last_scheme_name"):
        prev = match_schemes(target["last_scheme_name"], schemes)
        if prev:
            return _format_scheme(prev[0], resolved_lang, focus=focus)

    if resolved_lang == "ta":
        return "இந்தத் திட்டம் குறித்த தகவல் database-ல் கிடைக்கவில்லை. தயவுசெய்து சரியான திட்டத்தின் பெயரைக் குறிப்பிடவும் அல்லது அதிகாரப்பூர்வ இணையதளத்தில் சரிபார்க்கவும்."
    if resolved_lang == "tanglish":
        return "Indha scheme pathi database-la info kidaikkala. Sariyana scheme name sollunga illa official website-la check pannunga."
    return "Information for this scheme was not found in the database. Please check the scheme name or verify on the official portal."


def get_chat_history(session_state: dict | None = None) -> list[dict]:
    """Return stored chat history list from session."""
    target = session_state if session_state is not None else flask_session
    history = target.get("chat_history")
    return history if isinstance(history, list) else []


def clear_chat_session(session_state: dict | None = None) -> None:
    """Clear chatbot conversation history and active scheme context."""
    target = session_state if session_state is not None else flask_session
    target.pop("last_scheme_name", None)
    target.pop("chat_history", None)
    if hasattr(target, "modified"):
        target.modified = True


def send_chat_message(
    message: str,
    session_state: dict | None = None,
    db_path: str | None = None,
    lang: str | None = None,
) -> str:
    """Send message, append to session history, and return assistant reply."""
    target = session_state if session_state is not None else flask_session
    reply = process_chat_message(
        message=message,
        session_state=target,
        db_path=db_path,
        lang=lang,
    )

    history = target.get("chat_history")
    if not isinstance(history, list):
        history = []
    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": reply})
    target["chat_history"] = history[-20:]
    if hasattr(target, "modified"):
        target.modified = True
    return reply