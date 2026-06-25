from __future__ import annotations

import re
from json import JSONDecodeError, loads
from pathlib import Path

_PLACEHOLDER_RE = re.compile(r"\$(?P<name>[A-Za-z_][A-Za-z0-9_]*|\d+)\$")


def _read_json(path: Path):
    try:
        with path.open("r", encoding="utf-8") as handle:
            return loads(handle.read())
    except (FileNotFoundError, OSError, JSONDecodeError, TypeError, ValueError):
        return None


def _extract_placeholder_names(message: str) -> set[str]:
    return {match.group("name") for match in _PLACEHOLDER_RE.finditer(message)}


def _entry_message(entry) -> str | None:
    if isinstance(entry, dict):
        message = entry.get("message")
        if isinstance(message, str):
            return message
    return None


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    locales_dir = root / "_locales"
    english_path = locales_dir / "en" / "messages.json"
    english = _read_json(english_path)

    if not isinstance(english, dict):
        print(f"ERROR {english_path}: invalid or missing JSON")
        return 1

    english_keys = {
        key for key, entry in english.items() if _entry_message(entry) is not None
    }
    issues = 0

    locale_paths = sorted(locales_dir.glob("*/messages.json"))
    for path in locale_paths:
        data = _read_json(path)
        if not isinstance(data, dict):
            print(f"ERROR {path}: invalid or missing JSON")
            issues += 1
            continue

        locale_keys = {
            key for key, entry in data.items() if _entry_message(entry) is not None
        }
        missing = sorted(english_keys - locale_keys)
        extra = sorted(locale_keys - english_keys)

        if missing:
            print(f"MISSING {path.parent.name}: {', '.join(missing)}")
            issues += 1
        if extra:
            print(f"EXTRA {path.parent.name}: {', '.join(extra)}")
            issues += 1

        for key, entry in data.items():
            message = _entry_message(entry)
            if message is None:
                print(f"ERROR {path.parent.name}:{key}: message must be a string")
                issues += 1
                continue

            placeholder_names = _extract_placeholder_names(message)
            placeholders = (
                entry.get("placeholders") if isinstance(entry, dict) else None
            )
            if placeholder_names:
                if not isinstance(placeholders, dict):
                    print(
                        f"ERROR {path.parent.name}:{key}: placeholders missing for {sorted(placeholder_names)}"
                    )
                    issues += 1
                    continue
                declared = {name for name in placeholders if isinstance(name, str)}
                undeclared = sorted(placeholder_names - declared)
                if undeclared:
                    print(
                        f"ERROR {path.parent.name}:{key}: undeclared placeholders {', '.join(undeclared)}"
                    )
                    issues += 1

    if issues == 0:
        print("OK: localization files are consistent")
    return 0 if issues == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
