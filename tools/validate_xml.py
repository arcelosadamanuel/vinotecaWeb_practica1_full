#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Validate an XML file against an XSD.
Usage:
  python tools/validate_xml.py [XML_PATH] [XSD_PATH]
Defaults:
  XML_PATH = ./xml/sample_vinoteca.xml
  XSD_PATH = ./xml/vinotecaWeb.xsd
"""
import sys
from lxml import etree
from pathlib import Path

def main(xml_path: str = "./xml/sample_vinoteca.xml", xsd_path: str = "./xml/vinotecaWeb.xsd") -> int:
    xml_p = Path(xml_path)
    xsd_p = Path(xsd_path)
    if not xml_p.exists():
        print(f"[ERROR] XML not found: {xml_p}")
        return 2
    if not xsd_p.exists():
        print(f"[ERROR] XSD not found: {xsd_p}")
        return 2
    try:
        xml_doc = etree.parse(str(xml_p))
        xsd_doc = etree.parse(str(xsd_p))
        schema = etree.XMLSchema(xsd_doc)
        schema.assertValid(xml_doc)
        print("XML válido ✓")
        return 0
    except etree.DocumentInvalid as e:
        print("XML inválido ✗")
        for error in schema.error_log:
            print(f"  - {error}")
        return 1
    except Exception as e:
        print(f"[ERROR] {e}")
        return 3

if __name__ == "__main__":
    args = sys.argv[1:]
    exit(main(*args))
