\# GestionNotes



Application en ligne de commande permettant de suivre ses notes scolaires, calculer ses moyennes pondérées par matière et consulter sa moyenne générale.



\## Contexte du projet



Ce projet a été réalisé dans le cadre d'un TP d'informatique visant à mettre en pratique la gestion de versions avec Git et GitHub sur un développement complet, étape par étape, avec un historique de commits structuré et une documentation claire.



\## Objectifs



\- Concevoir un outil Python simple, modulaire et fonctionnel sans dépendance externe.

\- Séparer la logique métier (`fonctions.py`) de l'interface utilisateur (`main.py`).

\- Suivre l'évolution du code via Git et GitHub (minimum 5 commits significatifs et gestion d'un fichier `.gitignore`).

\- Sauvegarder les données localement entre deux exécutions.



\## Fonctionnalités réalisées



\- \*\*Ajout de notes\*\* par matière avec gestion des coefficients (virgule ou point acceptés).

\- \*\*Validation des saisies\*\* : refus des matières vides, des notes hors de l'intervalle 0–20, des coefficients négatifs ou nuls et des valeurs non numériques.

\- \*\*Calcul des moyennes pondérées\*\* par matière et de la moyenne générale (moyenne des moyennes de chaque matière).

\- \*\*Statistiques par matière\*\* : note minimale, note maximale, moyenne pondérée et mention correspondante.

\- \*\*Suppression d'une matière\*\* existante.

\- \*\*Persistance locale\*\* des données au format JSON (`notes.json`, exclu du suivi Git via `.gitignore`).



\## Technologies utilisées



\- \*\*Python 3\*\* (bibliothèque standard uniquement : module `json`)

\- \*\*Git\*\* (gestion de versions décentralisée en ligne de commande)

\- \*\*GitHub\*\* (hébergement du dépôt distant et suivi des commits)



\## Lancement du programme



```bash

git clone \[https://github.com/ton-pseudo/nom-du-projet.git](https://github.com/marcrub841-cmyk/gestionnotes.git)

cd gestionnotes

python main.py

```



\## Structure du dépôt



```text

GestionNotes/

├── .gitignore

├── fonctions.py

├── main.py

└── README.md

```



