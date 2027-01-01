"""EMSO conflict XML (CI fixture stub)."""

from __future__ import annotations

from dataclasses import dataclass

from uci_common._xml_util import NS_C2, NS_UCI, text

import xml.etree.ElementTree as ET


@dataclass
class EmsoConflict:
    conflict_id: str = ""


def parse_emso_conflict_xml(xml_body: str) -> EmsoConflict:
    root = ET.fromstring(xml_body)
    body = root.find(f".//{{{NS_C2}}}EmsoConflict")
    return EmsoConflict(conflict_id=text(body, "ConflictID"))