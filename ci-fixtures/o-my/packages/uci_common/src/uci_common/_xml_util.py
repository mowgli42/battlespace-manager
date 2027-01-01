from __future__ import annotations

import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from uuid import uuid4

NS_UCI = "urn:uci:standard:1.0"
NS_C2 = "urn:uci:c2:1.0"

ET.register_namespace("uci", NS_UCI)
ET.register_namespace("c2", NS_C2)


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def q(tag: str, ns: str, text: str | float | int) -> ET.Element:
    el = ET.Element(f"{{{ns}}}{tag}")
    el.text = str(text)
    return el


def xml_doc(root: ET.Element) -> str:
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root, encoding="unicode")


def header(msg_type: str, sender: str, msg_id: str = "", correlation_id: str = "") -> ET.Element:
    root = ET.Element(f"{{{NS_UCI}}}Message")
    hdr = ET.SubElement(root, f"{{{NS_UCI}}}Header")
    hdr.append(q("MessageID", NS_UCI, msg_id or f"C2-{uuid4().hex[:12].upper()}"))
    hdr.append(q("Timestamp", NS_UCI, utc_now()))
    hdr.append(q("Sender", NS_UCI, sender))
    hdr.append(q("MessageType", NS_UCI, msg_type))
    if correlation_id:
        hdr.append(q("CorrelationID", NS_UCI, correlation_id))
    return root


def text(el: ET.Element | None, local: str, ns: str = NS_C2) -> str:
    if el is None:
        return ""
    child = el.find(f"{{{ns}}}{local}")
    return (child.text or "").strip() if child is not None else ""