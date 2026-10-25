"""Fake model client harness for testing runtime and error paths offline."""

from typing import Any, Callable


class FakeModelError(Exception):
    """Base error for simulated model failures."""


class FakeTimeoutError(FakeModelError):
    """Simulated model response timeout."""


class FakeRateLimitError(FakeModelError):
    """Simulated 429 rate limit exceeded."""


class FakeModelUnavailableError(FakeModelError):
    """Simulated 503 model overloaded / unavailable."""


class FakeModelResponse:
    def __init__(
        self,
        content: str = "",
        tool_calls: list[dict[str, Any]] | None = None,
        model_reported: str = "gpt-6.1-sol-2026-10",
        tokens_used: int = 150,
        response_id: str = "resp_fake_12345",
    ):
        self.content = content
        self.tool_calls = tool_calls or []
        self.model_reported = model_reported
        self.tokens_used = tokens_used
        self.response_id = response_id


class FakeModelClient:
    """Offline deterministic model client for unit tests."""

    def __init__(self, handler: Callable[..., FakeModelResponse] | None = None):
        self.handler = handler or (lambda *args, **kwargs: FakeModelResponse("Default fake response"))
        self.calls: list[dict[str, Any]] = []

    def generate(self, messages: list[dict[str, Any]], tools: list[Any] | None = None, **kwargs: Any) -> FakeModelResponse:
        self.calls.append({"messages": messages, "tools": tools, "kwargs": kwargs})
        return self.handler(messages=messages, tools=tools, **kwargs)
