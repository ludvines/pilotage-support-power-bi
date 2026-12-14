# Pilotage du support Power BI

Projet personnel de tableau de bord Power BI qui simule le suivi d'un support utilisateurs BI : tickets ouverts et résolus, délais de résolution, causes d'incidents.

> Les données sont **simulées** (générées par un script Python). Elles reproduisent un contexte de support Power BI, sans aucune donnée réelle.

## Objectif

Répondre à trois questions qu'une équipe BI se pose au quotidien :

1. Combien de tickets reçoit-on, et à quel rythme les résout-on ?
2. Respecte-t-on le délai cible de 3 jours ?
3. Quelles sont les causes d'incidents les plus fréquentes, et quels rapports sont les plus touchés ?

## Contenu du dépôt

| Fichier | Rôle |
| --- | --- |
| `generate_support_tickets.py` | Script Python qui génère les données simulées |
| `fact_tickets.csv` | Table de faits : 1 500 tickets sur 12 mois |
| `dim_categories.csv` | 5 catégories d'incident |
| `dim_equipes.csv` | 6 équipes utilisatrices |
| `dim_rapports.csv` | 9 rapports |
| `dim_date.csv` | Calendrier (365 jours) |
| `Dashboard pilotage support.pdf` | Export du rapport (2 pages) |

## Modèle de données

Schéma en étoile : une table de faits `fact_tickets` reliée aux quatre dimensions par des relations plusieurs-à-un.

- `fact_tickets` : ticket_id, date_ouverture, date_resolution, rapport_id, categorie_id, equipe_id, priorite, statut
- `dim_categories` : categorie_id, nom_categorie
- `dim_equipes` : equipe_id, nom_equipe
- `dim_rapports` : rapport_id, nom_rapport, proprietaire
- `dim_date` : date, annee, mois, mois_nom, trimestre, semaine, jour_semaine, jour_semaine_num

## Indicateurs (DAX)

| Indicateur | Définition |
| --- | --- |
| Nombre de tickets | Nombre de lignes de `fact_tickets` |
| Tickets résolus | Tickets qui ont une date de résolution |
| Tickets ouverts | Tickets sans date de résolution |
| % Tickets résolus | Tickets résolus ÷ nombre de tickets |
| Délai moyen de résolution (jours) | Moyenne du nombre de jours entre ouverture et résolution |
| Tickets dans le délai cible | Tickets résolus en 3 jours ou moins |
| % dans le délai cible | Tickets dans le délai cible ÷ tickets résolus |

Exemples de formules :

```
Nombre de tickets = COUNTROWS('fact_tickets')

% dans le délai cible = DIVIDE([Tickets dans le délai cible], [Tickets résolus])
```

## Ce que montre le rapport

**Page 1 – Indicateurs clés du pilotage support**

- 1 500 tickets, dont 96 % résolus.
- Délai moyen de 2,97 jours, juste sous la cible de 3 jours, mais seulement 64,5 % des tickets sont résolus dans le délai : la moyenne masque des tickets plus longs.
- Les échecs d'actualisation sont la première cause de tickets (505 sur 1 500).

**Page 2 – Analyse des incidents**

- Deux rapports (Finance Groupe et Ventes France) concentrent plus de 40 % des tickets.
- Les tickets de priorité Haute sont résolus en environ 1 jour, contre environ 4 jours pour la priorité Basse.
- La matrice catégorie × priorité confirme que les échecs d'actualisation dominent à tous les niveaux de priorité.

## Reproduire le projet

1. Lancer `python generate_support_tickets.py` pour régénérer les CSV (ou utiliser ceux du dépôt).
2. Importer les 5 CSV dans Power BI.
3. Créer les relations plusieurs-à-un entre `fact_tickets` et les dimensions.
4. Recréer les mesures DAX ci-dessus et les visuels.

## Outils

Python, Power BI (modèle en étoile, DAX), SQL pour l'exploration.

## Pistes d'amélioration

- Connecter le rapport à une vraie source de données (par exemple dans Databricks) au lieu de fichiers CSV.
- Ajouter l'historique d'actualisation des rapports pour suivre leur santé.
- Documenter chaque indicateur dans le rapport lui-même.

## Auteure

Adèle Adewinogo – Master Data Science & Business Intelligence, EPITECH
