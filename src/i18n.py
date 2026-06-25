from __future__ import annotations

import re
from json import JSONDecodeError, loads
from pathlib import Path
from typing import cast, final

_PLACEHOLDER_RE = re.compile(r"\$(?P<name>[A-Za-z_][A-Za-z0-9_]*|\d+)\$")


class _SafeFormatDict(dict[str, object]):
    def __missing__(self, key: str) -> str:
        return "{" + key + "}"


@final
class I18N:
    __slots__ = (
        "_base_path",
        "_english",
        "_english_compiled",
        "_active",
        "_active_compiled",
        "_locale",
    )

    def __init__(self, base_path: str | Path | None = None):
        self._base_path = (
            Path(base_path)
            if base_path is not None
            else Path(__file__).resolve().parent.parent / "_locales"
        )
        self._english: dict[str, str] = {}
        self._english_compiled: dict[str, str] = {}
        self._active: dict[str, str] = {}
        self._active_compiled: dict[str, str] = {}
        self._locale = "en"
        self._load_english()

    @property
    def locale(self) -> str:
        return self._locale

    def load(self, locale: str) -> None:
        safe_locale = self._normalize_locale(locale)
        if safe_locale == "en":
            self._locale = "en"
            self._active = self._english
            self._active_compiled = self._english_compiled
            self._clear_text_cache()
            return

        self._active = {}
        self._active_compiled = {}
        self._locale = safe_locale
        self._active = self._load_messages(safe_locale)
        self._active_compiled = self._compile_messages(self._active)
        self._clear_text_cache()

    def has(self, key: str) -> bool:
        return key in self._active or key in self._english

    def t(self, key: str, **kwargs: object) -> str:
        template = self._active_compiled.get(key)
        if template is None:
            template = self._english_compiled.get(key)
            if template is None:
                return key

        if not kwargs:
            return template

        try:
            return template.format_map(_SafeFormatDict(kwargs))
        except (IndexError, KeyError, ValueError):
            return template

    def _load_english(self) -> None:
        self._english = self._load_messages("en")
        self._english_compiled = self._compile_messages(self._english)
        self._active = self._english
        self._active_compiled = self._english_compiled

    def _load_messages(self, locale: str) -> dict[str, str]:
        message_path = self._base_path / locale / "messages.json"
        try:
            with message_path.open("r", encoding="utf-8") as handle:
                payload = cast(object, loads(handle.read()))
        except (FileNotFoundError, OSError, JSONDecodeError, TypeError, ValueError):
            return {}

        if not isinstance(payload, dict):
            return {}

        messages: dict[str, str] = {}
        payload_dict = cast(dict[object, object], payload)
        for key, entry in payload_dict.items():
            if not isinstance(key, str) or not isinstance(entry, dict):
                continue
            message = entry.get("message")
            if isinstance(message, str):
                messages[key] = message
        return messages

    def _compile_messages(self, messages: dict[str, str]) -> dict[str, str]:
        compiled: dict[str, str] = {}
        for key, message in messages.items():
            compiled[key] = self._compile_template(message)
        return compiled

    def _compile_template(self, message: str) -> str:
        return _PLACEHOLDER_RE.sub(
            lambda match: "{" + match.group("name") + "}", message
        )

    def _normalize_locale(self, locale: str) -> str:
        value = (locale or "en").strip()
        if not value:
            return "en"
        return value.replace("\\", "").replace("/", "")

    def _clear_text_cache(self) -> None:
        try:
            from text_cache import TEXT_CACHE
        except ImportError:
            return
        TEXT_CACHE.clear()


I18N_INSTANCE = I18N()
