#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Validate a JSON instance against a JSON Schema (Draft 2020-12).
Usage:
  python tools/validate_json.py [JSON_PATH] [SCHEMA_PATH]
Defaults:
  JSON_PATH = ./json/sample_vinoteca.json
  SCHEMA_PATH = ./json/vinotecaWeb.schema.json
"""
import sys, json
from pathlib import Path
from jsonschema import Draft202012Validator, RefResolver, exceptions

def main(json_path: str = "./json/sample_vinoteca.json", schema_path: str = "./json/vinotecaWeb.schema.json") -> int:
    jp = Path(json_path)
    sp = Path(schema_path)
    if not jp.exists():
        print(f"[ERROR] JSON not found: {jp}")
        return 2
    if not sp.exists():
        print(f"[ERROR] Schema not found: {sp}")
        return 2
    try:
        schema = json.loads(sp.read_text(encoding="utf-8"))
        instance = json.loads(jp.read_text(encoding="utf-8"))
        Draft202012Validator(schema).validate(instance)
        print("JSON válido ✓")
        return 0
    except exceptions.ValidationError as e:
        print("JSON inválido ✗")
        print(f"  - {e.message}")
        # show breadcrumb path
        if e.path:
            print(f"  at: {'/'.join(map(str, e.path))}")
        return 1
    except Exception as e:
        print(f"[ERROR] {e}")
        return 3

if __name__ == "__main__":
    args = sys.argv[1:]
    exit(main(*args))
