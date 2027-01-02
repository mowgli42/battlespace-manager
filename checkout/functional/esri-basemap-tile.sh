#!/usr/bin/env bash
# CHECKOUT_CANARY=upstream
# Esri World Dark Gray basemap tiles (see services/battlespace-display/web/src/lib/basemap.js).
set -euo pipefail
TILE_URL="https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/4/5/8"
curl -fsSI --max-time 15 "${TILE_URL}" | head -1 | grep -qE '^HTTP/.* (200|301|302)'