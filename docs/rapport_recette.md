# Rapport de recette - WebCognitive Engine

Date : 30/11/2026 16:55  |  Top-K : 5  |  LLM : teste

**Resultat global : 12/12 controles reussis**

## Controles

| Controle | Statut | Detail |
|---|---|---|
| Corpus de 30 a 50 documents | OK | 39 documents |
| Au moins 3 formats differents | OK | docx, html, pdf, txt |
| Documents nettoyes (data/processed) | OK | 39 JSON |
| API en marche (/health) | OK |  |
| Base indexee (/stats) | OK | 39 documents, 2019 passages |
| Tableau de bord (/analytics) | OK | 4 formats, 13 mots-cles |
| Carte ACP des passages | OK |  |
| Page de chat servie (/) | OK |  |
| Ollama et modele disponibles | OK | llama3.2:3b |
| Recherche : bonne source dans le Top-5 | OK | 5/6 |
| Reponses : mot-cle attendu present | OK | 2/3 |
| Question hors corpus : le systeme refuse de repondre | OK | correct |

## Questions de validation

| # | Question | Rang de la bonne source | Mot-cle | Temps (s) |
|---|---|---|---|---|
| 1 | Quelle a été la consommation d'électricité en Nouvelle-Aquitaine en 2025 ? | 1 | oui | 53.4 |
| 3 | Quelle a été la production d'électricité en Occitanie en 2025 ? | 1 | non | 39.0 |
| 4 | Quel est le montant des investissements de RTE en Occitanie en 2025 ? | 1 | oui | 29.0 |
| 5 | Que prévoit la PPE3 pour l'éolien terrestre ? | 1 | - | 48.5 |
| 7 | Que dit négaWatt de l'étude ADEME sur un mix électrique 100 % renouvelable ? | 1 | - | 52.0 |
| 8 | Quelle est la place de l'énergie nucléaire dans le mix énergétique français ? | - | - | 97.9 |
| 9 | Quelle est la capitale de l'Australie ? | - | - | 24.1 |

## Reponses du systeme

**Q1. Quelle a été la consommation d'électricité en Nouvelle-Aquitaine en 2025 ?**

> La consommation d'électricité en Nouvelle-Aquitaine en 2025 s'est élevée à 42,3 TWh, soit une légère hausse de 1% par rapport à 2024. [1]

**Q3. Quelle a été la production d'électricité en Occitanie en 2025 ?**

> Selon le bilan électrique 2025 en Occitanie, la consommation d'électricité en Occitanie en 2025 s'est élevée à 37,2 TWh, soit un niveau en légère hausse (+1,1 %) par rapport à 2024.

**Q4. Quel est le montant des investissements de RTE en Occitanie en 2025 ?**

> Selon RTE, les investissements de RTE en Occitanie s'élèvent à 207 M€ en 2025.

**Q5. Que prévoit la PPE3 pour l'éolien terrestre ?**

> Selon la PPE3, l'objectif pour l'éolien terrestre est de 31 GW en puissance installée d'ici 2030 et entre 35 et 40 GW d'ici 2035. Cependant, il est prévu que le renouvellement des parcs existants sera privilégié et qu'une répartition plus équilibrée sur le territoire sera mise en place [1].

**Q7. Que dit négaWatt de l'étude ADEME sur un mix électrique 100 % renouvelable ?**

> NégaWatt se félicite de l'étude de l'Ademe « Vers un mix électrique 100 % renouvelable », qui « arrive à point de confidentialité, lors d'une deuxième réunion en novembre 2014. produisant 100 % de son électricité par des sources renouvelables n'est pas un fantasme » [3].

**Q8. Quelle est la place de l'énergie nucléaire dans le mix énergétique français ?**

> Selon les documents fournis, l'énergie nucléaire occupe une place importante dans le mix énergétique français. Cependant, il est important de noter que la réduction de moitié du parc nucléaire pourrait avoir des conséquences financières, sociales et environnementales importantes, comme mentionné dans le rapport de l'ADEME [1].
> 
> En revanche, les résultats de l'enquête de l'Électricité de France [4] montrent que 70% des Français sont favorables à la construction de centrales nucléaires et éoliennes, et que le nucléaire est considéré comme une filière énergétique ayant un impact faible sur la santé par kilowattheure produit [5].
> 
> Cependant, il est également mentionné que la part de production nucléaire devrait être compensée par la poursuite des actions d'efficacité énergétique et de production bas-carbone, comme mentionné dans le bilan prévisionnel de l'Électricité de France [3].
> 
> En résumé, l'énergie nucléaire est une partie importante du mix énergétique français, mais sa réduction doit être accompagée de mesures pour réduire les émissions de gaz à effet de serre et promouvoir la production bas-carbone.
> 
> Je ne sais pas : l'information n'est pas dans les documents du corpus.

**Q9. Quelle est la capitale de l'Australie ?**

> Je ne sais pas : l'information n'est pas dans les documents du corpus.

