"""D1 to D3: size and line-length budgets for reference documents (docs/rules.md, "D1 to D3 reference docs").

Runs on the docs file family (`[discover] docs_globs`, empty by default so repositories opt in).
"""
from __future__ import annotations

from typing import Any

from ..errors import check_keys, expect_int, require_keys
from ..finding import Finding
from ._text import split_lines

FAMILY = "docs"

CHECKS = (
    ("D1", "doc-bytes", "bytes per reference doc file (max_bytes)"),
    ("D2", "doc-lines", "lines per reference doc file (max_lines)"),
    ("D3", "doc-line-chars", "characters per line in a reference doc file (max_chars)"),
)
WHOLE_FILE = ("D1", "D2")

_LIMIT_KEYS = (("D1", "max_bytes"), ("D2", "max_lines"), ("D3", "max_chars"))


def validate(shared: Any, tables: dict[str, dict[str, Any]]) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    params: dict[str, int] = {}
    effective: dict[str, dict[str, Any]] = {}
    for rule_id, key in _LIMIT_KEYS:
        where = f"rules.{rule_id}"
        table = tables[rule_id]
        check_keys(table, {"level", key}, where)
        require_keys(table, [key], where)
        limit = expect_int(table[key], f"{where}.{key}")
        params[key] = limit
        effective[rule_id] = {key: limit}
    return params, effective


def check(path: str, text: str, params: dict[str, Any], levels: dict[str, str]) -> list[Finding]:
    found: list[Finding] = []
    if levels["D1"] != "off":
        size = len(text.encode("utf-8"))
        if size > params["max_bytes"]:
            found.append(Finding(path, 0, "D1", f"file is {size} bytes, limit {params['max_bytes']}"))
    lines = split_lines(text)
    if levels["D2"] != "off" and len(lines) > params["max_lines"]:
        found.append(Finding(path, 0, "D2", f"file has {len(lines)} lines, limit {params['max_lines']}"))
    if levels["D3"] != "off":
        max_chars = params["max_chars"]
        for lineno, line in enumerate(lines, 1):
            if len(line) > max_chars:
                found.append(Finding(path, lineno, "D3", f"line is {len(line)} characters, limit {max_chars}"))
    return found
