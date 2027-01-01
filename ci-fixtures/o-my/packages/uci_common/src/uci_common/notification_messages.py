from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass

from uci_common._xml_util import NS_C2, NS_UCI, header, q, text, xml_doc


@dataclass
class ThreatNotification:
    notification_id: str
    kind: str
    title: str
    detail: str
    entity_id: str = ""
    route_name: str = ""
    priority: int = 0
    urgency: str = "routine"
    minutes_remaining: float = -1.0
    sim_minutes: float = -1.0


def to_attention_kind(kind: str) -> str:
    k = (kind or "").upper()
    if k in {"TST", "TIME_SENSITIVE"}:
        return "TST"
    if k in {"ROUTE_THREAT", "POPUP", "THREAT"}:
        return "POPUP"
    if k in {"BDA_REQUIRED", "TARGET"}:
        return "TARGET"
    return "POPUP"


def build_threat_notification_xml(note: ThreatNotification) -> str:
    root = header("ThreatNotification", "threat-notifier", msg_id=note.notification_id)
    body = ET.SubElement(root, f"{{{NS_C2}}}ThreatNotification")
    body.append(q("NotificationID", NS_C2, note.notification_id))
    body.append(q("Kind", NS_C2, note.kind))
    body.append(q("Title", NS_C2, note.title))
    body.append(q("Detail", NS_C2, note.detail))
    if note.entity_id:
        body.append(q("EntityID", NS_C2, note.entity_id))
    if note.route_name:
        body.append(q("RouteName", NS_C2, note.route_name))
    body.append(q("Priority", NS_C2, note.priority))
    body.append(q("Urgency", NS_C2, note.urgency))
    return xml_doc(root)


def parse_threat_notification_xml(xml_body: str) -> ThreatNotification:
    root = ET.fromstring(xml_body)
    body = root.find(f".//{{{NS_C2}}}ThreatNotification")
    return ThreatNotification(
        notification_id=text(body, "NotificationID") or text(body, "NotificationId"),
        kind=text(body, "Kind"),
        title=text(body, "Title"),
        detail=text(body, "Detail"),
        entity_id=text(body, "EntityID"),
        route_name=text(body, "RouteName"),
        priority=int(float(text(body, "Priority") or 0)),
        urgency=text(body, "Urgency") or "routine",
    )