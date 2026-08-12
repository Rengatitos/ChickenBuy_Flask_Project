import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-only-change-me')
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        f"sqlite:///{BASE_DIR / 'instance' / 'chickenbuy.sqlite'}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    APP_ENV = os.getenv('APP_ENV', 'development')
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    SESSION_COOKIE_SECURE = os.getenv('SESSION_COOKIE_SECURE', '0') == '1'
    ANALYSIS_PERIOD_DEFAULT = int(os.getenv('ANALYSIS_PERIOD_DEFAULT', '30'))
    REPLENISHMENT_DAYS_DEFAULT = int(os.getenv('REPLENISHMENT_DAYS_DEFAULT', '3'))
    SAFETY_STOCK_DEFAULT = float(os.getenv('SAFETY_STOCK_DEFAULT', '0'))
    STOCKOUT_THRESHOLD_DEFAULT = float(os.getenv('STOCKOUT_THRESHOLD_DEFAULT', '3'))
