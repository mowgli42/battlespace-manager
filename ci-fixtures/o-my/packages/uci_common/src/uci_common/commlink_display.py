"""Operator commlink board derived from directory + live status reports."""

from __future__ import annotations

from typing import Any

from uci_common.directory_xml import DirectoryCommLink, DirectoryContact, DirectoryDocument


def build_commlink_display(
    directory: DirectoryDocument,
    statuses: dict[str, Any],
    reservations: dict[str, Any],
) -> dict[str, Any]:
    contacts = [
        {
            "id": c.id,
            "platform": c.platform,
            "name": c.name,
            "lat": c.lat,
            "lon": c.lon,
        }
        for c in directory.contacts
    ]
    links: list[dict[str, Any]] = []
    for link in directory.comm_links:
        status = statuses.get(link.id)
        row: dict[str, Any] = {
            "link_id": link.id,
            "type": link.type,
            "subtype": link.subtype,
            "resource_id": link.resource_id,
            "contract_id": link.contract_id,
            "frequency_mhz": link.frequency_mhz,
            "status": "unknown",
            "operational_state": "unknown",
        }
        if status is not None:
            row["status"] = getattr(status, "operational_state", None) or getattr(status, "status", "unknown")
            row["operational_state"] = getattr(status, "operational_state", row["status"])
            row["used_minutes"] = getattr(status, "used_minutes", 0)
        links.append(row)
    res_rows = []
    for rid, res in (reservations or {}).items():
        res_rows.append(
            {
                "reservation_id": rid,
                "resource_id": getattr(res, "resource_id", ""),
                "link_id": getattr(res, "link_id", None),
                "status": getattr(res, "status", ""),
            }
        )
    summary = {
        "total_links": len(links),
        "active_links": sum(1 for ln in links if (ln.get("operational_state") or "").upper() in {"UP", "ACTIVE", "LIVE"}),
        "contacts": len(contacts),
        "reservations": len(res_rows),
    }
    return {
        "links": links,
        "contacts": contacts,
        "reservations": res_rows,
        "summary": summary,
        "version": directory.version,
    }


def commlink_stats(display: dict[str, Any]) -> dict[str, Any]:
    summary = display.get("summary") or {}
    return {
        "total_links": summary.get("total_links", len(display.get("links") or [])),
        "active_links": summary.get("active_links", 0),
        "contacts": summary.get("contacts", len(display.get("contacts") or [])),
        "reservations": summary.get("reservations", len(display.get("reservations") or [])),
    }