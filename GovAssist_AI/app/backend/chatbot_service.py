import json
import os
import re
import sqlite3
import threading
import uuid
from collections import OrderedDict
from datetime import datetime, timezone

import requests
from dotenv import load_dotenv

from db import DB_PATH

# Load environment variables from app/.env or project root .env without overwriting OS env
_BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
_APP_DIR = os.path.dirname(_BACKEND_DIR)
_ROOT_DIR = os.path.dirname(_APP_DIR)
load_dotenv(os.path.join(_APP_DIR, ".env"), override=False)
load_dotenv(os.path.join(_ROOT_DIR, ".env"), override=False)

DEFAULT_GEMINI_MODEL = "gemini-2.5-flash"
DEFAULT_GEMINI_TIMEOUT = 15
MAX_MESSAGE_LENGTH = 1000
MAX_HISTORY_TURNS = 20
MAX_SESSIONS = 500

_PLACEHOLDER_KEYS = {
    "",
    "your_gemini_api_key_here",
    "your-api-key",
    "replace_me",
    "changeme",
    "none",
    "null",
}

_SESSION_LOCK = threading.Lock()
_CHAT_SESSIONS = OrderedDict()

_TAMIL_CHAR_RE = re.compile(r"[\u0B80-\u0BFF]")

# Keyword groups for accurate DB retrieval across English & Tamil queries
_TOPIC_SYNONYMS = {
    "farmer": [
        "farmer", "agriculture", "crop", "kisan", "land", "patta", "irrigation", "soil",
        "விவசாய", "விவசாயி", "வேளாண்", "பயிர்", "நிலம்", "பாசனம்", "மண்",
    ],
    "student": [
        "student", "education", "scholarship", "college", "school", "study", "youth",
        "skill", "training", "pudhumai", "pudhalvan", "mudhalvan", "loan", "breakfast",
        "மாணவ", "மாணவி", "கல்வி", "உதவித்தொகை", "பள்ளி", "கல்லூரி", "திறன்", "படிப்பு",
    ],
    "women": [
        "women", "woman", "female", "girl", "mother", "maternity", "pregnant", "widow",
        "magalir", "mahila", "marriage", "sukanya", "bus", "ujjwala",
        "பெண்", "பெண்கள்", "மகளிர்", "தாய்", "மகப்பேறு", "கர்ப்பிணி", "விதவை", "திருமணம்",
    ],
    "income": [
        "low income", "low-income", "poor", "bpl", "ration", "antyodaya", "aay", "phh",
        "financial", "family", "income", "poverty",
        "குறைந்த வருமான", "வருமானம்", "ஏழை", "ரேஷன்", "குடும்ப அட்டை", "வறுமை",
    ],
    "senior": [
        "senior", "old age", "elderly", "pension", "oap", "retire", "60",
        "முதியோர்", "ஓய்வூதியம்", "வயதான", "பென்ஷன்",
    ],
    "health": [
        "health", "medical", "hospital", "insurance", "medicine", "doctor", "ayushman",
        "cmchis", "esanjeevani", "aushadhi",
        "மருத்துவ", "சுகாதார", "காப்பீடு", "மருந்து", "மருத்துவர்",
    ],
    "housing": [
        "house", "housing", "home", "awas", "pmay", "solar", "rooftop", "patta", "toilet",
        "வீடு", "வீட்டு", "குடியிருப்பு", "சூரிய", "சோலார்", "பட்டா",
    ],
    "business": [
        "business", "msme", "enterprise", "entrepreneur", "vendor", "artisan", "handicraft",
        "handloom", "mudra", "svanidhi", "vishwakarma", "unemployed", "job", "employment",
        "தொழில்", "வணிகம்", "கடன்", "வேலை", "வேலையில்லா", "கைவினை", "நெசவாளர்",
    ],
    "disability": [
        "disabled", "disability", "differently abled", "udid", "wheelchair", "hearing",
        "மாற்றுத்திறனாளி", "உடல் ஊனமுற்ற", "உதவி உபகரணம்",
    ],
    "child": [
        "child", "children", "anganwadi", "mid-day", "breakfast", "cares",
        "குழந்தை", "குழந்தைகள்", "சிறுவர்", "அங்கன்வாடி",
    ],
}

_STOP_WORDS = {
    "what", "which", "are", "the", "for", "and", "with", "any", "there", "is", "in",
    "available", "schemes", "scheme", "government", "govt", "how", "can", "who", "why",
    "do", "does", "did", "this", "that", "these", "those", "have", "has", "need", "required",
    "documents", "document", "docs", "apply", "application", "eligible", "eligibility",
    "qualify", "criteria", "rules", "missing", "please", "tell", "me", "about", "give",
    "show", "list", "all", "my", "am", "to", "of", "on", "a", "an", "or", "by", "be",
    "official", "link", "links", "portal", "website", "url", "process", "procedure",
    "instructions", "details", "info", "information", "explain", "check", "recommend",
    "relevant", "citizen", "citizens", "where", "when", "deadline", "last", "date",
    "என்ன", "எந்த", "திட்டம்", "திட்டங்கள்", "அரசு", "உள்ளன", "தேவை", "எப்படி",
}

_FOLLOWUP_DOC_KEYWORDS = [
    "document", "documents", "docs", "paperwork", "certificate", "proof", "needed",
    "ஆவணம்", "ஆவணங்கள்", "சான்றிதழ்", "தேவையான",
]
_FOLLOWUP_APPLY_KEYWORDS = [
    "apply", "application", "procedure", "process", "how to", "where to", "link", "url",
    "portal", "website", "register", "submit", "deadline", "last date",
    "விண்ணப்ப", "விண்ணப்பிக்க", "இணையதளம்", "முகவரி", "எங்கே", "எப்படி", "கடைசி தேதி",
]
_FOLLOWUP_ELIG_KEYWORDS = [
    "eligible", "eligibility", "qualify", "criteria", "rules", "why", "missing", "am i",
    "can i", "check my", "recommend", "personal", "for me",
    "தகுதி", "தகுதியான", "ஏன்", "விதிகள்", "பொருந்தும்", "எனக்கு",
]
_FOLLOWUP_STATUS_KEYWORDS = [
    "my application", "application status", "applied", "status tracker", "my status",
    "விண்ணப்ப நிலை", "நான் விண்ணப்பித்த",
]


def _get_api_config():
    """Return current Gemini API configuration from environment variables."""
    api_key = (os.getenv("GEMINI_API_KEY") or "").strip()
    model = (os.getenv("GEMINI_MODEL") or DEFAULT_GEMINI_MODEL).strip() or DEFAULT_GEMINI_MODEL
    try:
        timeout = int(os.getenv("GEMINI_TIMEOUT_SECONDS") or DEFAULT_GEMINI_TIMEOUT)
        if timeout <= 0:
            timeout = DEFAULT_GEMINI_TIMEOUT
    except (ValueError, TypeError):
        timeout = DEFAULT_GEMINI_TIMEOUT

    configured = bool(api_key) and api_key.lower() not in _PLACEHOLDER_KEYS
    return {
        "api_key": api_key if configured else "",
        "configured": configured,
        "model": model,
        "timeout": timeout,
    }


def detect_language(text, preferred="auto"):
    """Detect English ('en') or Tamil ('ta') based on preference and script."""
    pref = (preferred or "auto").strip().lower()
    if pref in ("en", "ta"):
        return pref
    if _TAMIL_CHAR_RE.search(text or ""):
        return "ta"
    return "en"


def _get_or_create_chat_state(flask_session):
    """Get or initialize bounded in-memory state for the active Flask session."""
    token = flask_session.get("chat_token")
    user_id = flask_session.get("user_id")
    if not token:
        token = uuid.uuid4().hex
        flask_session["chat_token"] = token

    with _SESSION_LOCK:
        state = _CHAT_SESSIONS.get(token)
        if state is None or state.get("user_id") != user_id:
            state = {
                "user_id": user_id,
                "messages": [],
                "discussed_scheme_ids": [],
                "chat_profile": {},
                "updated_at": datetime.now(timezone.utc).isoformat(),
            }
            _CHAT_SESSIONS[token] = state
        _CHAT_SESSIONS.move_to_end(token)
        while len(_CHAT_SESSIONS) > MAX_SESSIONS:
            _CHAT_SESSIONS.popitem(last=False)
        return token, state


def clear_chat_session(flask_session):
    """Clear conversation history for the current Flask session."""
    token = flask_session.get("chat_token")
    if not token:
        return
    with _SESSION_LOCK:
        _CHAT_SESSIONS.pop(token, None)


def get_chat_history(flask_session):
    """Return serialized conversation history and authorized profile status."""
    _, state = _get_or_create_chat_state(flask_session)
    with _SESSION_LOCK:
        messages = list(state.get("messages", []))
        discussed_ids = list(state.get("discussed_scheme_ids", []))
    has_profile = bool(flask_session.get("last_citizen_profile") or state.get("chat_profile"))
    return {
        "messages": messages,
        "discussed_scheme_ids": discussed_ids,
        "has_profile": has_profile,
        "ai_configured": _get_api_config()["configured"],
    }


def _load_all_schemes():
    """Fetch all verified schemes from SQLite in a read-only parameterized query."""
    conn = sqlite3.connect(DB_PATH)
    try:
        rows = conn.execute(
            "SELECT id, name_en, category, level, state, benefit, official_url, rules, documents FROM schemes ORDER BY id ASC"
        ).fetchall()
    finally:
        conn.close()

    schemes = []
    for row in rows:
        try:
            rules = json.loads(row[7]) if row[7] else {}
        except (ValueError, TypeError):
            rules = {}
        try:
            documents = json.loads(row[8]) if row[8] else []
        except (ValueError, TypeError):
            documents = []
        schemes.append({
            "id": row[0],
            "name_en": row[1] or "",
            "category": row[2] or "",
            "level": row[3] or "",
            "state": row[4] or "",
            "benefit": row[5] or "",
            "official_url": row[6] or "",
            "rules": rules if isinstance(rules, dict) else {},
            "documents": [str(d).strip() for d in documents if str(d).strip()],
        })
    return schemes


def _load_authorized_citizen_context(flask_session):
    """Load strictly authorized citizen details for the logged-in user_id only."""
    user_id = flask_session.get("user_id")
    user_role = flask_session.get("user_role")
    user_name = flask_session.get("user_name") or "Citizen"

    applications = []
    db_name = user_name
    if user_id and user_id != 0:
        conn = sqlite3.connect(DB_PATH)
        try:
            u_row = conn.execute(
                "SELECT id, name FROM users WHERE id = ?",
                (user_id,)
            ).fetchone()
            if u_row and u_row[1]:
                db_name = u_row[1]
            app_rows = conn.execute(
                "SELECT id, scheme_id, scheme_name, benefit, status, applied_at FROM applications WHERE user_id = ? ORDER BY id DESC LIMIT 10",
                (user_id,)
            ).fetchall()
            applications = [
                {
                    "application_id": r[0],
                    "scheme_id": r[1],
                    "scheme_name": r[2],
                    "benefit": r[3],
                    "status": r[4],
                    "applied_at": r[5],
                }
                for r in app_rows
            ]
        finally:
            conn.close()

    portal_profile = dict(flask_session.get("last_citizen_profile") or {})
    extra_profile = dict(flask_session.get("last_extra_profile") or {})
    matched_ids = list(flask_session.get("last_matched_ids") or [])

    return {
        "user_id": user_id,
        "name": db_name,
        "role": user_role,
        "portal_profile": portal_profile,
        "extra_profile": extra_profile,
        "last_matched_ids": matched_ids,
        "applications": applications,
    }


def _extract_profile_updates_from_text(text):
    """Extract only explicitly stated profile facts from user message without guessing."""
    lowered = (text or "").lower()
    updates = {}

    # Age extraction (English & Tamil patterns)
    age_patterns = [
        r"\b(?:i am|i'm|age(?:\s+is)?|aged)\s*(\d{1,3})\b",
        r"\b(\d{1,3})\s*(?:years?\s*old|yrs?\s*old|yrs)\b",
        r"வயது\s*[:\-]?\s*(\d{1,3})",
        r"(\d{1,3})\s*வயது",
    ]
    for pat in age_patterns:
        m = re.search(pat, lowered)
        if m:
            age_val = int(m.group(1))
            if 1 <= age_val <= 115:
                updates["age"] = age_val
                break

    # Income extraction (supports lakh / lakhs / numeric rupees)
    lakh_m = re.search(
        r"(?:income|salary|earn(?:ing)?|வருமானம்)[^0-9]{0,20}(\d+(?:\.\d+)?)\s*(?:lakh|lakhs|lac|லட்சம்)",
        lowered,
    )
    if lakh_m:
        updates["income"] = float(lakh_m.group(1)) * 100000.0
    else:
        inc_m = re.search(
            r"(?:income|salary|earn(?:ing)?|வருமானம்)[^0-9]{0,20}(?:rs\.?|inr|₹)?\s*([\d,]{3,10})",
            lowered,
        )
        if inc_m:
            raw_num = inc_m.group(1).replace(",", "")
            if raw_num.isdigit():
                updates["income"] = float(raw_num)

    # Gender extraction (explicitly stated only)
    if re.search(r"\b(female|woman|girl|mother|widow)\b", lowered) or any(
        w in lowered for w in ("பெண்", "மகளிர்", "தாய்", "விதவை")
    ):
        updates["gender"] = "Female"
    elif re.search(r"\b(male|man|boy)\b", lowered) or "ஆண்" in lowered:
        updates["gender"] = "Male"

    # Occupation extraction (explicitly stated against existing rule values)
    if re.search(r"\b(farmer|agriculture|cultivator)\b", lowered) or any(
        w in lowered for w in ("விவசாயி", "விவசாயம்")
    ):
        updates["occupation"] = "Farmer"
    elif re.search(r"\b(student|studying|college|school)\b", lowered) or any(
        w in lowered for w in ("மாணவர்", "மாணவி")
    ):
        updates["occupation"] = "Student"
    elif re.search(r"\b(business owner|entrepreneur|msme|vendor|artisan|shopkeeper)\b", lowered) or "தொழில்" in lowered:
        updates["occupation"] = "Business Owner"
    elif re.search(r"\b(daily wage|labourer|laborer|worker|weaver)\b", lowered) or "கூலி" in lowered:
        updates["occupation"] = "Daily Wage Worker"
    elif re.search(r"\b(unemployed|jobless|no job)\b", lowered) or "வேலையில்லா" in lowered:
        updates["occupation"] = "Unemployed"
    elif re.search(r"\b(homemaker|housewife)\b", lowered) or "இல்லத்தரசி" in lowered:
        updates["occupation"] = "Homemaker"

    # Land ownership
    if re.search(r"\b(own land|have land|land owner|patta|agricultural land)\b", lowered) or any(
        w in lowered for w in ("பட்டா", "நிலம் உள்ளது", "விவசாய நிலம்")
    ):
        updates["land_owner"] = True
    elif re.search(r"\b(no land|landless|don't own land|do not own land)\b", lowered) or "நிலம் இல்லை" in lowered:
        updates["land_owner"] = False

    # State
    if "tamil nadu" in lowered or "tamilnadu" in lowered or "தமிழ்நாடு" in lowered:
        updates["state"] = "Tamil Nadu"

    # Ration card category
    if re.search(r"\b(aay|antyodaya)\b", lowered):
        updates["ration_card"] = "AAY"
    elif re.search(r"\b(phh|priority)\b", lowered):
        updates["ration_card"] = "PHH"
    elif re.search(r"\b(nphh)\b", lowered):
        updates["ration_card"] = "NPHH"

    return updates


def _merge_known_profile(citizen_ctx, chat_profile):
    """Merge authorized portal profile with chat-stated updates (chat updates take precedence if newer)."""
    merged = {}
    for src in (citizen_ctx.get("portal_profile") or {}, chat_profile or {}):
        for k, v in src.items():
            if v not in (None, ""):
                merged[k] = v
    return merged


def evaluate_scheme_eligibility(scheme, profile):
    """Evaluate a scheme against known citizen profile using DB rules as single source of truth."""
    rules = scheme.get("rules") or {}
    met = []
    failed = []
    missing = []

    age = profile.get("age")
    income = profile.get("income")
    gender = profile.get("gender")
    occupation = profile.get("occupation")
    land_owner = profile.get("land_owner")
    state = profile.get("state")

    # State level check (informational & eligibility note for State schemes)
    if (scheme.get("level") or "").strip() == "State" and scheme.get("state"):
        if state:
            if state.lower() == scheme["state"].lower():
                met.append(f"State matches ({scheme['state']})")
            else:
                failed.append(f"Scheme is for {scheme['state']} residents (your state: {state})")
        else:
            missing.append(f"State of residence (scheme applies to {scheme['state']})")

    if "min_age" in rules:
        if age is None:
            missing.append(f"Age (minimum {rules['min_age']} years required)")
        elif age >= rules["min_age"]:
            met.append(f"Age {age} meets minimum age {rules['min_age']}")
        else:
            failed.append(f"Minimum age is {rules['min_age']} (current age: {age})")

    if "max_age" in rules:
        if age is None:
            if not any(m.startswith("Age") for m in missing):
                missing.append(f"Age (maximum {rules['max_age']} years)")
        elif age <= rules["max_age"]:
            met.append(f"Age {age} is within maximum age {rules['max_age']}")
        else:
            failed.append(f"Maximum age is {rules['max_age']} (current age: {age})")

    if "max_income" in rules:
        if income is None:
            missing.append(f"Annual family income (limit: ₹{int(rules['max_income']):,})")
        elif float(income) <= float(rules["max_income"]):
            met.append(f"Annual income ₹{int(float(income)):,} is within limit ₹{int(rules['max_income']):,}")
        else:
            failed.append(f"Annual income limit is ₹{int(rules['max_income']):,} (your income: ₹{int(float(income)):,})")

    if "gender" in rules:
        allowed_genders = rules["gender"]
        if not gender:
            missing.append(f"Gender (restricted to {', '.join(allowed_genders)})")
        elif gender in allowed_genders:
            met.append(f"Gender ({gender}) matches requirement")
        else:
            failed.append(f"Restricted to {', '.join(allowed_genders)} (current profile: {gender})")

    if "occupation" in rules:
        allowed_occ = rules["occupation"]
        if not occupation or occupation == "Any":
            missing.append(f"Occupation (scheme targets {', '.join(allowed_occ)})")
        elif occupation in allowed_occ:
            met.append(f"Occupation ({occupation}) matches requirement")
        else:
            failed.append(f"Requires occupation in {', '.join(allowed_occ)} (current: {occupation})")

    if rules.get("land_required"):
        if land_owner is None:
            missing.append("Agricultural land ownership (Yes/No)")
        elif land_owner:
            met.append("Agricultural land ownership confirmed")
        else:
            failed.append("Requires agricultural land ownership")

    if failed:
        status = "not_eligible"
    elif missing:
        status = "needs_more_info"
    else:
        status = "potentially_eligible"

    return {
        "status": status,
        "met_rules": met,
        "failed_rules": failed,
        "missing_fields": missing,
    }


def _detect_intent(message, history, discussed_ids):
    """Determine primary conversational intent and whether query is a follow-up."""
    lowered = (message or "").lower().strip()
    words = re.findall(r"[a-zA-Z0-9\u0B80-\u0BFF]+", lowered)

    if lowered in {"hi", "hello", "hey", "vanakkam", "வணக்கம்", "help", "உதவி"} or (
        len(words) <= 2 and any(g in lowered for g in ("hello", "hi", "vanakkam", "வணக்கம்"))
    ):
        return "greeting", False

    has_doc = any(kw in lowered for kw in _FOLLOWUP_DOC_KEYWORDS)
    has_apply = any(kw in lowered for kw in _FOLLOWUP_APPLY_KEYWORDS)
    has_elig = any(kw in lowered for kw in _FOLLOWUP_ELIG_KEYWORDS)
    has_status = any(kw in lowered for kw in _FOLLOWUP_STATUS_KEYWORDS)

    # Check if user explicitly mentions a topic or scheme name
    explicit_topic = any(
        kw in lowered
        for kws in _TOPIC_SYNONYMS.values()
        for kw in kws
    )

    is_followup = bool(discussed_ids) and not explicit_topic and (has_doc or has_apply or has_elig or len(words) <= 8)

    if has_status:
        return "application_status", False
    if has_doc:
        return "documents", is_followup
    if has_apply:
        return "application_guidance", is_followup
    if has_elig:
        return "eligibility", is_followup
    return "discovery", is_followup


def _score_and_select_schemes(message, all_schemes, profile, discussed_ids, last_matched_ids, is_followup, intent):
    """Retrieve the most relevant verified schemes from the SQLite catalog."""
    lowered = (message or "").lower()
    scheme_by_id = {s["id"]: s for s in all_schemes}

    # Check if user references ordinal ("first", "second", "1st", "2nd") in follow-up
    ordinal_map = [
        (r"\b(first|1st|one)\b|முதல்", 0),
        (r"\b(second|2nd|two)\b|இரண்டாவது", 1),
        (r"\b(third|3rd|three)\b|மூன்றாவது", 2),
    ]
    if discussed_ids:
        for pat, idx in ordinal_map:
            if re.search(pat, lowered) and idx < len(discussed_ids) and len(lowered.split()) <= 10:
                chosen = scheme_by_id.get(discussed_ids[idx])
                if chosen:
                    return [chosen]

    # Direct full scheme name match first
    direct_name_matches = [s for s in all_schemes if s["name_en"].lower() in lowered]
    if direct_name_matches:
        return direct_name_matches[:6]

    # Direct name or ID match
    tokens = [
        t for t in re.findall(r"[a-zA-Z0-9\u0B80-\u0BFF\-]+", lowered)
        if len(t) >= 3 and t not in _STOP_WORDS
    ]

    # Identify active topic groups in query
    active_topics = set()
    for topic, kws in _TOPIC_SYNONYMS.items():
        if any(kw in lowered for kw in kws):
            active_topics.add(topic)

    # Follow-up question without a new topic or scheme name -> keep previously discussed schemes
    if is_followup and discussed_ids and not active_topics and not tokens:
        return [scheme_by_id[sid] for sid in discussed_ids if sid in scheme_by_id][:6]

    scored = []
    for s in all_schemes:
        score = 0.0
        haystack = f"{s['name_en']} {s['category']} {s['level']} {s['state']} {s['benefit']} {' '.join(s['documents'])}".lower()
        name_low = s["name_en"].lower()

        if name_low in lowered:
            score += 30.0

        for tok in tokens:
            if len(tok) <= 4 and tok.isascii():
                if re.search(r"\b" + re.escape(tok) + r"\b", name_low):
                    score += 6.0
                elif re.search(r"\b" + re.escape(tok) + r"\b", haystack):
                    score += 2.5
            else:
                if tok in name_low:
                    score += 6.0
                elif tok in haystack:
                    score += 2.5

        for topic in active_topics:
            topic_kws = _TOPIC_SYNONYMS[topic]
            if any(kw in haystack for kw in topic_kws if kw.isascii()):
                score += 7.0
            # Map Tamil-triggered topics to English DB fields
            if topic == "farmer" and any(k in haystack for k in ("farmer", "agriculture", "kisan", "crop", "soil")):
                score += 8.0
            elif topic == "student" and any(k in haystack for k in ("student", "education", "scholarship", "youth", "skill")):
                score += 8.0
            elif topic == "women" and any(k in haystack for k in ("women", "maternity", "girl", "magalir", "mahila", "widow")):
                score += 8.0
            elif topic == "income":
                max_inc = (s.get("rules") or {}).get("max_income")
                if max_inc is not None and max_inc <= 300000:
                    score += 7.0
                if any(k in haystack for k in ("antyodaya", "ration", "bpl", "poor", "ayushman", "awas")):
                    score += 6.0
            elif topic == "senior" and any(k in haystack for k in ("senior", "pension", "old age")):
                score += 8.0
            elif topic == "health" and any(k in haystack for k in ("health", "medical", "maternity", "aushadhi", "esanjeevani")):
                score += 8.0
            elif topic == "housing" and any(k in haystack for k in ("housing", "awas", "house", "solar", "surya")):
                score += 8.0
            elif topic == "business" and any(k in haystack for k in ("business", "msme", "entrepreneur", "artisan", "vendor", "mudra", "unemployed")):
                score += 8.0
            elif topic == "disability" and any(k in haystack for k in ("differently abled", "disability", "udid")):
                score += 9.0
            elif topic == "child" and any(k in haystack for k in ("child", "anganwadi", "breakfast", "poshan")):
                score += 8.0

        # Boost if scheme level explicitly requested
        if ("tamil nadu" in lowered or "state" in lowered or "மாநில" in lowered) and s["level"] == "State":
            score += 3.5
        if ("central" in lowered or "india" in lowered or "மத்திய" in lowered) and s["level"] == "Central":
            score += 3.5

        if score > 0:
            # Slight tie-break boost if eligible against known profile
            if profile:
                ev = evaluate_scheme_eligibility(s, profile)
                if ev["status"] == "potentially_eligible":
                    score += 2.0
                elif ev["status"] == "not_eligible":
                    score -= 1.0
            scored.append((score, s))

    scored.sort(key=lambda item: (-item[0], item[1]["id"]))

    if scored and scored[0][0] >= 5.0:
        return [item[1] for item in scored[:6]]

    # Follow-up fallback: reuse previously discussed schemes from this conversation
    if is_followup and discussed_ids:
        return [scheme_by_id[sid] for sid in discussed_ids if sid in scheme_by_id][:6]

    # Personalized query without specific scheme keywords: rank by known profile or last portal matches
    if profile or last_matched_ids:
        if last_matched_ids and (intent == "eligibility" or not tokens):
            matched = [scheme_by_id[sid] for sid in last_matched_ids if sid in scheme_by_id]
            if matched:
                return matched[:6]

        eligible_list = []
        partial_list = []
        for s in all_schemes:
            ev = evaluate_scheme_eligibility(s, profile)
            if ev["status"] == "potentially_eligible":
                eligible_list.append(s)
            elif ev["status"] == "needs_more_info":
                partial_list.append(s)
        if eligible_list:
            return eligible_list[:6]
        if partial_list:
            return partial_list[:6]

    if discussed_ids:
        return [scheme_by_id[sid] for sid in discussed_ids if sid in scheme_by_id][:6]

    return []


def _format_scheme_for_prompt(scheme, evaluation):
    """Serialize a verified DB scheme cleanly for LLM grounding."""
    return {
        "id": scheme["id"],
        "name": scheme["name_en"],
        "category": scheme["category"],
        "level": scheme["level"],
        "state": scheme["state"],
        "benefit": scheme["benefit"],
        "official_url": scheme["official_url"],
        "eligibility_rules": scheme["rules"],
        "required_documents": scheme["documents"],
        "rule_evaluation_for_current_citizen": evaluation,
    }


def _call_gemini_api(user_message, lang, history, citizen_ctx, profile, candidate_schemes_with_eval, intent):
    """Call Google Gemini generateContent API with grounded database context."""
    cfg = _get_api_config()
    if not cfg["configured"]:
        return None, "missing_api_key"

    endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{cfg['model']}:generateContent"

    system_instruction = (
        "You are GovAssist AI, an intelligent, trustworthy Government Welfare Scheme Assistant for India "
        "(focusing on Central Government and Tamil Nadu State Government schemes in the Citizen Portal).\n\n"
        "STRICT GROUNDING & ACCURACY RULES:\n"
        "1. Use ONLY the verified scheme records, eligibility rules, benefits, required documents, and official URLs "
        "provided in the VERIFIED_DATABASE_CONTEXT JSON below.\n"
        "2. NEVER invent, guess, or extrapolate scheme names, financial benefits, eligibility criteria, deadlines, "
        "required documents, or official URLs. If a requested detail (such as application deadlines or office addresses) "
        "is not present in VERIFIED_DATABASE_CONTEXT, explicitly state that verified information is not available in the database.\n"
        "3. Clearly distinguish between:\n"
        "   - Verified Database Information (scheme name, benefit, rules, documents, official portal URL, application status)\n"
        "   - General Guidance (e.g., general steps on how to apply online via the official portal or via GovAssist Citizen Portal)\n"
        "4. Use ONLY the authorized citizen profile fields provided in CITIZEN_CONTEXT. NEVER assume or invent missing "
        "citizen details (age, gender, state, occupation, income, ration card). If details are missing to verify eligibility, "
        "politely ask the citizen for those specific missing details.\n"
        "5. Explain eligibility clearly: why the citizen may qualify, why they may not qualify (citing exact rules), "
        "and what requirements/information are missing.\n"
        "6. NEVER claim that a citizen is officially approved for any government scheme. Always note that final eligibility "
        "and approval depend on verification by the relevant government authority.\n"
        "7. Respond in Tamil (தமிழ்) when RESPONSE_LANGUAGE is 'ta', and in clear, helpful English when 'en'.\n"
        "8. Keep responses concise, structured with clear bullet points, and easy for citizens to read."
    )

    grounded_context = {
        "RESPONSE_LANGUAGE": "ta (Tamil)" if lang == "ta" else "en (English)",
        "DETECTED_INTENT": intent,
        "CITIZEN_CONTEXT": {
            "name": citizen_ctx.get("name"),
            "known_profile": profile,
            "extra_profile": citizen_ctx.get("extra_profile") or {},
            "submitted_applications": citizen_ctx.get("applications") or [],
        },
        "VERIFIED_DATABASE_CONTEXT": [
            _format_scheme_for_prompt(s, ev) for s, ev in candidate_schemes_with_eval
        ],
    }

    contents = []
    # Include up to last 8 prior turns for conversational context
    for msg in history[-8:]:
        role = "model" if msg.get("role") == "assistant" else "user"
        content_text = (msg.get("content") or "").strip()
        if content_text:
            contents.append({"role": role, "parts": [{"text": content_text}]})

    user_prompt = (
        f"CONTEXT_JSON:\n{json.dumps(grounded_context, ensure_ascii=False)}\n\n"
        f"CITIZEN_QUESTION:\n{user_message}"
    )
    contents.append({"role": "user", "parts": [{"text": user_prompt}]})

    payload = {
        "system_instruction": {"parts": [{"text": system_instruction}]},
        "contents": contents,
        "generationConfig": {
            "temperature": 0.2,
            "topP": 0.9,
            "maxOutputTokens": 1024,
        },
    }

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": cfg["api_key"],
    }

    try:
        resp = requests.post(
            endpoint,
            headers=headers,
            json=payload,
            timeout=cfg["timeout"],
        )
    except requests.Timeout:
        return None, "timeout"
    except requests.RequestException:
        return None, "api_error"

    if resp.status_code == 429:
        return None, "rate_limited"
    if resp.status_code >= 400:
        return None, "api_error"

    try:
        data = resp.json()
        candidates = data.get("candidates") or []
        if not candidates:
            return None, "api_error"
        parts = (candidates[0].get("content") or {}).get("parts") or []
        text_chunks = [p.get("text", "") for p in parts if isinstance(p, dict) and p.get("text")]
        reply_text = "\n".join(text_chunks).strip()
        if not reply_text:
            return None, "api_error"
        return reply_text, "ok"
    except (ValueError, TypeError, KeyError):
        return None, "api_error"


def _build_verified_fallback_reply(user_message, lang, citizen_ctx, profile, candidate_schemes_with_eval, intent):
    """Generate a deterministic, DB-grounded response in English or Tamil when Gemini is unavailable."""
    is_ta = lang == "ta"
    disclaimer = (
        "குறிப்பு: இது சரிபார்க்கப்பட்ட தரவுத்தளத் தகவல் மட்டுமே. இறுதித் தகுதி மற்றும் ஒப்புதல் சம்பந்தப்பட்ட அரசு அதிகாரியின் சரிபார்ப்பைப் பொறுத்தது."
        if is_ta
        else "Note: This information is from the verified GovAssist scheme database. Final eligibility and official approval depend on verification by the relevant government authority."
    )

    if intent == "greeting":
        if is_ta:
            return (
                "வணக்கம்! நான் GovAssist AI உதவியாளர்.\n\n"
                "நான் உங்களுக்கு உதவக்கூடியவை:\n"
                "• விவசாயிகள், மாணவர்கள், பெண்கள், முதியோர் மற்றும் குறைந்த வருமானக் குடும்பங்களுக்கான அரசுத் திட்டங்களைக் கண்டறிதல்\n"
                "• உங்கள் சுயவிவரத்தின் அடிப்படையில் தகுதி மற்றும் காரணங்களை விளக்குதல்\n"
                "• தேவையான ஆவணங்கள் மற்றும் விண்ணப்பிக்கும் வழிகளை வழங்குதல்\n\n"
                "உங்கள் கேள்வியை தமிழ் அல்லது ஆங்கிலத்தில் கேளுங்கள்!"
            )
        return (
            "Welcome to the GovAssist AI Citizen Assistant!\n\n"
            "I can help you with verified information from our scheme database:\n"
            "• Discover State & Central welfare schemes (farmers, students, women, low-income families, seniors, housing, MSME, healthcare)\n"
            "• Explain why you may or may not qualify based on official rules\n"
            "• List required documents and official application portals\n\n"
            "Ask any question or pick one of the suggested prompts below."
        )

    if intent == "application_status":
        apps = citizen_ctx.get("applications") or []
        if not apps:
            return (
                "உங்கள் கணக்கில் இதுவரை எந்தத் திட்ட விண்ணப்பமும் பதிவு செய்யப்படவில்லை. Citizen Portal வழியாகத் தகுதியைச் சரிபார்த்து விண்ணப்பிக்கலாம்."
                if is_ta
                else "You have not submitted any scheme applications yet under your account. Use the Eligibility Finder in the Citizen Portal to check matching schemes and apply."
            )
        lines = [
            "உங்கள் சமீபத்திய விண்ணப்ப நிலைகள் (சரிபார்க்கப்பட்ட தரவுத்தளம்):"
            if is_ta
            else "Here are your recent applications from the verified database:"
        ]
        for a in apps[:5]:
            lines.append(
                f"• #{a['application_id']} — {a['scheme_name']} | {a['benefit']} | Status: {a['status']} ({a['applied_at']})"
            )
        return "\n".join(lines)

    if not candidate_schemes_with_eval:
        if is_ta:
            return (
                "தற்போது கேட்ட கேள்விக்கு நேரடியாகப் பொருந்தும் திட்டங்கள் தரவுத்தளத்தில் அடையாளம் காணப்படவில்லை.\n\n"
                "உதாரணமாக இவ்வாறு கேட்கலாம்: 'விவசாயிகளுக்கான திட்டங்கள் என்ன?', 'மாணவர்களுக்கான திட்டங்கள்', 'பெண்களுக்கான திட்டங்கள்', அல்லது உங்கள் வயது, வருமானம் மற்றும் தொழிலைப் பகிரவும்.\n\n"
                f"{disclaimer}"
            )
        return (
            "I could not find a specific verified scheme match for that query in our database.\n\n"
            "Try asking about a group or scheme — for example: 'What schemes are available for farmers?', "
            "'Schemes for female students', 'Schemes for low-income families', or share your age, occupation, and annual income.\n\n"
            f"{disclaimer}"
        )

    lines = []
    if intent == "documents":
        lines.append(
            "சரிபார்க்கப்பட்ட தரவுத்தளத்தின்படி தேவையான ஆவணங்கள்:"
            if is_ta
            else "Verified Required Documents from the database:"
        )
        for s, _ in candidate_schemes_with_eval:
            docs_str = ", ".join(s["documents"]) if s["documents"] else (
                "சரிபார்க்கப்பட்ட ஆவணப் பட்டியல் தரவுத்தளத்தில் இல்லை."
                if is_ta else "Verified document list not available in database."
            )
            lines.append(f"\n• {s['name_en']} ({s['level']} - {s['state']})\n  Documents: {docs_str}")
        lines.append(f"\n{disclaimer}")
        return "\n".join(lines)

    if intent == "application_guidance":
        lines.append(
            "விண்ணப்ப வழிகாட்டுதல் (சரிபார்க்கப்பட்ட தகவல் vs பொது வழிகாட்டுதல்):"
            if is_ta
            else "Application Guidance (Verified Database Details & General Guidance):"
        )
        for s, _ in candidate_schemes_with_eval:
            url_txt = s["official_url"] or (
                "சரிபார்க்கப்பட்ட இணையதள முகவரி தரவுத்தளத்தில் இல்லை"
                if is_ta else "Verified official URL not available in database"
            )
            docs_str = ", ".join(s["documents"]) if s["documents"] else "N/A"
            if is_ta:
                lines.append(
                    f"\n• {s['name_en']} ({s['level']} - {s['state']})\n"
                    f"  [சரிபார்க்கப்பட்ட தகவல்] பயன்: {s['benefit']}\n"
                    f"  [சரிபார்க்கப்பட்ட தகவல்] அதிகாரப்பூர்வ இணையதளம்: {url_txt}\n"
                    f"  [சரிபார்க்கப்பட்ட தகவல்] தேவையான ஆவணங்கள்: {docs_str}\n"
                    f"  [பொது வழிகாட்டுதல்] அதிகாரப்பூர்வ இணையதளம் அல்லது GovAssist Citizen Portal (/citizen) மூலம் தகுதி சரிபார்த்து விண்ணப்பிக்கவும். விண்ணப்பக் கடைசி தேதி குறித்த சரிபார்க்கப்பட்ட தகவல் தரவுத்தளத்தில் இல்லை."
                )
            else:
                lines.append(
                    f"\n• {s['name_en']} ({s['level']} - {s['state']})\n"
                    f"  [Verified DB] Benefit: {s['benefit']}\n"
                    f"  [Verified DB] Official Portal: {url_txt}\n"
                    f"  [Verified DB] Required Documents: {docs_str}\n"
                    f"  [General Guidance] Apply via the official government portal above or submit an application after running Eligibility Check in GovAssist AI (/citizen) and track it in Status Tracker. Note: Verified application deadline data is not stored in the database."
                )
        lines.append(f"\n{disclaimer}")
        return "\n".join(lines)

    if intent == "eligibility":
        lines.append(
            "தகுதி விளக்கம் (அதிகாரப்பூர்வ விதிகளின் அடிப்படையில்):"
            if is_ta
            else "Eligibility Explanation (Based on Verified Database Rules):"
        )
        if not profile:
            lines.append(
                "உங்கள் வயது, பாலினம், மாநிலம், தொழில் அல்லது ஆண்டு வருமானம் இன்னும் பதிவு செய்யப்படவில்லை. துல்லியமாகச் சரிபார்க்க உங்கள் விவரங்களைத் தெரிவிக்கவும் அல்லது Eligibility Finder படிவத்தை நிரப்பவும்."
                if is_ta
                else "No citizen profile details (age, gender, state, occupation, annual income) are available yet in your session. Share those details or complete the Citizen Eligibility form for a personalized check."
            )
        for s, ev in candidate_schemes_with_eval:
            status_label = {
                "potentially_eligible": "May Qualify (Rules Met)" if not is_ta else "தகுதி பெற வாய்ப்புள்ளது (விதிகள் பொருந்துகின்றன)",
                "needs_more_info": "Additional Information Required" if not is_ta else "கூடுதல் விவரம் தேவை",
                "not_eligible": "May Not Qualify (Unmet Rules)" if not is_ta else "தகுதி இல்லாமல் இருக்கலாம்",
            }[ev["status"]]
            lines.append(f"\n• {s['name_en']} ({s['level']} - {s['state']}) — {status_label}")
            if ev["met_rules"]:
                lines.append("  Matched: " + "; ".join(ev["met_rules"]))
            if ev["failed_rules"]:
                lines.append("  Unmet Rules: " + "; ".join(ev["failed_rules"]))
            if ev["missing_fields"]:
                lines.append("  Missing Info Needed: " + "; ".join(ev["missing_fields"]))
        lines.append(f"\n{disclaimer}")
        return "\n".join(lines)

    # Default: scheme discovery / recommendations
    lines.append(
        "சரிபார்க்கப்பட்ட தரவுத்தளத்திலிருந்து பொருத்தமான அரசுத் திட்டங்கள்:"
        if is_ta
        else "Here are relevant verified schemes from the GovAssist database:"
    )
    for idx, (s, ev) in enumerate(candidate_schemes_with_eval, start=1):
        rules_summary = []
        r = s.get("rules") or {}
        if "min_age" in r or "max_age" in r:
            rules_summary.append(f"Age {r.get('min_age', 0)}–{r.get('max_age', 'any')}")
        if "max_income" in r:
            rules_summary.append(f"Income ≤ ₹{int(r['max_income']):,}")
        if "gender" in r:
            rules_summary.append(f"Gender: {', '.join(r['gender'])}")
        if "occupation" in r:
            rules_summary.append(f"Occupation: {', '.join(r['occupation'])}")
        if r.get("land_required"):
            rules_summary.append("Agricultural land required")
        rule_txt = ", ".join(rules_summary) if rules_summary else "Open criteria"
        if is_ta:
            lines.append(
                f"\n{idx}. {s['name_en']} ({s['level']} - {s['state']})\n"
                f"   பயன்: {s['benefit']}\n"
                f"   விதிகள்: {rule_txt}\n"
                f"   இணையதளம்: {s['official_url']}"
            )
        else:
            lines.append(
                f"\n{idx}. {s['name_en']} ({s['level']} - {s['state']})\n"
                f"   Benefit: {s['benefit']}\n"
                f"   Rules: {rule_txt}\n"
                f"   Portal: {s['official_url']}"
            )

    follow_hint = (
        "\nதொடர் கேள்விகளாக 'தேவையான ஆவணங்கள் என்ன?' அல்லது 'எப்படி விண்ணப்பிக்க வேண்டும்?' என்று கேட்கலாம்."
        if is_ta
        else "\nYou can ask follow-up questions like 'What documents are required?' or 'How do I apply?'"
    )
    lines.append(follow_hint)
    lines.append(f"\n{disclaimer}")
    return "\n".join(lines)


def _notice_for_ai_status(ai_status, lang):
    """Return a clean, non-technical notice when Gemini fallback occurs."""
    if ai_status == "ok":
        return None
    if lang == "ta":
        mapping = {
            "missing_api_key": "நேரடி Gemini AI சேவை கட்டமைக்கப்படவில்லை. சரிபார்க்கப்பட்ட திட்ட தரவுத்தளத்தில் இருந்து பதில் வழங்கப்படுகிறது.",
            "rate_limited": "AI சேவை தற்போது அதிக பயன்பாட்டில் உள்ளது. சரிபார்க்கப்பட்ட தரவுத்தளத்தில் இருந்து பதில் வழங்கப்படுகிறது.",
            "timeout": "AI சேவை பதிலளிக்க நேரம் அதிகமானது. சரிபார்க்கப்பட்ட தரவுத்தளத்தில் இருந்து பதில் வழங்கப்படுகிறது.",
            "api_error": "AI சேவையில் தற்காலிக சிக்கல் உள்ளது. சரிபார்க்கப்பட்ட தரவுத்தளத்தில் இருந்து பதில் வழங்கப்படுகிறது.",
        }
        return mapping.get(ai_status, mapping["api_error"])

    mapping = {
        "missing_api_key": "Gemini AI key is not configured. Answering directly from the verified GovAssist scheme database.",
        "rate_limited": "AI service rate limit reached. Showing verified results from the GovAssist scheme database.",
        "timeout": "AI service timed out. Showing verified results from the GovAssist scheme database.",
        "api_error": "AI service is temporarily unavailable. Showing verified results from the GovAssist scheme database.",
    }
    return mapping.get(ai_status, mapping["api_error"])


def process_chat_message(flask_session, raw_message, preferred_lang="auto"):
    """Validate input, ground against SQLite, call Gemini (or fallback), and update session history."""
    if not isinstance(raw_message, str):
        raise ValueError("Message must be a text string.")

    message = raw_message.strip()
    if not message:
        raise ValueError("Please enter a question before sending.")
    if len(message) > MAX_MESSAGE_LENGTH:
        raise ValueError(f"Message is too long. Please keep it under {MAX_MESSAGE_LENGTH} characters.")

    pref = (preferred_lang or "auto").strip().lower()
    if pref not in ("auto", "en", "ta"):
        raise ValueError("Unsupported language selection.")

    lang = detect_language(message, preferred=pref)
    _, state = _get_or_create_chat_state(flask_session)

    # Extract any explicitly stated citizen profile updates from this message
    extracted_updates = _extract_profile_updates_from_text(message)
    with _SESSION_LOCK:
        if extracted_updates:
            state["chat_profile"].update(extracted_updates)
        chat_profile = dict(state["chat_profile"])
        prior_history = list(state["messages"])
        discussed_ids = list(state["discussed_scheme_ids"])

    citizen_ctx = _load_authorized_citizen_context(flask_session)
    known_profile = _merge_known_profile(citizen_ctx, chat_profile)
    all_schemes = _load_all_schemes()

    intent, is_followup = _detect_intent(message, prior_history, discussed_ids)
    if intent == "greeting":
        candidates = []
    elif intent == "application_status":
        candidates = []
    else:
        candidates = _score_and_select_schemes(
            message=message,
            all_schemes=all_schemes,
            profile=known_profile,
            discussed_ids=discussed_ids,
            last_matched_ids=citizen_ctx.get("last_matched_ids") or [],
            is_followup=is_followup,
            intent=intent,
        )

    candidates_with_eval = [
        (s, evaluate_scheme_eligibility(s, known_profile)) for s in candidates
    ]

    reply_text, ai_status = _call_gemini_api(
        user_message=message,
        lang=lang,
        history=prior_history,
        citizen_ctx=citizen_ctx,
        profile=known_profile,
        candidate_schemes_with_eval=candidates_with_eval,
        intent=intent,
    )

    mode = "gemini"
    if not reply_text:
        mode = "database_fallback"
        reply_text = _build_verified_fallback_reply(
            user_message=message,
            lang=lang,
            citizen_ctx=citizen_ctx,
            profile=known_profile,
            candidate_schemes_with_eval=candidates_with_eval,
            intent=intent,
        )

    notice = _notice_for_ai_status(ai_status, lang)
    scheme_cards = [
        {
            "id": s["id"],
            "name_en": s["name_en"],
            "category": s["category"],
            "level": s["level"],
            "state": s["state"],
            "benefit": s["benefit"],
            "official_url": s["official_url"],
            "documents": s["documents"],
            "eligibility_status": ev["status"],
        }
        for s, ev in candidates_with_eval[:5]
    ]

    timestamp = datetime.now().strftime("%H:%M")
    user_entry = {"role": "user", "content": message, "time": timestamp}
    assistant_entry = {
        "role": "assistant",
        "content": reply_text,
        "time": timestamp,
        "language": lang,
        "mode": mode,
        "notice": notice,
        "schemes": scheme_cards,
    }

    with _SESSION_LOCK:
        state["messages"].append(user_entry)
        state["messages"].append(assistant_entry)
        if len(state["messages"]) > MAX_HISTORY_TURNS:
            state["messages"] = state["messages"][-MAX_HISTORY_TURNS:]
        if candidates:
            state["discussed_scheme_ids"] = [s["id"] for s in candidates]
        state["updated_at"] = datetime.now(timezone.utc).isoformat()
        updated_history = list(state["messages"])

    return {
        "status": "ok",
        "reply": reply_text,
        "language": lang,
        "mode": mode,
        "ai_status": ai_status,
        "notice": notice,
        "schemes": scheme_cards,
        "history": updated_history,
        "known_profile": known_profile,
    }
