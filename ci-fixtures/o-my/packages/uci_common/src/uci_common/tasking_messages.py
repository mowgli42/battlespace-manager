"""Task allocation messages (C2 tasking; extended beyond Gulf War gw_messages)."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

from uci_common._xml_util import NS_C2, NS_UCI, header, q, text, xml_doc


@dataclass
class TaskAllocation:
    task_id: str
    target_entity_id: str
    assigned_platform_id: str
    role: str
    priority: int
    route_name: str = ""
    time_sensitive: bool = False
    tst_window_minutes: float = 0.0
    cost_nm: float = 0.0
    target_name: str = ""
    target_type: str = ""
    required_weapon: str = ""
    latitude: float = 0.0
    longitude: float = 0.0


@dataclass
class TaskStatusMsg:
    task_id: str
    status: str
    reason: str = ""
    platform_id: str = ""
    mission_plan_id: str = ""
    blocking_reasons: list[str] = field(default_factory=list)


def build_task_xml(t: TaskAllocation) -> str:
    root = header("TaskAllocation", "task-allocator", msg_id=t.task_id)
    body = ET.SubElement(root, f"{{{NS_C2}}}TaskAllocation")
    body.append(q("TaskID", NS_C2, t.task_id))
    body.append(q("TargetEntityID", NS_C2, t.target_entity_id))
    body.append(q("AssignedPlatformID", NS_C2, t.assigned_platform_id))
    body.append(q("Role", NS_C2, t.role))
    body.append(q("Priority", NS_C2, t.priority))
    if t.route_name:
        body.append(q("RouteName", NS_C2, t.route_name))
    if t.time_sensitive:
        body.append(q("TimeSensitive", NS_C2, "true"))
    if t.tst_window_minutes:
        body.append(q("TstWindowMinutes", NS_C2, t.tst_window_minutes))
    if t.cost_nm:
        body.append(q("CostNm", NS_C2, round(t.cost_nm, 2)))
    if t.target_name:
        body.append(q("TargetName", NS_C2, t.target_name))
    if t.target_type:
        body.append(q("TargetType", NS_C2, t.target_type))
    if t.required_weapon:
        body.append(q("RequiredWeapon", NS_C2, t.required_weapon))
    return xml_doc(root)


def parse_task_xml(xml_body: str) -> TaskAllocation:
    root = ET.fromstring(xml_body)
    body = root.find(f".//{{{NS_C2}}}TaskAllocation") or root.find(f".//{{{NS_C2}}}Task")
    ts = text(body, "TimeSensitive").lower()
    return TaskAllocation(
        task_id=text(body, "TaskID"),
        target_entity_id=text(body, "TargetEntityID"),
        assigned_platform_id=text(body, "AssignedPlatformID"),
        role=text(body, "Role"),
        priority=int(float(text(body, "Priority") or 0)),
        route_name=text(body, "RouteName"),
        time_sensitive=ts in {"1", "true", "yes"},
        tst_window_minutes=float(text(body, "TstWindowMinutes") or 0),
        cost_nm=float(text(body, "CostNm") or 0),
        target_name=text(body, "TargetName"),
        target_type=text(body, "TargetType"),
        required_weapon=text(body, "RequiredWeapon"),
        latitude=float(text(body, "Latitude") or 0),
        longitude=float(text(body, "Longitude") or 0),
    )


def build_task_status_xml(ts: TaskStatusMsg) -> str:
    root = header("TaskStatus", "task-allocator", msg_id=ts.task_id)
    body = ET.SubElement(root, f"{{{NS_C2}}}TaskStatus")
    body.append(q("TaskID", NS_C2, ts.task_id))
    body.append(q("Status", NS_C2, ts.status))
    if ts.reason:
        body.append(q("Reason", NS_C2, ts.reason))
    if ts.platform_id:
        body.append(q("PlatformID", NS_C2, ts.platform_id))
    return xml_doc(root)


def parse_task_status_xml(xml_body: str) -> TaskStatusMsg:
    root = ET.fromstring(xml_body)
    body = root.find(f".//{{{NS_C2}}}TaskStatus")
    blocking = [(el.text or "").strip() for el in (body.findall(f"{{{NS_C2}}}BlockingReason") if body else [])]
    return TaskStatusMsg(
        task_id=text(body, "TaskID"),
        status=text(body, "Status"),
        reason=text(body, "Reason"),
        platform_id=text(body, "PlatformID"),
        mission_plan_id=text(body, "MissionPlanID"),
        blocking_reasons=blocking,
    )