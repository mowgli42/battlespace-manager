from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

from uci_common._xml_util import NS_C2, NS_UCI, header, q, text, xml_doc


@dataclass
class OmsRouteState:
    route_name: str
    source: str = ""
    platform_ids: list[str] = field(default_factory=list)
    waypoints: list[tuple[float, float]] = field(default_factory=list)


@dataclass
class OmsPlatformState:
    platform_id: str
    callsign: str = ""
    latitude: float = 0.0
    longitude: float = 0.0
    route_name: str = ""
    active_task_count: int = 0
    active_task_id: str = ""
    weapons_remaining: int = 0
    fuel_percent: float = 0.0
    readiness: str = ""
    operational_role: str = ""


@dataclass
class OmsStateSnapshot:
    routes: list[OmsRouteState] = field(default_factory=list)
    platforms: list[OmsPlatformState] = field(default_factory=list)


def build_oms_state_xml(snap: OmsStateSnapshot) -> str:
    root = header("OmsStateSnapshot", "oms-state", msg_id="OMS-SNAPSHOT")
    body = ET.SubElement(root, f"{{{NS_C2}}}OmsStateSnapshot")
    if snap.routes:
        routes_el = ET.SubElement(body, f"{{{NS_C2}}}Routes")
        for route in snap.routes:
            rel = ET.SubElement(routes_el, f"{{{NS_C2}}}Route")
            rel.append(q("RouteName", NS_C2, route.route_name))
            if route.source:
                rel.append(q("Source", NS_C2, route.source))
            for pid in route.platform_ids:
                rel.append(q("PlatformID", NS_C2, pid))
            if route.waypoints:
                wps = ET.SubElement(rel, f"{{{NS_C2}}}Waypoints")
                for lat, lon in route.waypoints:
                    wp = ET.SubElement(wps, f"{{{NS_C2}}}Waypoint")
                    wp.append(q("Latitude", NS_C2, round(lat, 4)))
                    wp.append(q("Longitude", NS_C2, round(lon, 4)))
    return xml_doc(root)


def parse_oms_state_xml(xml_body: str) -> OmsStateSnapshot:
    root = ET.fromstring(xml_body)
    body = root.find(f".//{{{NS_C2}}}OmsStateSnapshot")
    routes: list[OmsRouteState] = []
    if body is not None:
        for rel in body.findall(f".//{{{NS_C2}}}Route"):
            wps: list[tuple[float, float]] = []
            for wp in rel.findall(f".//{{{NS_C2}}}Waypoint"):
                wps.append(
                    (
                        float(text(wp, "Latitude") or 0),
                        float(text(wp, "Longitude") or 0),
                    )
                )
            pids = [(el.text or "").strip() for el in rel.findall(f"{{{NS_C2}}}PlatformID") if (el.text or "").strip()]
            if not pids:
                pid = text(rel, "PlatformID")
                if pid:
                    pids = [pid]
            routes.append(
                OmsRouteState(
                    route_name=text(rel, "RouteName"),
                    source=text(rel, "Source"),
                    platform_ids=pids,
                    waypoints=wps,
                )
            )
    return OmsStateSnapshot(routes=routes, platforms=[])