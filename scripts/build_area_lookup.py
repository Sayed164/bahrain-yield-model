"""p03: build data/area_lookup.csv from data/block_lookup.csv and draw a check map.

Freehold basis: Prime Minister's Decision No. 27 of 2025 (amending Decision 43 of 2003)
and the SLRB "Areas of ownership by non-Bahrainis of built real estate and lands" maps
(file dated 16 Nov 2025). Block centroids: worldpostalcodes.org Bahrain list.
Named-place points: OpenStreetMap / Nominatim (29 Nov 2026).

Run from the repo root:  python scripts/build_area_lookup.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
blocks = pd.read_csv(ROOT / "data" / "block_lookup.csv", dtype={"block": str})

# Sub-areas: id -> (name, parent area_id, governorate, area-level freehold, zone, basis, point override)
# Point override = a named-place point from OSM where it represents the market better than the
# mean of block centroids (projects and areas whose blocks spill into neighbouring districts).
SUB_AREAS = {
    "juffair": ("Juffair", "juffair", "Capital", "yes", "BA/BB mixed-use zones",
                "Decision 27/2025 map: Capital, BA/BB zones cover Juffair", (26.21463, 50.60413)),
    "seef": ("Seef", "seef", "Capital", "yes", "BB/BC mixed-use zones",
             "Decision 27/2025 map: Capital, BB/BC zones in Seef district", (26.23264, 50.53822)),
    "amwaj": ("Amwaj Islands", "amwaj", "Muharraq", "yes", "named project",
              "Decision 27/2025 map: Muharraq, Amwaj Islands project", (26.29474, 50.66645)),
    "bahrain_bay_reef": ("Bahrain Bay & Reef Island", "bahrain_bay_reef", "Capital", "yes", "named projects",
                         "Decision 27/2025 map: Capital, Bahrain Bay and Reef Island projects", (26.24566, 50.57383)),
    "diyar": ("Diyar Al Muharraq", "diyar", "Muharraq", "yes", "named project",
              "Decision 27/2025 map: Muharraq, Diyar Al Muharraq project", (26.31400, 50.63719)),
    "busaiteen": ("Busaiteen (incl. Al Sayh)", "busaiteen", "Muharraq", "partial", "BC mixed-use zones in some blocks",
                  "Decision 27/2025 map: Muharraq, BC zones on the Al Sayh coast and south of Diyar only", (26.27192, 50.60284)),
    "saar": ("Saar", "saar", "Northern", "partial", "BC mixed-use zones along the highways",
             "Decision 27/2025 map: Northern, BC parcels along Shaikh Isa bin Salman Hwy (blocks 525, 527)", (26.18983, 50.49417)),
    "janabiya": ("Janabiya", "janabiya", "Northern", "partial", "possible single BC parcel (low confidence)",
                 "Decision 27/2025 map: Northern, one BC parcel near the Saar boundary may fall in block 575", None),
    "hamala": ("Hamala", "hamala", "Northern", "no", "none",
               "Decision 27/2025 map: Northern, no zones or projects in Hamala", None),
    "riffa_views": ("Riffa Views", "riffa", "Southern", "yes", "named project",
                    "Decision 27/2025 map: Southern, Riffa Views project", (26.09355, 50.56483)),
    "riffa_rest": ("Rest of Riffa", "riffa", "Southern", "no", "none",
                   "Decision 27/2025 map: Southern, no BA/BB/BC zones in Riffa", None),
}


def build() -> pd.DataFrame:
    rows = []
    for sid, (name, aid, gov, fh, zone, basis, point) in SUB_AREAS.items():
        b = blocks[blocks.sub_area_id == sid]
        if b.empty:
            raise ValueError(f"no blocks for {sid}")
        lat, lon = point if point else (b.lat.mean(), b.lon.mean())
        rows.append({
            "sub_area_id": sid, "sub_area_name": name, "area_id": aid, "governorate": gov,
            "lat": round(lat, 5), "lon": round(lon, 5),
            "point_source": "OSM named place" if point else "mean of block centroids",
            "freehold": fh, "freehold_zone": zone,
            "blocks": ";".join(b.block), "n_blocks": len(b),
            "blocks_freehold": ";".join(b.loc[b.freehold != "no", "block"]),
            "freehold_basis": basis,
        })
    return pd.DataFrame(rows)


def check_map(areas: pd.DataFrame, path: Path) -> None:
    import folium

    colour = {"yes": "green", "partial": "orange", "no": "gray"}
    m = folium.Map(location=[26.19, 50.55], zoom_start=11, tiles="OpenStreetMap")
    for r in blocks.itertuples():
        folium.CircleMarker(
            [r.lat, r.lon], radius=4, color=colour[r.freehold], fill=True, fill_opacity=0.8,
            tooltip=f"Block {r.block} · {r.block_name} → {r.sub_area_id} · freehold {r.freehold} ({r.zone}, {r.confidence})",
        ).add_to(m)
    for r in areas.itertuples():
        folium.Marker(
            [r.lat, r.lon], icon=folium.Icon(color=colour[r.freehold], icon="home"),
            tooltip=f"{r.sub_area_name}: freehold {r.freehold} · {r.freehold_zone}",
        ).add_to(m)
    legend = ("<div style='position:fixed;bottom:20px;left:20px;z-index:999;background:white;padding:8px 12px;"
              "border-radius:8px;font:13px sans-serif;box-shadow:0 1px 4px rgba(0,0,0,.3)'>"
              "<b>p03 check map</b><br>Pins = sub-area points · dots = blocks<br>"
              "<span style='color:green'>●</span> freehold yes &nbsp;<span style='color:orange'>●</span> partial "
              "&nbsp;<span style='color:gray'>●</span> no</div>")
    m.get_root().html.add_child(folium.Element(legend))
    m.save(str(path))


if __name__ == "__main__":
    areas = build()
    areas.to_csv(ROOT / "data" / "area_lookup.csv", index=False)
    print(areas[["sub_area_id", "lat", "lon", "freehold", "n_blocks", "blocks_freehold"]].to_string(index=False))
    try:
        check_map(areas, ROOT / "report" / "p03_check_map.html")
        print("check map -> report/p03_check_map.html")
    except ImportError:
        print("folium not installed; skipped the check map")
