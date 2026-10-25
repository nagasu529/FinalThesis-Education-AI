"""Configuration and versioned prompt loader with cryptographic fingerprinting."""

import hashlib
from pathlib import Path

from app.domain import PersonaId, PromptBundle


class ConfigurationError(Exception):
    """Raised when configuration, versioned prompt, or contract loading fails."""


def normalize_text_for_hashing(text: str) -> str:
    """Normalize line endings and line whitespace to ensure stable cross-platform hashes."""
    # Convert CRLF to LF
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    # Strip trailing whitespace on each line
    stripped_lines = [line.rstrip() for line in lines]
    normalized = "\n".join(stripped_lines).strip()
    return normalized + "\n" if normalized else ""


def sha256_text(text: str) -> str:
    """Return 64-character SHA-256 hexadecimal hash of normalized text."""
    normalized = normalize_text_for_hashing(text)
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def get_default_prompts_dir() -> Path:
    """Return default prompts directory path."""
    return Path(__file__).resolve().parent.parent / "prompts"


def load_prompt_bundle(
    persona_id: PersonaId,
    version: str = "v1.0",
    prompts_dir: Path | None = None,
) -> PromptBundle:
    """Load, validate, and cryptographically fingerprint shared and persona-specific prompts.

    Args:
        persona_id: Target pedagogical persona
        version: Target prompt version (e.g., 'v1.0')
        prompts_dir: Optional custom prompts directory (defaults to package prompts/)

    Returns:
        PromptBundle with validated texts and SHA-256 hashes

    Raises:
        ConfigurationError: If prompt files are missing, empty, or invalid
    """
    directory = prompts_dir or get_default_prompts_dir()
    if not directory.is_dir():
        raise ConfigurationError(f"Prompts directory does not exist: {directory}")

    shared_file = directory / f"shared_policy_{version}.md"
    persona_file = directory / f"{persona_id.value}_{version}.md"

    if not shared_file.is_file():
        raise ConfigurationError(
            f"Shared policy prompt not found for version '{version}' at: {shared_file}"
        )
    if not persona_file.is_file():
        raise ConfigurationError(
            f"Persona prompt not found for '{persona_id.value}' version '{version}' at: {persona_file}"
        )

    try:
        shared_text = shared_file.read_text(encoding="utf-8").strip()
        persona_text = persona_file.read_text(encoding="utf-8").strip()
    except Exception as exc:
        raise ConfigurationError(f"Failed to read prompt files: {exc}") from exc

    if not shared_text:
        raise ConfigurationError(f"Shared policy file is empty: {shared_file}")
    if not persona_text:
        raise ConfigurationError(f"Persona policy file is empty: {persona_file}")

    combined_text = f"{shared_text}\n\n---\n\n{persona_text}"

    shared_hash = sha256_text(shared_text)
    persona_hash = sha256_text(persona_text)
    bundle_hash = sha256_text(combined_text)

    return PromptBundle(
        persona_id=persona_id,
        prompt_version=version,
        shared_policy=shared_text,
        persona_policy=persona_text,
        combined_prompt=combined_text,
        shared_policy_hash=shared_hash,
        persona_policy_hash=persona_hash,
        bundle_hash=bundle_hash,
    )
