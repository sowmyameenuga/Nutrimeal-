import os
from datetime import timedelta

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Application configuration."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "jwt-secret-key-change-in-production")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=7)

    db_url = os.environ.get("DATABASE_URL")
    if not db_url:
        candidate_url = "postgresql://nutrimeal_db_2_user:tWZWQojLdLTleKhZ3p2Q7al61L7DWbEJ@dpg-dchqkgdg1s2s73cs4ig0-a.oregon-postgres.render.com/nutrimeal_db_2?sslmode=require"
        try:
            import psycopg2
            conn = psycopg2.connect(candidate_url, connect_timeout=3)
            conn.close()
            db_url = candidate_url
        except Exception:
            print("\n[Warning] Connection to Render PostgreSQL failed/timed out (local network/firewall or IP access rule blocking port 5432).")
            print("[Warning] Falling back to local SQLite database so the app can start.")
            db_url = f"sqlite:///{os.path.join(BASE_DIR, 'nutrition_app.db')}"
        
    if db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql://", 1)

    SQLALCHEMY_DATABASE_URI = db_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False

