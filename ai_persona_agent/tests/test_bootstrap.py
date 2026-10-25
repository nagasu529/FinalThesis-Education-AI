import sys
from pathlib import Path


def test_python_version_is_supported():
    """Python version must be >= 3.12 and < 3.14 per plan specification."""
    current = sys.version_info
    assert current >= (3, 12), f"Python version {sys.version} is older than 3.12"
    assert current < (3, 14), f"Python version {sys.version} is 3.14 or newer"


def test_required_directories_exist():
    """Required minimum directory structure must exist under ai_persona_agent."""
    package_dir = Path(__file__).resolve().parent.parent
    required_dirs = ["prompts", "cases", "evals", "data"]
    for dir_name in required_dirs:
        target = package_dir / dir_name
        assert target.exists(), f"Required directory '{dir_name}' does not exist at {target}"
        assert target.is_dir(), f"'{dir_name}' exists but is not a directory at {target}"


def test_app_package_initialized():
    """The app package directory and __init__.py must exist."""
    package_dir = Path(__file__).resolve().parent.parent
    app_dir = package_dir / "app"
    init_file = app_dir / "__init__.py"
    assert app_dir.is_dir(), f"app directory does not exist at {app_dir}"
    assert init_file.is_file(), f"app/__init__.py does not exist at {init_file}"


def test_env_example_exists_and_safe():
    """.env.example must exist and contain no actual secret values."""
    package_dir = Path(__file__).resolve().parent.parent
    env_example = package_dir / ".env.example"
    assert env_example.is_file(), f".env.example does not exist at {env_example}"
    content = env_example.read_text(encoding="utf-8")
    assert "OPENAI_API_KEY=" in content, ".env.example missing OPENAI_API_KEY placeholder"
    assert "sk-" not in content, ".env.example contains a real API key pattern"


def test_root_gitignore_covers_confidential_and_runtime_artifacts():
    """Root .gitignore must protect secret, runtime, database, log, and confidential documents."""
    workspace_root = Path(__file__).resolve().parent.parent.parent
    gitignore_file = workspace_root / ".gitignore"
    assert gitignore_file.is_file(), f"Root .gitignore does not exist at {gitignore_file}"
    content = gitignore_file.read_text(encoding="utf-8")
    required_patterns = [
        ".env",
        "!.env.example",
        ".venv",
        "data",
        "*.db",
        "*.log",
        ".DS_Store",
        "doc/**/*.pdf",
        "doc/**/*.docx",
    ]
    for pattern in required_patterns:
        assert pattern in content, f"Root .gitignore is missing critical safety pattern: '{pattern}'"
