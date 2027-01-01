from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

from uci_common._xml_util import NS_C2, NS_UCI, header, q, text, xml_doc


def _child_texts(body: ET.Element | None, tag: str) -> list[str]:
    if body is None:
        return []
    return [(el.text or "").strip() for el in body.findall(f"{{{NS_C2}}}{tag}") if (el.text or "").strip()]


@dataclass
class RouteThreatAssessment:
    assessment_id: str
    route_name: str
    threat_entity_id: str
    closest_approach_nm: float
    severity: str
    classification: str = ""
    threat_score: float = 0.0
    platform_ids: list[str] = field(default_factory=list)
    task_ids: list[str] = field(default_factory=list)
    recommended_action: str = ""
    latitude: float = 0.0
    longitude: float = 0.0
    time_to_closest_sec: float = 0.0


def build_route_threat_xml(threat: RouteThreatAssessment) -> str:
    root = header("RouteThreatAssessment", "route-threat", msg_id=threat.assessment_id)
    body = ET.SubElement(root, f"{{{NS_C2}}}RouteThreatAssessment")
    body.append(q("AssessmentID", NS_C2, threat.assessment_id))
    body.append(q("RouteName", NS_C2, threat.route_name))
    body.append(q("ThreatEntityID", NS_C2, threat.threat_entity_id))
    body.append(q("ClosestApproachNm", NS_C2, round(threat.closest_approach_nm, 2)))
    body.append(q("Severity", NS_C2, threat.severity))
    pos = ET.SubElement(body, f"{{{NS_C2}}}Position")
    pos.append(q("Latitude", NS_C2, round(threat.latitude, 4)))
    pos.append(q("Longitude", NS_C2, round(threat.longitude, 4)))
    if threat.recommended_action:
        body.append(q("RecommendedAction", NS_C2, threat.recommended_action))
    for pid in threat.platform_ids:
        body.append(q("PlatformID", NS_C2, pid))
    for tid in threat.task_ids:
        body.append(q("TaskID", NS_C2, tid))
    return xml_doc(root)


def parse_route_threat_xml(xml_body: str) -> RouteThreatAssessment:
    root = ET.fromstring(xml_body)
    body = root.find(f".//{{{NS_C2}}}RouteThreatAssessment")
    pos = body.find(f".//{{{NS_C2}}}Position") if body is not None else None
    return RouteThreatAssessment(
        assessment_id=text(body, "AssessmentID"),
        route_name=text(body, "RouteName"),
        threat_entity_id=text(body, "ThreatEntityID"),
        closest_approach_nm=float(text(body, "ClosestApproachNm") or 0),
        severity=text(body, "Severity"),
        classification=text(body, "Classification"),
        threat_score=float(text(body, "ThreatScore") or 0),
        platform_ids=_child_texts(body, "PlatformID"),
        task_ids=_child_texts(body, "TaskID"),
        recommended_action=text(body, "RecommendedAction"),
        latitude=float(text(pos, "Latitude") or 0),
        longitude=float(text(pos, "Longitude") or 0),
        time_to_closest_sec=float(text(body, "TimeToClosestSec") or 0),
    )