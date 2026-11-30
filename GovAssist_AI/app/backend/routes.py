import sqlite3
import json
import html
import urllib.parse
from datetime import datetime
from flask import Blueprint, render_template_string, request, redirect, url_for, session, Response
from db import DB_PATH
from chatbot_service import clear_chat_session
from templates import (
    LOGIN_TEMPLATE, SIGNUP_TEMPLATE, HUB_TEMPLATE, FORM_TEMPLATE,
    CATEGORY_FORM_TEMPLATE, LEVEL_FORM_TEMPLATE, RESULT_TEMPLATE,
    STATUS_TEMPLATE, ADMIN_TEMPLATE, OFFICER_TEMPLATE, BILLING_TEMPLATE
)

routes_bp = Blueprint('routes', __name__)

CUSTOM_ADMIN_EMAIL = "karunambigai.240143@aids.ritchennai.edu.in"
CUSTOM_ADMIN_PASS = "Shiva@3202"

CATEGORY_CONFIG = {
    "education": {
        "title": "Education & Youth Schemes",
        "label": "Education & Youth",
        "desc": "Enter student/youth, course & academic details to filter scholarships, stipends, and skill schemes.",
        "default_occupation": "Student",
        "keywords": ["education", "youth", "skill", "scholarship", "student", "pudhumai penn", "tamizh pudhalvan", "naan mudhalvan"]
    },
    "agriculture": {
        "title": "Agriculture & Farmer Schemes",
        "label": "Agriculture & Farmer",
        "desc": "Enter farmer, land ownership & crop details to filter agricultural and farmer welfare schemes.",
        "default_occupation": "Farmer",
        "keywords": ["farmer", "agriculture", "crop", "land", "pm-kisan", "pmfby", "pm-kmy"]
    },
    "business": {
        "title": "Business & MSME Schemes",
        "label": "Business & MSME",
        "desc": "Enter enterprise stage, registration & capital details to filter loans, subsidies, and business schemes.",
        "default_occupation": "Business Owner",
        "keywords": ["business", "msme", "entrepreneur", "employment", "livelihood", "artisan", "mudra", "svanidhi", "vishwakarma", "uyegp", "needs"]
    },
    "welfare": {
        "title": "Health & Social Welfare Schemes",
        "label": "Health & Welfare",
        "desc": "Enter health, family & social support details to filter healthcare and welfare schemes.",
        "default_occupation": "Homemaker",
        "keywords": ["health", "welfare", "pension", "maternity", "housing", "women", "senior", "child", "insurance", "transport", "energy", "savings"]
    },
    "women": {
        "title": "Women & Child Welfare Schemes",
        "label": "Women & Child Welfare",
        "desc": "Enter maternity, family & welfare details to filter women, girl child, and savings schemes.",
        "default_occupation": "Homemaker",
        "keywords": ["women", "maternity", "child", "girl", "pudhumai penn", "magalir urimai", "pmmvy", "muthulakshmi", "mahila samman", "vetri payanam", "anbu karangal"]
    },
    "seniors": {
        "title": "Senior Citizen & Pension Schemes",
        "label": "Senior Citizen & Pension",
        "desc": "Enter age, pension status & care needs to check old age and pension schemes.",
        "default_occupation": "Any",
        "keywords": ["senior", "pension", "old age", "oap", "atal pension", "apy", "pm-sym", "sym", "pm-kmy"]
    },
    "housing": {
        "title": "Housing & Rooftop Energy Schemes",
        "label": "Housing & Rooftop Energy",
        "desc": "Enter property, house type & energy details to check housing subsidy and rooftop solar schemes.",
        "default_occupation": "Any",
        "keywords": ["housing", "awas", "pmay", "solar", "surya ghar", "energy", "bijli", "rooftop"]
    },
    "special": {
        "title": "Differently Abled & Special Welfare",
        "label": "Differently Abled & Special",
        "desc": "Enter UDID, disability & assistance details to check differently abled and special welfare schemes.",
        "default_occupation": "Any",
        "keywords": ["differently abled", "disability", "udid", "welfare", "destitute", "allowance", "special"]
    }
}

LEVEL_CONFIG = {
    "state": {
        "db_level": "State",
        "title_en": "State Government Schemes Only",
        "title_ta": "மாநில அரசுத் திட்டங்கள் மட்டும்",
        "desc_en": "Filter eligibility across Tamil Nadu State Government welfare schemes only.",
        "desc_ta": "தமிழ்நாடு மாநில அரசுத் திட்டங்களுக்கு மட்டும் தகுதியைச் சரிபார்க்கவும்.",
        "badge_en": "STATE ONLY",
        "badge_ta": "மாநிலம் மட்டும்"
    },
    "central": {
        "db_level": "Central",
        "title_en": "Central Government Schemes Only",
        "title_ta": "மத்திய அரசுத் திட்டங்கள் மட்டும்",
        "desc_en": "Filter eligibility across Central Government schemes only.",
        "desc_ta": "மத்திய அரசுத் திட்டங்களுக்கு மட்டும் தகுதியைச் சரிபார்க்கவும்.",
        "badge_en": "CENTRAL ONLY",
        "badge_ta": "மத்தியம் மட்டும்"
    },
    "both": {
        "db_level": "ALL",
        "title_en": "State & Central Government Schemes (Both)",
        "title_ta": "மாநில மற்றும் மத்திய அரசுத் திட்டங்கள் (இரண்டும்)",
        "desc_en": "Check eligibility across both State and Central Government schemes together.",
        "desc_ta": "மாநிலம் மற்றும் மத்திய அரசுத் திட்டங்கள் இரண்டிலும் தகுதியைச் சரிபார்க்கவும்.",
        "badge_en": "STATE & CENTRAL (BOTH)",
        "badge_ta": "மாநிலம் & மத்தியம் (இரண்டும்)"
    }
}


def _is_admin():
    return 'user_id' in session and session.get('user_role') == 'admin'


def _get_billing_snapshot(conn):
    conn.execute('''
        CREATE TABLE IF NOT EXISTS platform_billing (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            monthly_subscription_fee REAL DEFAULT 10000.0,
            per_transaction_rate REAL DEFAULT 5.0,
            developer_upi_id TEXT DEFAULT 'govassist.dev@okicici',
            payee_name TEXT DEFAULT 'GovAssist AI Developer'
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS billing_payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            billing_cycle TEXT NOT NULL,
            subscription_amount REAL NOT NULL,
            apps_count INTEGER NOT NULL,
            transaction_amount REAL NOT NULL,
            total_amount REAL NOT NULL,
            payment_method TEXT NOT NULL,
            upi_ref_id TEXT NOT NULL,
            status TEXT DEFAULT 'Paid',
            paid_at TEXT NOT NULL
        )
    ''')

    existing_cols = {
        col[1] for col in conn.execute("PRAGMA table_info(platform_billing)").fetchall()
    }
    if "developer_upi_id" not in existing_cols:
        conn.execute(
            "ALTER TABLE platform_billing ADD COLUMN developer_upi_id TEXT DEFAULT 'govassist.dev@okicici'"
        )
    if "payee_name" not in existing_cols:
        conn.execute(
            "ALTER TABLE platform_billing ADD COLUMN payee_name TEXT DEFAULT 'GovAssist AI Developer'"
        )
    conn.commit()

    row = conn.execute(
        "SELECT monthly_subscription_fee, per_transaction_rate, developer_upi_id, payee_name FROM platform_billing LIMIT 1"
    ).fetchone()
    if not row:
        conn.execute(
            """
            INSERT INTO platform_billing
            (monthly_subscription_fee, per_transaction_rate, developer_upi_id, payee_name)
            VALUES (?, ?, ?, ?)
            """,
            (10000.0, 5.0, "govassist.dev@okicici", "GovAssist AI Developer")
        )
        conn.commit()
        monthly_sub, per_tx_rate, upi_id, payee_name = 10000.0, 5.0, "govassist.dev@okicici", "GovAssist AI Developer"
    else:
        monthly_sub = row[0] if row[0] is not None else 10000.0
        per_tx_rate = row[1] if row[1] is not None else 5.0
        upi_id = row[2] or "govassist.dev@okicici"
        payee_name = row[3] or "GovAssist AI Developer"

    total_apps = conn.execute("SELECT COUNT(*) FROM applications").fetchone()[0]
    tx_revenue = total_apps * per_tx_rate
    total_payout = monthly_sub + tx_revenue

    latest_payment = conn.execute(
        "SELECT id, billing_cycle, total_amount, payment_method, upi_ref_id, status, paid_at FROM billing_payments ORDER BY id DESC LIMIT 1"
    ).fetchone()

    upi_params = urllib.parse.urlencode({
        "pa": upi_id,
        "pn": payee_name,
        "am": f"{total_payout:.2f}",
        "cu": "INR",
        "tn": "GovAssist AI B2G Subscription"
    })
    upi_uri = f"upi://pay?{upi_params}"
    qr_url = "https://api.qrserver.com/v1/create-qr-code/?size=180x180&data=" + urllib.parse.quote(upi_uri)

    return {
        "total_apps": total_apps,
        "monthly_sub": monthly_sub,
        "per_tx_rate": per_tx_rate,
        "tx_revenue": tx_revenue,
        "total_developer_earnings": total_payout,
        "upi_id": upi_id,
        "payee_name": payee_name,
        "upi_uri": upi_uri,
        "qr_url": qr_url,
        "latest_payment": latest_payment
    }


def _get_scheme_counts(conn):
    """Return read-only scheme counts from SQLite for auth and dashboard summaries."""
    total_schemes = conn.execute("SELECT COUNT(*) FROM schemes").fetchone()[0]
    state_schemes = conn.execute("SELECT COUNT(*) FROM schemes WHERE level = 'State'").fetchone()[0]
    central_schemes = conn.execute("SELECT COUNT(*) FROM schemes WHERE level = 'Central'").fetchone()[0]
    return total_schemes, state_schemes, central_schemes


def _build_status_bars(status_counts, total_apps):
    """Build real-database status distribution bars."""
    denom = total_apps if total_apps > 0 else 1
    specs = [
        ("Submitted", "Submitted", "indigo"),
        ("Under Review", "Under Review", "amber"),
        ("Approved", "Approved", "emerald"),
        ("Rejected", "Rejected", "rose"),
    ]
    bars = []
    for key, label, color in specs:
        cnt = status_counts.get(key, 0)
        pct = round((cnt / denom) * 100, 1) if total_apps > 0 else 0
        bars.append({"label": label, "count": cnt, "pct": pct, "color": color})
    return bars


def _get_portal_metrics(conn, user_id=None):
    """Aggregate read-only real database metrics for dashboards and analytics."""
    total_schemes, state_schemes, central_schemes = _get_scheme_counts(conn)
    if total_schemes > 0:
        state_pct = round((state_schemes / total_schemes) * 100, 1)
        central_pct = round(100.0 - state_pct, 1)
    else:
        state_pct, central_pct = 0.0, 0.0

    total_apps = conn.execute("SELECT COUNT(*) FROM applications").fetchone()[0]
    total_users = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]

    app_status_rows = conn.execute(
        "SELECT status, COUNT(*) FROM applications GROUP BY status"
    ).fetchall()
    status_counts = {str(r[0] or "Submitted"): int(r[1]) for r in app_status_rows}

    all_schemes_meta = conn.execute("SELECT id, name_en, category FROM schemes").fetchall()
    bar_colors = ["", "emerald", "saffron", "indigo", "amber", "rose"]
    sector_counts = []
    for idx, (slug, cfg) in enumerate(CATEGORY_CONFIG.items()):
        cnt = sum(
            1 for s in all_schemes_meta
            if any(kw in f"{s[2] or ''} {s[1] or ''}".lower() for kw in cfg["keywords"])
        )
        sector_counts.append({
            "name": cfg["label"],
            "count": cnt,
            "color": bar_colors[idx % len(bar_colors)],
        })
    sector_counts.sort(key=lambda item: item["count"], reverse=True)
    top_categories = sector_counts[:6]
    max_cat = max((c["count"] for c in top_categories), default=1) or 1
    for item in top_categories:
        item["pct"] = round((item["count"] / max_cat) * 100, 1)

    user_apps_total = 0
    user_apps_approved = 0
    user_apps_pending = 0
    if user_id is not None and user_id != 0:
        u_rows = conn.execute(
            "SELECT status, COUNT(*) FROM applications WHERE user_id = ? GROUP BY status",
            (user_id,)
        ).fetchall()
        u_map = {str(r[0] or "Submitted"): int(r[1]) for r in u_rows}
        user_apps_total = sum(u_map.values())
        user_apps_approved = u_map.get("Approved", 0)
        user_apps_pending = u_map.get("Submitted", 0) + u_map.get("Under Review", 0)

    return {
        "total_schemes": total_schemes,
        "state_schemes": state_schemes,
        "central_schemes": central_schemes,
        "state_pct": state_pct,
        "central_pct": central_pct,
        "total_apps": total_apps,
        "total_users": total_users,
        "submitted_apps": status_counts.get("Submitted", 0),
        "review_apps": status_counts.get("Under Review", 0),
        "approved_apps": status_counts.get("Approved", 0),
        "rejected_apps": status_counts.get("Rejected", 0),
        "status_bars": _build_status_bars(status_counts, total_apps),
        "top_categories": top_categories,
        "user_apps_total": user_apps_total,
        "user_apps_approved": user_apps_approved,
        "user_apps_pending": user_apps_pending,
    }


@routes_bp.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    next_cat = (request.values.get('cat') or '').strip().lower()
    cat_cfg = CATEGORY_CONFIG.get(next_cat)

    if request.method == 'POST':
        identifier = (request.form.get('mobile') or '').strip()
        password = request.form.get('password') or ''

        # Same admin email & password unlocks Admin Portal & Officer Portal
        if identifier.lower() == CUSTOM_ADMIN_EMAIL.lower() and password == CUSTOM_ADMIN_PASS:
            session['user_id'] = 0
            session['user_name'] = "Admin"
            session['user_role'] = 'admin'
            return redirect(url_for('routes.admin_portal'))

        conn = sqlite3.connect(DB_PATH)
        user_cols = {
            col[1] for col in conn.execute("PRAGMA table_info(users)").fetchall()
        }
        if "email" in user_cols:
            user = conn.execute(
                "SELECT id, name, mobile, password, role FROM users WHERE (mobile = ? OR LOWER(email) = LOWER(?)) AND password = ?",
                (identifier, identifier, password)
            ).fetchone()
        else:
            user = conn.execute(
                "SELECT id, name, mobile, password, role FROM users WHERE mobile = ? AND password = ?",
                (identifier, password)
            ).fetchone()
        conn.close()

        if user:
            session['user_id'] = user[0]
            session['user_name'] = user[1]
            session['user_role'] = 'citizen'
            if cat_cfg:
                session[f'cat_authed_{next_cat}'] = True
                return redirect(url_for('routes.category_portal', cat_slug=next_cat, authed='1'))
            return redirect(url_for('routes.home'))
        else:
            error = "Invalid credentials!"

    conn = sqlite3.connect(DB_PATH)
    total_schemes, state_schemes, central_schemes = _get_scheme_counts(conn)
    conn.close()

    return render_template_string(
        LOGIN_TEMPLATE,
        error=error,
        next_cat=next_cat if cat_cfg else '',
        cat_title=cat_cfg["title"] if cat_cfg else None,
        total_schemes=total_schemes,
        state_schemes=state_schemes,
        central_schemes=central_schemes
    )


@routes_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    error = None
    if request.method == 'POST':
        name = (request.form.get('name') or '').strip()
        mobile = (request.form.get('mobile') or '').strip()
        password = request.form.get('password') or ''

        try:
            conn = sqlite3.connect(DB_PATH)
            conn.execute(
                "INSERT INTO users (name, mobile, password, role) VALUES (?, ?, ?, 'citizen')",
                (name, mobile, password)
            )
            conn.commit()
            conn.close()
            return redirect(url_for('routes.login'))
        except sqlite3.IntegrityError:
            error = "Mobile number already registered!"

    conn = sqlite3.connect(DB_PATH)
    total_schemes, _, _ = _get_scheme_counts(conn)
    conn.close()

    return render_template_string(SIGNUP_TEMPLATE, error=error, total_schemes=total_schemes)


@routes_bp.route('/logout')
def logout():
    clear_chat_session(session)
    session.clear()
    return redirect(url_for('routes.login'))


@routes_bp.route('/')
def home():
    if 'user_id' not in session:
        return redirect(url_for('routes.login'))
    conn = sqlite3.connect(DB_PATH)
    metrics = _get_portal_metrics(conn, user_id=session.get('user_id'))
    conn.close()
    return render_template_string(HUB_TEMPLATE, metrics=metrics)


@routes_bp.route('/citizen')
def citizen_portal():
    if 'user_id' not in session:
        return redirect(url_for('routes.login'))
    return render_template_string(FORM_TEMPLATE)


@routes_bp.route('/citizen/level/<level_slug>')
def level_portal(level_slug):
    if 'user_id' not in session:
        return redirect(url_for('routes.login'))

    cfg = LEVEL_CONFIG.get(level_slug.lower())
    if not cfg:
        return redirect(url_for('routes.citizen_portal'))

    return render_template_string(
        LEVEL_FORM_TEMPLATE,
        level_slug=level_slug.lower(),
        db_level=cfg["db_level"],
        title_en=cfg["title_en"],
        title_ta=cfg["title_ta"],
        desc_en=cfg["desc_en"],
        desc_ta=cfg["desc_ta"],
        badge_en=cfg["badge_en"],
        badge_ta=cfg["badge_ta"]
    )


@routes_bp.route('/citizen/category/<cat_slug>')
def category_portal(cat_slug):
    cfg = CATEGORY_CONFIG.get(cat_slug)
    if not cfg:
        return redirect(url_for('routes.citizen_portal'))

    if 'user_id' not in session:
        return redirect(url_for('routes.login', cat=cat_slug))

    if request.args.get('authed') == '1' and session.pop(f'cat_authed_{cat_slug}', None):
        return render_template_string(
            CATEGORY_FORM_TEMPLATE,
            cat_slug=cat_slug,
            cat_title=cfg["title"],
            cat_label=cfg["label"],
            cat_desc=cfg["desc"],
            default_occupation=cfg["default_occupation"]
        )

    session.pop(f'cat_authed_{cat_slug}', None)
    return redirect(url_for('routes.login', cat=cat_slug))


@routes_bp.route('/admin')
def admin_portal():
    if not _is_admin():
        return redirect(url_for('routes.login'))

    conn = sqlite3.connect(DB_PATH)
    schemes = conn.execute("SELECT * FROM schemes ORDER BY id ASC").fetchall()
    snap = _get_billing_snapshot(conn)
    admin_metrics = _get_portal_metrics(conn)
    conn.close()

    return render_template_string(
        ADMIN_TEMPLATE,
        schemes=schemes,
        admin_metrics=admin_metrics,
        **snap
    )


@routes_bp.route('/admin/update-subscription', methods=['POST'])
def update_subscription():
    if not _is_admin():
        return redirect(url_for('routes.login'))

    try:
        sub_fee = float(request.form.get('monthly_subscription_fee') or 10000.0)
        if sub_fee < 0:
            sub_fee = 10000.0
    except ValueError:
        sub_fee = 10000.0

    upi_id = (request.form.get('developer_upi_id') or 'govassist.dev@okicici').strip()

    conn = sqlite3.connect(DB_PATH)
    _get_billing_snapshot(conn)
    conn.execute(
        "UPDATE platform_billing SET monthly_subscription_fee = ?, developer_upi_id = ?",
        (sub_fee, upi_id)
    )
    conn.commit()
    conn.close()
    return redirect(url_for('routes.b2g_billing_view'))


@routes_bp.route('/admin/pay-subscription', methods=['POST'])
def pay_subscription():
    if not _is_admin():
        return redirect(url_for('routes.login'))

    payment_method = (request.form.get('payment_method') or 'Google Pay (GPay UPI)').strip()
    custom_ref = (request.form.get('upi_ref_id') or '').strip()
    billing_cycle = datetime.now().strftime("%B %Y")
    paid_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    conn = sqlite3.connect(DB_PATH)
    snap = _get_billing_snapshot(conn)
    ref_id = custom_ref if custom_ref else f"GPAY-{datetime.now().strftime('%Y%m%d%H%M%S')}"

    conn.execute(
        """
        INSERT INTO billing_payments
        (billing_cycle, subscription_amount, apps_count, transaction_amount, total_amount, payment_method, upi_ref_id, status, paid_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, 'Paid', ?)
        """,
        (
            billing_cycle,
            snap["monthly_sub"],
            snap["total_apps"],
            snap["tx_revenue"],
            snap["total_developer_earnings"],
            payment_method,
            ref_id,
            paid_at
        )
    )
    conn.commit()
    conn.close()
    return redirect(url_for('routes.b2g_billing_view'))


@routes_bp.route('/admin/billing')
def b2g_billing_view():
    if not _is_admin():
        return redirect(url_for('routes.login'))

    conn = sqlite3.connect(DB_PATH)
    snap = _get_billing_snapshot(conn)
    payments = conn.execute(
        "SELECT id, billing_cycle, total_amount, payment_method, upi_ref_id, status, paid_at FROM billing_payments ORDER BY id DESC"
    ).fetchall()
    conn.close()

    total_payout = snap["total_developer_earnings"]
    if total_payout > 0:
        sub_pct = round((snap["monthly_sub"] / total_payout) * 100, 1)
        tx_pct = round(100.0 - sub_pct, 1)
    else:
        sub_pct, tx_pct = 100.0, 0.0

    return render_template_string(
        BILLING_TEMPLATE,
        payments=payments,
        sub_pct=sub_pct,
        tx_pct=tx_pct,
        **snap
    )


@routes_bp.route('/admin/add-scheme', methods=['POST'])
def admin_add_scheme():
    if not _is_admin():
        return redirect(url_for('routes.login'))

    name_en = request.form.get('name_en', '').strip()
    benefit = request.form.get('benefit', '').strip()
    category = request.form.get('category', 'General').strip()
    level = request.form.get('level', 'State').strip()
    state = "Tamil Nadu" if level == "State" else "All India"
    try:
        max_income = int(request.form.get('max_income') or 500000)
    except ValueError:
        max_income = 500000
    try:
        min_age = int(request.form.get('min_age') or 18)
    except ValueError:
        min_age = 18
    official_url = request.form.get('official_url', 'https://tn.gov.in/').strip()
    docs_raw = request.form.get('documents', '')
    docs = [d.strip() for d in docs_raw.split(',') if d.strip()]

    rules = {"max_income": max_income, "min_age": min_age}

    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO schemes (name_en, category, level, state, benefit, official_url, rules, documents) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (name_en, category, level, state, benefit, official_url, json.dumps(rules), json.dumps(docs))
    )
    conn.commit()
    conn.close()
    return redirect(url_for('routes.admin_portal'))


@routes_bp.route('/admin/delete-scheme/<int:scheme_id>', methods=['POST'])
def admin_delete_scheme(scheme_id):
    if not _is_admin():
        return redirect(url_for('routes.login'))

    conn = sqlite3.connect(DB_PATH)
    conn.execute("DELETE FROM schemes WHERE id = ?", (scheme_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('routes.admin_portal'))


@routes_bp.route('/officer')
def officer_portal():
    if not _is_admin():
        return redirect(url_for('routes.login'))

    conn = sqlite3.connect(DB_PATH)
    apps = conn.execute("SELECT * FROM applications ORDER BY id DESC").fetchall()
    conn.close()

    statuses = ["Submitted", "Under Review", "Approved", "Rejected"]
    status_counts = {st: 0 for st in statuses}
    if apps:
        rows = []
        for a in apps:
            status_val = str(a[6] or 'Submitted')
            status_counts[status_val] = status_counts.get(status_val, 0) + 1
            safe_status = html.escape(status_val)
            status_cls = safe_status.replace(' ', '-')
            search_blob = html.escape(f"{a[0]} {a[2]} {a[4]} {a[7]} {status_val}")
            options_html = "".join(
                f'<option value="{st}"{" selected" if status_val == st else ""}>{st}</option>'
                for st in statuses
            )
            rows.append(
                f'<tr data-filter-item data-item-filter="{safe_status}" data-search-text="{search_blob}">'
                f'<td class="mono num-tabular">#{a[0]}</td>'
                f'<td><strong>{html.escape(str(a[2] or ""))}</strong></td>'
                f'<td>{html.escape(str(a[4] or ""))}</td>'
                f'<td class="mono" style="font-size:0.8rem;">{html.escape(str(a[7] or ""))}</td>'
                f'<td><span class="status-badge status-{status_cls}">{safe_status}</span></td>'
                f'<td>'
                f'<form action="/update-status" method="POST" class="inline-update-form">'
                f'<input type="hidden" name="app_id" value="{a[0]}">'
                f'<select name="status">{options_html}</select>'
                f'<button type="submit" class="btn btn-emerald btn-sm">Save</button>'
                f'</form>'
                f'</td>'
                f'</tr>'
            )
        rows_html = "".join(rows)
    else:
        rows_html = '<tr><td colspan="6" style="text-align:center; color:#64748b; padding:28px;">No applications for verification.</td></tr>'

    officer_metrics = {
        "total": len(apps),
        "submitted": status_counts.get("Submitted", 0),
        "under_review": status_counts.get("Under Review", 0),
        "approved": status_counts.get("Approved", 0),
        "rejected": status_counts.get("Rejected", 0),
        "status_bars": _build_status_bars(status_counts, len(apps)),
    }

    return render_template_string(OFFICER_TEMPLATE, apps=apps, rows_html=rows_html, officer_metrics=officer_metrics)


@routes_bp.route('/check-eligibility', methods=['POST'])
def check_eligibility():
    if 'user_id' not in session:
        return redirect(url_for('routes.login'))

    try:
        age_raw = (request.form.get('age') or '0').strip()
        income_raw = (request.form.get('income') or '0').strip()
        try:
            age = int(age_raw) if age_raw else 0
        except ValueError:
            age = 0
        try:
            income = float(income_raw) if income_raw else 0.0
        except ValueError:
            income = 0.0

        gender = request.form.get('gender', 'Male')
        occupation = request.form.get('occupation', 'Any')
        land_owner = request.form.get('land_owner') == 'Yes'
        category_slug = (request.form.get('category_slug') or '').strip()
        level_filter = (request.form.get('level_filter') or 'ALL').strip()

        extra_profile = {
            "course_level": request.form.get('course_level', ''),
            "stream": request.form.get('stream', ''),
            "study_year": request.form.get('study_year', ''),
            "first_graduate": request.form.get('first_graduate', ''),
            "institution_type": request.form.get('institution_type', ''),
            "ownership_type": request.form.get('ownership_type', ''),
            "land_acres": request.form.get('land_acres', ''),
            "irrigation_source": request.form.get('irrigation_source', ''),
            "business_stage": request.form.get('business_stage', ''),
            "udyam_status": request.form.get('udyam_status', ''),
            "capital_need": request.form.get('capital_need', ''),
            "maternity_status": request.form.get('maternity_status', ''),
            "marital_status": request.form.get('marital_status', ''),
            "existing_pension": request.form.get('existing_pension', ''),
            "senior_need": request.form.get('senior_need', ''),
            "has_plot": request.form.get('has_plot', ''),
            "housing_need": request.form.get('housing_need', ''),
            "udid_available": request.form.get('udid_available', ''),
            "special_need": request.form.get('special_need', '')
        }
        session['last_extra_profile'] = {k: v for k, v in extra_profile.items() if v}
        citizen_profile_raw = {
            "name": (request.form.get('name') or session.get('user_name') or '').strip(),
            "age": age if age_raw else None,
            "gender": (request.form.get('gender') or '').strip(),
            "state": (request.form.get('state') or '').strip(),
            "district": (request.form.get('district') or '').strip(),
            "income": income if income_raw else None,
            "ration_card": (request.form.get('ration_card') or '').strip(),
            "occupation": (request.form.get('occupation') or '').strip(),
            "land_owner": land_owner,
            "category_slug": category_slug,
            "level_filter": level_filter,
        }
        session['last_citizen_profile'] = {
            k: v for k, v in citizen_profile_raw.items() if v not in (None, '')
        }

        if category_slug == 'agriculture' and extra_profile["ownership_type"] == "Patta Owner":
            land_owner = True

        conn = sqlite3.connect(DB_PATH)
        all_schemes = conn.execute("SELECT * FROM schemes").fetchall()
        conn.close()

        cat_cfg = CATEGORY_CONFIG.get(category_slug)
        level_text = "State Only" if level_filter == "State" else ("Central Only" if level_filter == "Central" else "State & Central")
        scope_label = f"{cat_cfg['label']} • {level_text}" if cat_cfg else level_text

        default_docs = ["Aadhaar Card", "PAN Card", "Income Certificate", "Community / Residence Proof"]
        matched_items = []

        for s in all_schemes:
            try:
                rules = json.loads(s[7]) if s[7] else {}
            except (ValueError, TypeError):
                rules = {}
            is_eligible = True

            if level_filter in ("State", "Central") and (s[3] or '').strip() != level_filter:
                is_eligible = False

            if is_eligible and 'min_age' in rules and age < rules['min_age']:
                is_eligible = False
            if is_eligible and 'max_age' in rules and age > rules['max_age']:
                is_eligible = False
            if is_eligible and 'max_income' in rules and income > rules['max_income']:
                is_eligible = False
            if is_eligible and 'gender' in rules and gender not in rules['gender']:
                is_eligible = False
            if is_eligible and 'occupation' in rules and occupation and occupation != 'Any' and occupation not in rules['occupation']:
                is_eligible = False
            if is_eligible and rules.get('land_required', False) and not land_owner:
                is_eligible = False

            if is_eligible and cat_cfg:
                scheme_cat_text = f"{s[2] or ''} {s[1] or ''}".lower()
                if not any(kw in scheme_cat_text for kw in cat_cfg["keywords"]):
                    is_eligible = False

            if is_eligible:
                try:
                    parsed_docs = json.loads(s[8]) if s[8] else []
                except (ValueError, TypeError):
                    parsed_docs = []
                docs_list = [str(d).strip() for d in parsed_docs if str(d).strip()] if parsed_docs else default_docs
                portal_url = (s[6] or '').strip() or "https://tn.gov.in/"
                if not portal_url.startswith(("http://", "https://")):
                    portal_url = "https://" + portal_url

                matched_items.append({
                    "scheme": s,
                    "documents": docs_list,
                    "portal_url": portal_url
                })

        session['last_matched_ids'] = [item["scheme"][0] for item in matched_items]
        return render_template_string(
            RESULT_TEMPLATE,
            matched_items=matched_items,
            matched_count=len(matched_items),
            scope_label=scope_label,
            default_level=level_filter if level_filter in ("State", "Central") else "ALL"
        )
    except Exception as e:
        return f"<div style='padding:40px; font-family:sans-serif;'><h3>Error:</h3><p>{str(e)}</p><br><a href='/citizen'>Back</a></div>"


@routes_bp.route('/apply-scheme', methods=['POST'])
def apply_scheme():
    if 'user_id' not in session:
        return redirect(url_for('routes.login'))

    try:
        scheme_id = int(request.form.get('scheme_id') or 0)
    except ValueError:
        scheme_id = 0

    applied_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    citizen_name = session.get('user_name', 'Citizen')

    conn = sqlite3.connect(DB_PATH)
    scheme = conn.execute("SELECT id, name_en, benefit FROM schemes WHERE id = ?", (scheme_id,)).fetchone()
    if scheme:
        conn.execute(
            "INSERT INTO applications (user_id, citizen_name, scheme_id, scheme_name, benefit, status, applied_at) VALUES (?, ?, ?, ?, ?, 'Submitted', ?)",
            (
                session['user_id'], citizen_name,
                scheme[0], scheme[1], scheme[2], applied_at
            )
        )
        conn.commit()
    conn.close()
    return redirect(url_for('routes.status_tracker'))


@routes_bp.route('/status-tracker')
def status_tracker():
    if 'user_id' not in session:
        return redirect(url_for('routes.login'))

    conn = sqlite3.connect(DB_PATH)
    apps = conn.execute("SELECT * FROM applications WHERE user_id = ? ORDER BY id DESC", (session['user_id'],)).fetchall()
    conn.close()

    status_counts = {"Submitted": 0, "Under Review": 0, "Approved": 0, "Rejected": 0}
    if apps:
        rows = []
        for a in apps:
            status_val = str(a[6] or 'Submitted')
            status_counts[status_val] = status_counts.get(status_val, 0) + 1
            safe_status = html.escape(status_val)
            status_cls = safe_status.replace(' ', '-')
            search_blob = html.escape(f"{a[0]} {a[4]} {a[5]} {a[7]} {status_val}")
            rows.append(
                f'<tr data-filter-item data-item-filter="{safe_status}" data-search-text="{search_blob}">'
                f'<td class="mono num-tabular">#{a[0]}</td>'
                f'<td><strong>{html.escape(str(a[4] or ""))}</strong></td>'
                f'<td>{html.escape(str(a[5] or ""))}</td>'
                f'<td class="mono" style="font-size:0.8rem;">{html.escape(str(a[7] or ""))}</td>'
                f'<td><span class="status-badge status-{status_cls}">{safe_status}</span></td>'
                f'</tr>'
            )
        rows_html = "".join(rows)
    else:
        rows_html = '<tr><td colspan="5" style="text-align:center; color:#64748b; padding:28px;">No applications submitted yet.</td></tr>'

    status_summary = {
        "total": len(apps),
        "submitted": status_counts.get("Submitted", 0),
        "under_review": status_counts.get("Under Review", 0),
        "approved": status_counts.get("Approved", 0),
        "rejected": status_counts.get("Rejected", 0),
    }

    return render_template_string(STATUS_TEMPLATE, apps=apps, rows_html=rows_html, status_summary=status_summary)


@routes_bp.route('/update-status', methods=['POST'])
def update_status():
    if not _is_admin():
        return redirect(url_for('routes.login'))

    try:
        app_id = int(request.form.get('app_id') or 0)
    except ValueError:
        app_id = 0

    new_status = request.form.get('status', 'Submitted')
    conn = sqlite3.connect(DB_PATH)
    conn.execute("UPDATE applications SET status = ? WHERE id = ?", (new_status, app_id))
    conn.commit()
    conn.close()
    return redirect(url_for('routes.officer_portal'))


@routes_bp.route('/download-report')
def download_report():
    if 'user_id' not in session:
        return redirect(url_for('routes.login'))

    matched_ids = session.get('last_matched_ids', [])
    conn = sqlite3.connect(DB_PATH)
    if matched_ids:
        placeholders = ",".join("?" for _ in matched_ids)
        rows = conn.execute(f"SELECT * FROM schemes WHERE id IN ({placeholders})", matched_ids).fetchall()
    else:
        rows = conn.execute("SELECT * FROM schemes").fetchall()
    conn.close()

    lines = [
        "GOVASSIST AI - ELIGIBILITY & DOCUMENT REPORT",
        f"Citizen Name : {session.get('user_name', 'Citizen')}",
        f"Generated At : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "=" * 55,
        ""
    ]

    for idx, s in enumerate(rows, start=1):
        try:
            docs = json.loads(s[8]) if s[8] else []
        except (ValueError, TypeError):
            docs = []
        lines.append(f"{idx}. {s[1]} ({s[3]} Govt - {s[2]})")
        lines.append(f"   Benefit : {s[5]}")
        lines.append(f"   Portal  : {s[6] or 'https://tn.gov.in/'}")
        lines.append(f"   Docs    : {', '.join(docs) if docs else 'Aadhaar Card, PAN Card, Income Certificate'}")
        lines.append("-" * 55)

    report_text = "\n".join(lines)
    return Response(
        report_text,
        mimetype="text/plain",
        headers={"Content-Disposition": "attachment;filename=GovAssist_AI_Eligibility_Report.txt"}
    )