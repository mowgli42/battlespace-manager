"""Spectrum analytics XML (CI fixture stub)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from uci_common._xml_util import NS_C2, text

import xml.etree.ElementTree as ET


@dataclass
class SpectrumAnalytics:
    columns: list[dict[str, Any]] = field(default_factory=list)


def parse_spectrum_analytics_xml(xml_body: str) -> SpectrumAnalytics:
    root = ET.fromstring(xml_body)
    body = root.find(f".//{{{NS_C2}}}SpectrumAnalytics")
    return SpectrumAnalytics(columns=[])