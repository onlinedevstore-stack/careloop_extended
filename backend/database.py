from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from pathlib import Path
import os

BACKEND_DIR = Path(__file__).resolve().parent

try:
    from dotenv import load_dotenv
    load_dotenv(BACKEND_DIR / ".env")
    load_dotenv()
except ImportError:
    pass

# Use MySQL with pymysql
# Password contains an @ symbol, so it must be URL encoded as %40
DEFAULT_DATABASE_URL = "mysql+pymysql://root:Prasant2457%40@localhost/careloop"
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)

if SQLALCHEMY_DATABASE_URL.startswith("sqlite:///./"):
    relative_db_path = SQLALCHEMY_DATABASE_URL.removeprefix("sqlite:///./")
    SQLALCHEMY_DATABASE_URL = f"sqlite:///{(BACKEND_DIR / relative_db_path).resolve()}"

engine_kwargs = {}
if SQLALCHEMY_DATABASE_URL.startswith("sqlite"):
    engine_kwargs["connect_args"] = {"check_same_thread": False}

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    **engine_kwargs,
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
