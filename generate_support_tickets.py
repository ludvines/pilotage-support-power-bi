#!/usr/bin/env python3
"""
Génération de données simulées pour le projet Power BI
Pilotage du support Power BI - Asmodee
Schéma en étoile : Tickets (faits) + dimensions Date, Rapports, Catégories, Équipes
"""

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

# Seed pour reproductibilité
random.seed(42)

OUTPUT_DIR = Path("data")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ============================================================
# 1. Dimensions
# ============================================================

# Rapports (8-10)
RAPPORTS = [
    {"rapport_id": "R01", "nom_rapport": "Ventes France", "proprietaire": "Sophie Martin"},
    {"rapport_id": "R02", "nom_rapport": "Stocks & Approvisionnement", "proprietaire": "Thomas Leroy"},
    {"rapport_id": "R03", "nom_rapport": "Finance Groupe", "proprietaire": "Camille Dupont"},
    {"rapport_id": "R04", "nom_rapport": "RH & Effectifs", "proprietaire": "Julie Bernard"},
    {"rapport_id": "R05", "nom_rapport": "Marketing Digital", "proprietaire": "Alexandre Petit"},
    {"rapport_id": "R06", "nom_rapport": "Performance Commerciale Europe", "proprietaire": "Marie Rousseau"},
    {"rapport_id": "R07", "nom_rapport": "Logistique & Expéditions", "proprietaire": "Nicolas Moreau"},
    {"rapport_id": "R08", "nom_rapport": "Suivi Production", "proprietaire": "Laura Simon"},
    {"rapport_id": "R09", "nom_rapport": "Dashboard Direction", "proprietaire": "Pierre Lefèvre"},
]

# Catégories de tickets
CATEGORIES = [
    {"categorie_id": "C1", "nom_categorie": "Actualisation en échec"},
    {"categorie_id": "C2", "nom_categorie": "Droits d'accès"},
    {"categorie_id": "C3", "nom_categorie": "Chiffre contesté"},
    {"categorie_id": "C4", "nom_categorie": "Lenteur"},
    {"categorie_id": "C5", "nom_categorie": "Demande d'évolution"},
]

# Équipes
EQUIPES = [
    {"equipe_id": "E1", "nom_equipe": "Finance"},
    {"equipe_id": "E2", "nom_equipe": "Ventes"},
    {"equipe_id": "E3", "nom_equipe": "Marketing"},
    {"equipe_id": "E4", "nom_equipe": "Logistique"},
    {"equipe_id": "E5", "nom_equipe": "Production"},
    {"equipe_id": "E6", "nom_equipe": "RH"},
]

# ============================================================
# 2. Table Date (12 mois : 1er jan 2025 → 31 déc 2025)
# ============================================================

def generate_date_table(start_date: datetime, end_date: datetime):
    dates = []
    current = start_date
    while current <= end_date:
        dates.append({
            "date": current.strftime("%Y-%m-%d"),
            "annee": current.year,
            "mois": current.month,
            "mois_nom": current.strftime("%B").capitalize(),  # January → will adjust
            "trimestre": f"T{(current.month - 1) // 3 + 1}",
            "semaine": current.isocalendar()[1],
            "jour_semaine": current.strftime("%A"),
            "jour_semaine_num": current.weekday(),  # 0=lundi
        })
        current += timedelta(days=1)
    return dates

# Noms de mois et jours en français
MOIS_FR = {
    1: "Janvier", 2: "Février", 3: "Mars", 4: "Avril", 5: "Mai", 6: "Juin",
    7: "Juillet", 8: "Août", 9: "Septembre", 10: "Octobre", 11: "Novembre", 12: "Décembre"
}
JOURS_FR = {
    0: "Lundi", 1: "Mardi", 2: "Mercredi", 3: "Jeudi", 4: "Vendredi", 5: "Samedi", 6: "Dimanche"
}

def generate_date_table_fr(start_date: datetime, end_date: datetime):
    dates = []
    current = start_date
    while current <= end_date:
        weekday = current.weekday()
        dates.append({
            "date": current.strftime("%Y-%m-%d"),
            "annee": current.year,
            "mois": current.month,
            "mois_nom": MOIS_FR[current.month],
            "trimestre": f"T{(current.month - 1) // 3 + 1}",
            "semaine": current.isocalendar()[1],
            "jour_semaine": JOURS_FR[weekday],
            "jour_semaine_num": weekday,  # 0 = Lundi
        })
        current += timedelta(days=1)
    return dates

# ============================================================
# 3. Génération des tickets (~1500)
# ============================================================

def generate_tickets(n_tickets: int = 1500, start: datetime = None, end: datetime = None):
    if start is None:
        start = datetime(2025, 1, 1)
    if end is None:
        end = datetime(2025, 12, 31)

    tickets = []
    total_days = (end - start).days

    # Pondérations pour rendre réaliste
    # Certains rapports concentrent plus d'incidents (R03 Finance et R01 Ventes)
    rapport_weights = {
        "R01": 18, "R02": 10, "R03": 22, "R04": 8, "R05": 9,
        "R06": 12, "R07": 11, "R08": 6, "R09": 4
    }
    rapports_list = list(rapport_weights.keys())
    rapports_w = list(rapport_weights.values())

    # Catégories : Actualisation en échec plus fréquente
    cat_weights = {"C1": 30, "C2": 18, "C3": 15, "C4": 20, "C5": 17}
    cats_list = list(cat_weights.keys())
    cats_w = list(cat_weights.values())

    equipe_ids = [e["equipe_id"] for e in EQUIPES]
    priorites = ["Basse", "Moyenne", "Haute"]
    priorite_weights = [40, 40, 20]  # Haute un peu moins fréquente

    for i in range(1, n_tickets + 1):
        ticket_id = f"T-{i:04d}"

        # Date d'ouverture aléatoire sur la période
        offset = random.randint(0, total_days)
        date_ouv = start + timedelta(days=offset)

        # Boost lundi pour "Actualisation en échec"
        categorie_id = random.choices(cats_list, weights=cats_w, k=1)[0]

        # Si lundi (weekday=0) et catégorie C1, on accepte ; sinon on peut forcer un peu plus de C1 le lundi
        if date_ouv.weekday() == 0 and random.random() < 0.35:
            categorie_id = "C1"

        rapport_id = random.choices(rapports_list, weights=rapports_w, k=1)[0]
        equipe_id = random.choice(equipe_ids)
        priorite = random.choices(priorites, weights=priorite_weights, k=1)[0]

        # Délai de résolution selon priorité
        if priorite == "Haute":
            delai_jours = random.randint(0, 2)  # 0 à 2 jours
        elif priorite == "Moyenne":
            delai_jours = random.randint(1, 4)
        else:  # Basse
            delai_jours = random.randint(2, 7)

        # ~5% encore ouverts (pas de date_resolution)
        is_open = random.random() < 0.05

        if is_open:
            # Tickets ouverts : plutôt récents
            if (end - date_ouv).days > 30:
                # Forcer une date plus récente pour les ouverts
                date_ouv = end - timedelta(days=random.randint(0, 25))
            date_res = None
            statut = random.choice(["Ouvert", "En cours"])
        else:
            date_res = date_ouv + timedelta(days=delai_jours)
            if date_res > end:
                date_res = end
            statut = "Résolu"

        tickets.append({
            "ticket_id": ticket_id,
            "date_ouverture": date_ouv.strftime("%Y-%m-%d"),
            "date_resolution": date_res.strftime("%Y-%m-%d") if date_res else "",
            "rapport_id": rapport_id,
            "categorie_id": categorie_id,
            "equipe_id": equipe_id,
            "priorite": priorite,
            "statut": statut,
        })

    return tickets

# ============================================================
# 4. Écriture des CSV
# ============================================================

def write_csv(filename: str, rows: list, fieldnames: list):
    path = OUTPUT_DIR / filename
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"  ✓ {path.name} → {len(rows)} lignes")

def main():
    print("Génération des données pour le projet Power BI – Pilotage du support\n")

    # Dimensions
    print("Dimensions :")
    write_csv("dim_rapports.csv", RAPPORTS, ["rapport_id", "nom_rapport", "proprietaire"])
    write_csv("dim_categories.csv", CATEGORIES, ["categorie_id", "nom_categorie"])
    write_csv("dim_equipes.csv", EQUIPES, ["equipe_id", "nom_equipe"])

    # Date
    start = datetime(2025, 1, 1)
    end = datetime(2025, 12, 31)
    dates = generate_date_table_fr(start, end)
    write_csv("dim_date.csv", dates, [
        "date", "annee", "mois", "mois_nom", "trimestre", "semaine", "jour_semaine", "jour_semaine_num"
    ])

    # Faits
    print("\nTable de faits :")
    tickets = generate_tickets(1500, start, end)
    write_csv("fact_tickets.csv", tickets, [
        "ticket_id", "date_ouverture", "date_resolution",
        "rapport_id", "categorie_id", "equipe_id", "priorite", "statut"
    ])

    # Stats rapides
    n_ouverts = sum(1 for t in tickets if t["date_resolution"] == "")
    n_haut = sum(1 for t in tickets if t["priorite"] == "Haute")
    print(f"\nVérifications :")
    print(f"  - Tickets total        : {len(tickets)}")
    print(f"  - Tickets non résolus  : {n_ouverts} ({100*n_ouverts/len(tickets):.1f}%)")
    print(f"  - Priorité Haute       : {n_haut}")
    print(f"\nFichiers prêts dans : {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
