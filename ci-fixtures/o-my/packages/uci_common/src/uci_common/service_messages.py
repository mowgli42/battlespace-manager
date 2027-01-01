from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

from uci_common._xml_util import NS_C2, NS_UCI, header, q, text, xml_doc


@dataclass
class ServiceStatusMsg:
    name: str
    enabled: bool
    health: str
    detail: str = ""
    maturity_level: str = ""
    version: str = ""
    topics: list[str] = field(default_factory=list)


def build_service_status_xml(msg: ServiceStatusMsg) -> str:
    root = header("ServiceStatus", msg.name, msg_id=f"svc-{msg.name}")
    body = ET.SubElement(root, f"{{{NS_C2}}}ServiceStatus")
    body.append(q("Name", NS_C2, msg.name))
    body.append(q("Enabled", NS_C2, "true" if msg.enabled else "false"))
    body.append(q("Health", NS_C2, msg.health))
    if msg.detail:
        body.append(q("Detail", NS_C2, msg.detail))
    if msg.maturity_level:
        body.append(q("MaturityLevel", NS_C2, msg.maturity_level))
    if msg.version:
        body.append(q("Version", NS_C2, msg.version))
    return xml_doc(root)


def parse_service_status_xml(xml_body: str) -> ServiceStatusMsg:
    root = ET.fromstring(xml_body)
    body = root.find(f".//{{{NS_C2}}}ServiceStatus")
    enabled_raw = text(body, "Enabled").lower()
    return ServiceStatusMsg(
        name=text(body, "Name"),
        enabled=enabled_raw in {"1", "true", "yes"},
        health=text(body, "Health"),
        detail=text(body, "Detail"),
        maturity_level=text(body, "MaturityLevel"),
        version=text(body, "Version"),
        topics=[],
    )