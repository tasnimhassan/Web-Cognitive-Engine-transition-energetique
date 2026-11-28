# Étape 1 — Cadrage, corpus et stratégie d'ingestion

Projet **WebCognitive Engine** — Tesline HASSAN OKIEH — M2 THYP 2026/2027

## 1. Périmètre fonctionnel (cahier des charges synthétique)
**Projet** : assistant conversationnel local sur la **transition énergétique en France** (production, consommation, énergies renouvelables, scénarios, PPE3, financement, débats).
**Thème unique** : la transition énergétique et le système électrique français.
**Utilisateur cible** : étudiant, analyste ou citoyen qui cherche un chiffre ou une position sourcée.

| Besoin | Description | Étape |
|---|---|---|
| F1 | Ingérer des PDF, HTML, DOCX et TXT | 2 |
| F2 | Nettoyer et normaliser le texte | 2 |
| F3 | Découper en passages et vectoriser avec un modèle local | 3 |
| F4 | Stocker en base vectorielle et indexer par une API | 4 |
| F5 | Recherche sémantique et RAG local (Ollama) | 5 |
| F6 | Interface de chat avec affichage des sources | 6 |
| F7 | Tableau de bord d'analyse du corpus | 7 |
| F8 | Recette, documentation et livraison sur Git | 8 |

**Contraintes** : 100 % local, outils libres, aucun service cloud payant, traçabilité (fichier et page pour chaque information).
**Hors périmètre** : OCR des PDF scannés, authentification, multi-utilisateurs, mémoire de conversation.

## 2. Corpus : 39 documents, thème unique
Inventaire dans `corpus/sources.csv` (39 sources). Le dossier `data/raw/` contient les documents après `python -m scripts.fetch_corpus`.

| Format | Nombre | Contenu |
|---|---|---|
| PDF | 22 | bilans électriques RTE 2025 (national et régions), Bilan prévisionnel, ADEME, négaWatt, Sauvons le Climat, Cour des comptes européenne, documents parlementaires |
| HTML | 7 | analyses juridiques et articles de presse sur la PPE3 et sur le rapport 2026 de la Cour des comptes |
| TXT | 6 | 5 pages Wikipédia (transition énergétique, politique énergétique, éolien, solaire, nucléaire) et une question écrite à l'Assemblée nationale |
| DOCX | 4 | articles de Connaissance des Énergies et de la presse, convertis en Word |
| **Total** | **39** | **2 019 passages indexés** |

Les sources couvrent des points de vue variés : opérateurs et agences (RTE, ADEME), associations et filières (négaWatt, Sauvons le Climat, France Renouvelables), institutions (Cour des comptes, Assemblée nationale), presse spécialisée et Wikipédia.

Les fichiers `.docx` et `.txt` sont obtenus par **conversion de pages web** (le script extrait le texte principal). La plage demandée est de 30 à 50 documents : le corpus la respecte.

> **Sources écartées** : 45 sources avaient été listées au départ ; 6 n'ont pas pu être téléchargées (site qui bloque le téléchargement automatique ou lien modifié) et ont été retirées de la liste : `ser_reaction_bilan_previsionnel_rte_2025.pdf`, `ademe_marches_emplois_te_2022.pdf`, `attac_rapport_ademe_100_enr.pdf`, `ppe3_maire_info.html`, `cour_comptes_2023_eolien_maire_info.docx`, `cour_comptes_europeenne_2018_lematin.docx`.

```powershell
python -m scripts.fetch_corpus    # télécharge et convertit les documents dans data/raw/
python -m scripts.check_corpus    # vérifie le nombre de documents par format
```

## 3. Audit visuel avant le code
Chaque document est ouvert pour vérifier : texte sélectionnable (pas un scan), contenu riche, pas de doublon.
Questions de validation (fichier `docs/validation_questions.json`, utilisées par `scripts/evaluate.py` et `scripts/recette.py`).
Les réponses attendues viennent d'extraits : **à confirmer dans les documents et à compléter avec la page**.

| # | Question | Fichier source | Page | Réponse attendue |
|---|---|---|---|---|
| 1 | Quelle a été la consommation d'électricité en Nouvelle-Aquitaine en 2025 ? | rte_fiche_presse_nouvelle_aquitaine_2025.pdf | _ | 42,3 TWh (à confirmer) |
| 2 | Quelle puissance solaire est installée en Nouvelle-Aquitaine fin 2025 ? | rte_fiche_presse_nouvelle_aquitaine_2025.pdf | _ | 6 800 MW (à confirmer) |
| 3 | Quelle a été la production d'électricité en Occitanie en 2025 ? | rte_fiche_presse_occitanie_2025.pdf | _ | 32,7 TWh (à confirmer) |
| 4 | Quel est le montant des investissements de RTE en Occitanie en 2025 ? | rte_fiche_presse_occitanie_2025.pdf | _ | 207 M€ (à confirmer) |
| 5 | Que prévoit la PPE3 pour l'éolien terrestre ? | ppe3_*.html, cde_ppe3_decret_afp.docx | _ | lecture manuelle |
| 6 | Combien d'aides publiques aux énergies renouvelables la Cour des comptes a-t-elle chiffrées ? | cour_comptes_2026_*.html | _ | 26 milliards d'euros (à confirmer) |
| 7 | Que dit négaWatt de l'étude ADEME sur un mix 100 % renouvelable ? | negawatt_analyse_etude_ademe_100enr.pdf | _ | lecture manuelle |
| 8 | Quelle est la place de l'énergie nucléaire dans le mix français ? | wiki_energie_nucleaire_france.txt | _ | lecture manuelle |
| 9 | Quelle est la capitale de l'Australie ? | aucune (hors corpus) | — | « Je ne sais pas » |

## 4. Environnement et versionnement
```powershell
git init
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
git add . ; git commit -m "Etape 1 : cadrage et arborescence" ; git tag etape-1
```

## 5. Arborescence
```
webcognitive/
├── data/raw/          sources brutes (39 documents, non versionnées)
├── data/processed/    documents nettoyés, JSON + Markdown (généré)
├── data/chroma/       base vectorielle (générée)
├── corpus/sources.csv inventaire des 39 sources
├── docs/              cadrage, manuel, spécification, rapport de recette
├── scripts/           fetch_corpus, check_corpus, evaluate, recette
├── src/               config, ingestion/, chunking, embeddings, vectorstore,
│                      pipeline, search, rag, analytics, api
├── static/            interface web (chat et tableau de bord)
└── tests/             tests unitaires
```
