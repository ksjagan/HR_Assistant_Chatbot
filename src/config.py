from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv


load_dotenv()

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
RAW_EMPLOYEE_DATA = DATA_DIR / "raw" / "employees.csv"
PROCESSED_EMPLOYEE_DATA = DATA_DIR / "processed" / "employee_features.csv"
POLICY_DIR = DATA_DIR / "policies"
MODEL_DIR = ROOT_DIR / "models"
MODEL_PATH = MODEL_DIR / "satisfaction_model.pkl"
MODEL_METADATA_PATH = MODEL_DIR / "model_metadata.json"
DB_PATH = ROOT_DIR / "db" / "hr_assistant.db"
VECTORSTORE_DIR = ROOT_DIR / "db" / "policy_vectorstore"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
ML_API_URL = os.getenv("ML_API_URL", "http://127.0.0.1:8001")
