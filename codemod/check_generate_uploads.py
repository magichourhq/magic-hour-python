#!/usr/bin/env python3
"""
Check that generate() handles every file input that create() accepts.

generate() is written by hand and create() is generated, so a new file field can
reach create() without generate() uploading it. The local path then goes to the API.

This looks for each file field name in the body of generate(). It does not prove
that the field is uploaded.

USAGE:
    python codemod/check_generate_uploads.py
"""

import ast
import importlib
import inspect
import pathlib
import re
import sys
import textwrap
import typing

import typing_extensions

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

FILE_FIELD = re.compile(r"(_path|_paths|^new_face)$")


def file_fields(hint: typing.Any, prefix: str = "") -> typing.Set[str]:
    """Collect dotted paths of file fields, following unions, lists and TypedDicts."""
    if typing_extensions.is_typeddict(hint):
        fields: typing.Set[str] = set()
        for name, child in typing_extensions.get_type_hints(hint).items():
            if FILE_FIELD.search(name):
                fields.add(prefix + name)
            else:
                fields |= file_fields(child, f"{prefix}{name}.")
        return fields
    return {f for arg in typing.get_args(hint) for f in file_fields(arg, prefix)}


def names_used(method: typing.Callable) -> typing.Set[str]:
    """Collect the string literals in a method, such as "image_file_path"."""
    tree = ast.parse(textwrap.dedent(inspect.getsource(method)))
    return {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }


def main() -> int:
    checked = 0
    problems = []
    for path in sorted(ROOT.glob("magic_hour/resources/v1/*/client.py")):
        module_name = ".".join(path.relative_to(ROOT).with_suffix("").parts)
        module = importlib.import_module(module_name)
        for _, cls in inspect.getmembers(module, inspect.isclass):
            if cls.__module__ != module_name or not hasattr(cls, "generate"):
                continue
            checked += 1
            hints = typing_extensions.get_type_hints(cls.create)
            hints.pop("return", None)
            hints.pop("request_options", None)
            used = names_used(cls.generate)
            for name, hint in hints.items():
                for field in sorted(file_fields(hint, f"{name}.")):
                    if field.split(".")[-1] not in used:
                        problems.append(f"{cls.__name__}.generate(): {field}")

    if not checked:
        print("No generate() methods found")
        return 1
    if problems:
        print("generate() does not upload these file inputs:")
        print("\n".join(f"  - {problem}" for problem in problems))
        return 1
    print(f"All file inputs are handled in {checked} generate() methods")
    return 0


if __name__ == "__main__":
    sys.exit(main())
