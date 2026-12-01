import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_DIR = os.path.join(ROOT_DIR, "GovAssist_AI")

for p in (ROOT_DIR, PROJECT_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

from app.backend.app import app
