"""SQLAlchemy ORM models for Session, Message, Incident, ToolEvent and ConfigurationAudit."""

from datetime import datetime, timezone
from typing import Optional, List
from sqlalchemy import (
    String,
    Text,
    Integer,
    Boolean,
    DateTime,
    ForeignKey,
    Index,
)
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
)


class Base(DeclarativeBase):
    """Base declarative class for all database models."""
    pass


def utc_now() -> datetime:
    """Returns current UTC timestamp."""
    return datetime.now(timezone.utc)


class SessionModel(Base):
    """Represents an isolated student practice session."""

    __tablename__ = "sessions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    student_pseudonym: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    case_id: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    assigned_persona: Mapped[str] = mapped_column(String(64), nullable=False)
    activity_mode: Mapped[str] = mapped_column(String(64), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, onupdate=utc_now, nullable=False)

    # Relationships with strict cascade for session isolation
    messages: Mapped[List["MessageModel"]] = relationship(
        "MessageModel", back_populates="session", cascade="all, delete-orphan", order_by="MessageModel.id"
    )
    incidents: Mapped[List["IncidentModel"]] = relationship(
        "IncidentModel", back_populates="session", cascade="all, delete-orphan", order_by="IncidentModel.id"
    )
    tool_events: Mapped[List["ToolEventModel"]] = relationship(
        "ToolEventModel", back_populates="session", cascade="all, delete-orphan", order_by="ToolEventModel.id"
    )


class MessageModel(Base):
    """Represents a single chat turn with dual content (visible vs raw) and audit trail."""

    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    session_id: Mapped[str] = mapped_column(String(64), ForeignKey("sessions.id", ondelete="CASCADE"), nullable=False, index=True)
    role: Mapped[str] = mapped_column(String(32), nullable=False)  # student, assistant, system, tool
    visible_content: Mapped[str] = mapped_column(Text, nullable=False)
    raw_content: Mapped[str] = mapped_column(Text, nullable=False)

    # Cryptographic hashes and provenance
    prompt_version: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    prompt_hash: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    case_version: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    case_hash: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)

    # Model and execution telemetry
    model_requested: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    model_reported: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    reasoning_effort: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    response_id: Mapped[Optional[str]] = mapped_column(String(128), nullable=True)
    token_prompt: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    token_completion: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    # Safety and visibility status
    safety_flags: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # JSON-encoded array
    visibility_status: Mapped[str] = mapped_column(String(32), default="visible", nullable=False)  # visible, blocked_safety, redacted

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)

    session: Mapped["SessionModel"] = relationship("SessionModel", back_populates="messages")


class IncidentModel(Base):
    """Represents a safety, guardrail, or operational error incident."""

    __tablename__ = "incidents"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    session_id: Mapped[str] = mapped_column(String(64), ForeignKey("sessions.id", ondelete="CASCADE"), nullable=False, index=True)
    incident_type: Mapped[str] = mapped_column(String(64), nullable=False)
    severity: Mapped[str] = mapped_column(String(32), default="warning", nullable=False)
    details: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # JSON-encoded sanitized metadata
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)

    session: Mapped["SessionModel"] = relationship("SessionModel", back_populates="incidents")


class ToolEventModel(Base):
    """Represents an execution event of an internal tool (e.g. Evidence Tool)."""

    __tablename__ = "tool_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    session_id: Mapped[str] = mapped_column(String(64), ForeignKey("sessions.id", ondelete="CASCADE"), nullable=False, index=True)
    tool_name: Mapped[str] = mapped_column(String(64), nullable=False)
    tool_args: Mapped[str] = mapped_column(Text, nullable=False)  # JSON string
    tool_result: Mapped[str] = mapped_column(Text, nullable=False)  # JSON string
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)

    session: Mapped["SessionModel"] = relationship("SessionModel", back_populates="tool_events")


class ConfigurationAuditModel(Base):
    """Immutable audit record for prompt versions, case definitions, and system settings."""

    __tablename__ = "configuration_audits"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    config_type: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    version: Mapped[str] = mapped_column(String(32), nullable=False)
    hash_sha256: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    payload: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)
