from sqlmodel import create_engine, Session
from typing import Generator
import os
from sqlalchemy.pool import NullPool

# Get database URL from environment - expects PostgreSQL connection string
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is not set")

# Create engine with NullPool for Neon compatibility
engine = create_engine(
    DATABASE_URL,
    echo=True,
    poolclass=NullPool,
    connect_args={
        "sslmode": "require"  # Ensure SSL is required for Neon
    }
)

def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session