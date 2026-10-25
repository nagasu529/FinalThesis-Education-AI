"""Database engine setup, WAL configuration and session management."""

import os
from contextlib import contextmanager
from typing import Generator
from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker, Session

from app.settings import settings
from app.models import Base


@event.listens_for(Engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    """Enforces SQLite WAL journal mode and foreign key constraints."""
    cursor = dbapi_connection.cursor()
    try:
        cursor.execute("PRAGMA journal_mode=WAL")
        cursor.execute("PRAGMA foreign_keys=ON")
    except Exception:
        pass
    finally:
        cursor.close()


def get_engine(database_url: str = None) -> Engine:
    """Builds and returns a SQLAlchemy Engine."""
    url = database_url or settings.database_url
    # Ensure directory exists for sqlite file
    if url.startswith("sqlite:///"):
        file_path = url.replace("sqlite:///", "")
        dir_name = os.path.dirname(file_path)
        if dir_name and not os.path.exists(dir_name):
            os.makedirs(dir_name, exist_ok=True)

    connect_args = {}
    if "sqlite" in url:
        connect_args["check_same_thread"] = False

    return create_engine(url, connect_args=connect_args)


def get_session_factory(engine: Engine = None) -> sessionmaker:
    """Creates a session factory bound to the engine."""
    eng = engine or get_engine()
    return sessionmaker(autocommit=False, autoflush=False, bind=eng)


# Global default engine and session factory
engine = get_engine()
SessionLocal = get_session_factory(engine)


def init_db(target_engine: Engine = None) -> None:
    """Initializes tables for development and testing."""
    eng = target_engine or engine
    Base.metadata.create_all(bind=eng)


@contextmanager
def get_db() -> Generator[Session, None, None]:
    """Context manager for managing transactional database sessions."""
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
