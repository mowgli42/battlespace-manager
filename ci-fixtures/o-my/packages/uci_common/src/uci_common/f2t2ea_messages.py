from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from typing import Any

from uci_common._xml_util import NS_C2, NS_UCI, header, q, text, xml_doc


@dataclass
class F2t2eaHistoryEntry:
    phase: str
    note: str = ""


def history_entry(phase: str, note: str = "") -> F2t2eaHistoryEntry:
    return F2t2eaHistoryEntry(phase=phase, note=note)


@dataclass
class TargetGenerated:
    message_id: str
    target_id: str
    source_assessment_id: str = ""
    priority: int = 0
    latitude: float = 0.0
    longitude: float = 0.0
    weaponeering: str = ""
    collateral_estimate: str = ""


@dataclass
class TargetAllocated:
    message_id: str
    target_id: str
    platform_id: str = ""
    allocation_status: str = ""


@dataclass
class F2t2eaState:
    message_id: str
    target_id: str
    current_phase: str
    status: str = ""
    history: list[F2t2eaHistoryEntry] = field(default_factory=list)


def build_target_generated_xml(tgt: TargetGenerated) -> str:
    root = header("TargetGenerated", "f2t2ea-orchestrator", msg_id=tgt.message_id)
    body = ET.SubElement(root, f"{{{NS_C2}}}TargetGenerated")
    body.append(q("TargetID", NS_C2, tgt.target_id))
    if tgt.source_assessment_id:
        body.append(q("SourceAssessmentID", NS_C2, tgt.source_assessment_id))
    body.append(q("Priority", NS_C2, tgt.priority))
    pos = ET.SubElement(body, f"{{{NS_C2}}}Position")
    pos.append(q("Latitude", NS_C2, round(tgt.latitude, 4)))
    pos.append(q("Longitude", NS_C2, round(tgt.longitude, 4)))
    if tgt.weaponeering:
        body.append(q("Weaponeering", NS_C2, tgt.weaponeering))
    if tgt.collateral_estimate:
        body.append(q("CollateralEstimate", NS_C2, tgt.collateral_estimate))
    return xml_doc(root)


def parse_target_generated_xml(xml_body: str) -> TargetGenerated:
    root = ET.fromstring(xml_body)
    body = root.find(f".//{{{NS_C2}}}TargetGenerated")
    if body is None:
        body = root.find(f".//{{{NS_UCI}}}Body")
    pos = body.find(f".//{{{NS_C2}}}Position") if body is not None else None
    return TargetGenerated(
        message_id=text(root.find(f".//{{{NS_UCI}}}Header"), "MessageID", NS_UCI),
        target_id=text(body, "TargetID"),
        source_assessment_id=text(body, "SourceAssessmentID"),
        priority=int(float(text(body, "Priority") or 0)),
        latitude=float(text(pos, "Latitude") or 0),
        longitude=float(text(pos, "Longitude") or 0),
        weaponeering=text(body, "Weaponeering"),
        collateral_estimate=text(body, "CollateralEstimate"),
    )


def build_target_allocated_xml(alloc: TargetAllocated) -> str:
    root = header("TargetAllocated", "f2t2ea-orchestrator", msg_id=alloc.message_id)
    body = ET.SubElement(root, f"{{{NS_C2}}}TargetAllocated")
    body.append(q("TargetID", NS_C2, alloc.target_id))
    body.append(q("PlatformID", NS_C2, alloc.platform_id))
    if alloc.allocation_status:
        body.append(q("AllocationStatus", NS_C2, alloc.allocation_status))
    return xml_doc(root)


def parse_target_allocated_xml(xml_body: str) -> TargetAllocated:
    root = ET.fromstring(xml_body)
    body = root.find(f".//{{{NS_C2}}}TargetAllocated")
    return TargetAllocated(
        message_id=text(root.find(f".//{{{NS_UCI}}}Header"), "MessageID", NS_UCI),
        target_id=text(body, "TargetID"),
        platform_id=text(body, "PlatformID"),
        allocation_status=text(body, "AllocationStatus"),
    )


def build_f2t2ea_state_xml(state: F2t2eaState) -> str:
    root = header("F2t2eaState", "f2t2ea-orchestrator", msg_id=state.message_id)
    body = ET.SubElement(root, f"{{{NS_C2}}}F2t2eaState")
    body.append(q("TargetID", NS_C2, state.target_id))
    body.append(q("CurrentPhase", NS_C2, state.current_phase))
    if state.status:
        body.append(q("Status", NS_C2, state.status))
    if state.history:
        hist = ET.SubElement(body, f"{{{NS_C2}}}History")
        for entry in state.history:
            item = ET.SubElement(hist, f"{{{NS_C2}}}Entry")
            item.append(q("Phase", NS_C2, entry.phase))
            if entry.note:
                item.append(q("Note", NS_C2, entry.note))
    return xml_doc(root)


def parse_f2t2ea_state_xml(xml_body: str) -> F2t2eaState:
    root = ET.fromstring(xml_body)
    body = root.find(f".//{{{NS_C2}}}F2t2eaState")
    history: list[F2t2eaHistoryEntry] = []
    hist = body.find(f".//{{{NS_C2}}}History") if body is not None else None
    if hist is not None:
        for item in hist.findall(f"{{{NS_C2}}}Entry"):
            history.append(F2t2eaHistoryEntry(phase=text(item, "Phase"), note=text(item, "Note")))
    return F2t2eaState(
        message_id=text(root.find(f".//{{{NS_UCI}}}Header"), "MessageID", NS_UCI),
        target_id=text(body, "TargetID"),
        current_phase=text(body, "CurrentPhase"),
        status=text(body, "Status"),
        history=history,
    )