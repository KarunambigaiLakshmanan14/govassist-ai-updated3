import os
import sqlite3
from dotenv import load_dotenv
from flask import Flask
from db import init_db, DB_PATH
from routes import routes_bp
from chatbot_routes import chatbot_bp

_BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
_APP_DIR = os.path.dirname(_BACKEND_DIR)
_ROOT_DIR = os.path.dirname(_APP_DIR)
load_dotenv(os.path.join(_APP_DIR, ".env"), override=False)
load_dotenv(os.path.join(_ROOT_DIR, ".env"), override=False)

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "govassist-secret-key")
app.config["DB_PATH"] = DB_PATH
app.register_blueprint(routes_bp)
app.register_blueprint(chatbot_bp)


def init_b2g_billing():
    """Ensure users email column, B2G billing config, and payment records tables exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    user_cols = {
        col[1] for col in cursor.execute("PRAGMA table_info(users)").fetchall()
    }
    if user_cols and "email" not in user_cols:
        cursor.execute("ALTER TABLE users ADD COLUMN email TEXT")

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS platform_billing (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            monthly_subscription_fee REAL DEFAULT 10000.0,
            per_transaction_rate REAL DEFAULT 5.0,
            developer_upi_id TEXT DEFAULT 'govassist.dev@okicici',
            payee_name TEXT DEFAULT 'GovAssist AI Developer'
        )
    ''')

    cursor.execute('''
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
        col[1] for col in cursor.execute("PRAGMA table_info(platform_billing)").fetchall()
    }
    if "developer_upi_id" not in existing_cols:
        cursor.execute(
            "ALTER TABLE platform_billing ADD COLUMN developer_upi_id TEXT DEFAULT 'govassist.dev@okicici'"
        )
    if "payee_name" not in existing_cols:
        cursor.execute(
            "ALTER TABLE platform_billing ADD COLUMN payee_name TEXT DEFAULT 'GovAssist AI Developer'"
        )

    cursor.execute("SELECT COUNT(*) FROM platform_billing")
    if cursor.fetchone()[0] == 0:
        cursor.execute(
            """
            INSERT INTO platform_billing
            (monthly_subscription_fee, per_transaction_rate, developer_upi_id, payee_name)
            VALUES (?, ?, ?, ?)
            """,
            (10000.0, 5.0, "govassist.dev@okicici", "GovAssist AI Developer")
        )
    else:
        cursor.execute(
            "UPDATE platform_billing SET monthly_subscription_fee = 10000.0 WHERE monthly_subscription_fee = 50000.0"
        )

    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    init_b2g_billing()
    app.run(debug=True)