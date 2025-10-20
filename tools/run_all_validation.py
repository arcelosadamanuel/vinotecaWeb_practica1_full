#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Run both XML and JSON validations with defaults.
"""
import subprocess, sys

def run(cmd):
    print(f"\n$ {' '.join(cmd)}")
    return subprocess.call(cmd)

exit_code = 0
exit_code |= run([sys.executable, "tools/validate_xml.py"])
exit_code |= run([sys.executable, "tools/validate_json.py"])
print("\nFinished with exit code", exit_code)
sys.exit(exit_code)
