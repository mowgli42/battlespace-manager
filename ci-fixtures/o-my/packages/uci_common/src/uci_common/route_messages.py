from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

from uci_common._xml_util import NS_C2, NS_UCI, header, q, text, xml_doc


@dataclass
class RouteDefinition:
    route_name: str
    platform_id: str = ""
    waypoints: list[tuple[float, float]] = field(default_factory=list)
    description: str = ""


def build_route_definition_xml(route: RouteDefinition) -> str:
    root = header("RouteDefinition", "platform-routes", msg_id=f"ROUTE-{route.route_name}")
    body = ET.SubElement(root, f"{{{NS_C2}}}RouteDefinition")
    body.append(q("RouteName", NS_C2, route.route_name))
    if route.platform_id:
        body.append(q("PlatformID", NS_C2, route.platform_id))
    if route.waypoints:
        wps = ET.SubElement(body, f"{{{NS_C2}}}Waypoints")
        for lat, lon in route.waypoints:
            wp = ET.SubElement(wps, f"{{{NS_C2}}}Waypoint")
            wp.append(q("Latitude", NS_C2, round(lat, 4)))
            wp.append(q("Longitude", NS_C2, round(lon, 4)))
    return xml_doc(root)


def parse_route_definition_xml(xml_body: str) -> RouteDefinition:
    root = ET.fromstring(xml_body)
    body = root.find(f".//{{{NS_C2}}}RouteDefinition")
    wps: list[tuple[float, float]] = []
    if body is not None:
        for wp in body.findall(f".//{{{NS_C2}}}Waypoint"):
            wps.append(
                (
                    float(text(wp, "Latitude") or 0),
                    float(text(wp, "Longitude") or 0),
                )
            )
    return RouteDefinition(
        route_name=text(body, "RouteName"),
        platform_id=text(body, "PlatformID"),
        waypoints=wps,
    )