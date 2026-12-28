#!/usr/bin/env python3
"""Génère zones_reference.csv et alertes_mb.csv depuis fond_zones_mb.geojson."""

import csv
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
FICHIER_GEOJSON = BASE_DIR / "fond_zones_mb.geojson"
DECALAGE_UTC = -5      # UTC-5 toute l'année
SUFFIXE_HEURE = "HAC"  # Ou "UTC-5" / "HNC" selon votre norme éditoriale

gj = json.loads(FICHIER_GEOJSON.read_text(encoding="utf-8"))
features = sorted(
    gj["features"],
    key=lambda ft: (ft["properties"]["CLC"], ft["properties"]["FEATURE_ID"]),
)

maj = datetime.now(timezone(timedelta(hours=DECALAGE_UTC))).strftime(
    f"%Y-%m-%d %H h %M ({SUFFIXE_HEURE})"
)

with (BASE_DIR / "zones_reference.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["FEATURE_ID", "nom_zone"])
    for ft in features:
        p = ft["properties"]
        w.writerow([p["FEATURE_ID"].strip(), p["NOM"].strip()])

with (BASE_DIR / "alertes_mb.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["FEATURE_ID", "nom_zone", "niveau", "nb_alertes", "alertes", "details", "maj"])
    for ft in features:
        p = ft["properties"]
        w.writerow([
            p["FEATURE_ID"].strip(),
            p["NOM"].strip(),
            "Aucune alerte",
            0,
            "Aucune alerte",
            "Aucune alerte active.",
            maj,
        ])

print(f"OK : {len(features)} zones générées ({maj})")