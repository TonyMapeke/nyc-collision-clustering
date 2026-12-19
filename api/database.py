import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine

# uvicorn doesn't always run from the project root, so point at .env directly
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def database_url():
    # hosted databases give you one connection string, so use it when it's set
    url = os.environ.get("DATABASE_URL")
    if url:
        # newer SQLAlchemy reads a plain postgresql:// as psycopg 3, but this project uses psycopg2
        return url.replace("postgresql://", "postgresql+psycopg2://", 1)

    # otherwise build it from the local settings in .env
    user = os.environ.get("BRONX_DB_USER", "postgres")
    password = os.environ["BRONX_DB_PASSWORD"]
    host = os.environ.get("BRONX_DB_HOST", "localhost")
    port = os.environ.get("BRONX_DB_PORT", "5432")
    name = os.environ.get("BRONX_DB_NAME", "bronx_collisions")
    return f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{name}"


engine = create_engine(
    database_url(),
    pool_pre_ping=True,  # drop dead connections instead of erroring on the next request
)