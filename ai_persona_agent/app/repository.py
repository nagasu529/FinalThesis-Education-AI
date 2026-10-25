"""Data access layer repositories for Sessions, Messages, Incidents, and Audits."""

from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import (
    SessionModel,
    MessageModel,
    IncidentModel,
    ToolEventModel,
    ConfigurationAuditModel,
)


class SessionRepository:
    """Manages session creation, state, and strict isolation."""

    def __init__(self, db: Session):
        self.db = db

    def create_session(
        self,
        session_id: str,
        student_pseudonym: str,
        case_id: str,
        assigned_persona: str,
        activity_mode: str,
    ) -> SessionModel:
        """Creates and persists a new session."""
        session = SessionModel(
            id=session_id,
            student_pseudonym=student_pseudonym,
            case_id=case_id,
            assigned_persona=assigned_persona,
            activity_mode=activity_mode,
            is_active=True,
        )
        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)
        return session

    def get_session(self, session_id: str) -> Optional[SessionModel]:
        """Retrieves a session by its unique ID."""
        stmt = select(SessionModel).where(SessionModel.id == session_id)
        return self.db.scalars(stmt).first()

    def list_active_sessions(self) -> List[SessionModel]:
        """Lists all currently active sessions."""
        stmt = select(SessionModel).where(SessionModel.is_active == True).order_by(SessionModel.created_at.desc())
        return list(self.db.scalars(stmt).all())

    def list_all_sessions(self) -> List[SessionModel]:
        """Lists all recorded sessions ordered by creation date."""
        stmt = select(SessionModel).order_by(SessionModel.created_at.desc())
        return list(self.db.scalars(stmt).all())

    def close_session(self, session_id: str) -> bool:
        """Marks a session as inactive."""
        session = self.get_session(session_id)
        if not session:
            return False
        session.is_active = False
        self.db.commit()
        return True


class MessageRepository:
    """Manages chat messages with stable ordering and dual-content tracking."""

    def __init__(self, db: Session):
        self.db = db

    def add_message(
        self,
        session_id: str,
        role: str,
        visible_content: str,
        raw_content: str,
        prompt_version: Optional[str] = None,
        prompt_hash: Optional[str] = None,
        case_version: Optional[str] = None,
        case_hash: Optional[str] = None,
        model_requested: Optional[str] = None,
        model_reported: Optional[str] = None,
        reasoning_effort: Optional[str] = None,
        response_id: Optional[str] = None,
        token_prompt: int = 0,
        token_completion: int = 0,
        safety_flags: Optional[str] = None,
        visibility_status: str = "visible",
    ) -> MessageModel:
        """Stores a message record linked to a session."""
        message = MessageModel(
            session_id=session_id,
            role=role,
            visible_content=visible_content,
            raw_content=raw_content,
            prompt_version=prompt_version,
            prompt_hash=prompt_hash,
            case_version=case_version,
            case_hash=case_hash,
            model_requested=model_requested,
            model_reported=model_reported,
            reasoning_effort=reasoning_effort,
            response_id=response_id,
            token_prompt=token_prompt,
            token_completion=token_completion,
            safety_flags=safety_flags,
            visibility_status=visibility_status,
        )
        self.db.add(message)
        self.db.commit()
        self.db.refresh(message)
        return message

    def get_messages_for_session(self, session_id: str) -> List[MessageModel]:
        """Retrieves messages strictly belonging to the given session in sequential order."""
        stmt = (
            select(MessageModel)
            .where(MessageModel.session_id == session_id)
            .order_by(MessageModel.id.asc())
        )
        return list(self.db.scalars(stmt).all())


class IncidentRepository:
    """Manages safety and guardrail incident records."""

    def __init__(self, db: Session):
        self.db = db

    def record_incident(
        self,
        session_id: str,
        incident_type: str,
        severity: str = "warning",
        details: Optional[str] = None,
    ) -> IncidentModel:
        """Records a new guardrail or operational incident."""
        incident = IncidentModel(
            session_id=session_id,
            incident_type=incident_type,
            severity=severity,
            details=details,
        )
        self.db.add(incident)
        self.db.commit()
        self.db.refresh(incident)
        return incident

    def get_incidents_for_session(self, session_id: str) -> List[IncidentModel]:
        """Retrieves incidents for a specific session."""
        stmt = (
            select(IncidentModel)
            .where(IncidentModel.session_id == session_id)
            .order_by(IncidentModel.id.asc())
        )
        return list(self.db.scalars(stmt).all())


class AuditRepository:
    """Manages immutable configuration snapshots and tool event logs."""

    def __init__(self, db: Session):
        self.db = db

    def record_config_snapshot(
        self,
        config_type: str,
        version: str,
        hash_sha256: str,
        payload: str,
    ) -> ConfigurationAuditModel:
        """Creates an immutable snapshot of a configuration or prompt version."""
        snapshot = ConfigurationAuditModel(
            config_type=config_type,
            version=version,
            hash_sha256=hash_sha256,
            payload=payload,
        )
        self.db.add(snapshot)
        self.db.commit()
        self.db.refresh(snapshot)
        return snapshot

    def get_config_snapshots(self, config_type: str) -> List[ConfigurationAuditModel]:
        """Retrieves recorded snapshots for a specific configuration type."""
        stmt = (
            select(ConfigurationAuditModel)
            .where(ConfigurationAuditModel.config_type == config_type)
            .order_by(ConfigurationAuditModel.id.desc())
        )
        return list(self.db.scalars(stmt).all())

    def record_tool_event(
        self,
        session_id: str,
        tool_name: str,
        tool_args: str,
        tool_result: str,
    ) -> ToolEventModel:
        """Records an execution of an internal tool."""
        event = ToolEventModel(
            session_id=session_id,
            tool_name=tool_name,
            tool_args=tool_args,
            tool_result=tool_result,
        )
        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)
        return event

    def get_tool_events_for_session(self, session_id: str) -> List[ToolEventModel]:
        """Retrieves all tool events executed within a session."""
        stmt = (
            select(ToolEventModel)
            .where(ToolEventModel.session_id == session_id)
            .order_by(ToolEventModel.id.asc())
        )
        return list(self.db.scalars(stmt).all())
