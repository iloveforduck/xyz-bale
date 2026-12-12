"""Generate the MkDocs RPC reference from bundled protobuf descriptors."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any

from google.protobuf.descriptor import FieldDescriptor

from xyz_bale_core.methods import METHODS
from xyz_bale_core.recovered_methods import RECOVERED_METHODS

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_FA = ROOT / "docs" / "rpc-reference.md"
OUTPUT_EN = ROOT / "docs" / "rpc-reference.en.md"

_SCALARS = {
    FieldDescriptor.TYPE_DOUBLE: "double",
    FieldDescriptor.TYPE_FLOAT: "float",
    FieldDescriptor.TYPE_INT64: "int64",
    FieldDescriptor.TYPE_UINT64: "uint64",
    FieldDescriptor.TYPE_INT32: "int32",
    FieldDescriptor.TYPE_FIXED64: "fixed64",
    FieldDescriptor.TYPE_FIXED32: "fixed32",
    FieldDescriptor.TYPE_BOOL: "bool",
    FieldDescriptor.TYPE_STRING: "string",
    FieldDescriptor.TYPE_BYTES: "bytes",
    FieldDescriptor.TYPE_UINT32: "uint32",
    FieldDescriptor.TYPE_ENUM: "enum",
    FieldDescriptor.TYPE_SFIXED32: "sfixed32",
    FieldDescriptor.TYPE_SFIXED64: "sfixed64",
    FieldDescriptor.TYPE_SINT32: "sint32",
    FieldDescriptor.TYPE_SINT64: "sint64",
}


def _fields(message: Any) -> str:
    values = []
    for field in message.DESCRIPTOR.fields:
        suffix = "[]" if field.is_repeated else ""
        kind = field.message_type.name if field.message_type else _SCALARS[field.type]
        values.append(f"`{field.name}: {kind}{suffix}`")
    return "، ".join(values) if values else "—"


_STRINGS = {
    "fa": {
        "title": "# مرجع کامل RPCها",
        "summary": "این مرجع شامل {total} ورودی registry است: {bundled} متد قبلی و {recovered} متد تازه.",
        "note": "هفت متد قدیمی برای سازگاری نگه داشته شده‌اند؛ بنابراین تعداد registry از ۶۸۳ descriptor فعال build رسمی بیشتر است.",
        "cols": "| متد | ورودی | خروجی | منبع |",
    },
    "en": {
        "title": "# Full RPC Reference",
        "summary": "This reference lists {total} registry entries: {bundled} legacy methods and {recovered} newly recovered methods.",
        "note": "Seven legacy methods are kept for compatibility, so the registry count exceeds the 683 descriptors active in the official build.",
        "cols": "| Method | Input | Output | Source |",
    },
}
_SOURCE_LABEL = {"fa": {"bundled": "bundled", "web 5.5.1": "web 5.5.1"}, "en": {"bundled": "bundled", "web 5.5.1": "web 5.5.1"}}


def _render(lang: str, grouped: dict[str, list[tuple[str, Any, Any, str]]]) -> str:
    s = _STRINGS[lang]
    lines = [
        s["title"],
        "",
        s["summary"].format(
            total=sum(map(len, grouped.values())),
            bundled=len(METHODS),
            recovered=len(RECOVERED_METHODS),
        ),
        "",
        s["note"],
        "",
    ]
    for service in sorted(grouped):
        lines.extend([f"## `{service}`", "", s["cols"], "|---|---|---|---|"])
        for method, request, response, source in sorted(grouped[service]):
            lines.append(
                f"| `{method}` | {_fields(request)} | {_fields(response)} | {source} |"
            )
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    grouped: dict[str, list[tuple[str, Any, Any, str]]] = defaultdict(list)
    for (service, method), (request, response) in METHODS.items():
        grouped[service].append((method, request, response, "bundled"))
    for (service, method), (request, response) in RECOVERED_METHODS.items():
        grouped[service].append((method, request, response, "web 5.5.1"))

    OUTPUT_FA.write_text(_render("fa", grouped), encoding="utf-8")
    OUTPUT_EN.write_text(_render("en", grouped), encoding="utf-8")


if __name__ == "__main__":
    main()
