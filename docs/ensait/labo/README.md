# Ateliers d’algorithmique · Première année de l’ENSAIT

Ces ateliers sont destinés aux étudiants de première année de l’ENSAIT. Dans le parcours, CM signifie « cours magistral », TD « travaux dirigés » et TP « travaux pratiques ». Le CM couvre 4 heures, le TD 2 heures et les trois TP 3 heures chacun. Le numéro suivant TP distingue les travaux pratiques. Un fichier CSV est un tableau de texte organisé en colonnes.

Dans le [laboratoire de conception du CM](atelier-conception.html), formulez la règle et inspectez son exécution. Le [script associé au CM](python/cm_conception.py) permet de reproduire les exemples en Python.

Les pages `logique.html` et `manchette.html` permettent de commencer par la logique sur éprouvettes, puis de relier un essai matière, une mesure de capteur textile et un réassort. La page `texsante.html` permet d’examiner sur banc une lecture simulée de capteur textile. Pour les trois TP individuels, ouvrir `index.html` dans un navigateur. Les trois expériences fonctionnent hors ligne dans le dossier décompressé, avec les fichiers `atelier.js` et `atelier.css` à côté de la page. « Rechercher », « Former les groupes » et « Calculer la commande » appliquent les paramètres saisis. Les touches fléchées changent d’onglet lorsqu’un onglet a le focus.

Le [simulateur de la capsule indigo](capsule-indigo.html) accompagne le TD unique de deux heures. Commencez par la [fiche étudiant](../supports/TD_ENSAIT_Premiere_annee.pdf), puis vérifiez votre démarche dans le [corrigé](../supports/TD_ENSAIT_Premiere_annee_Corrige.pdf).

| Séance individuelle | Environnement interactif | Carnet étudiant | Jeu d’essai |
|---|---|---|---|
| TP1 · 180 min | Nuancier | `notebooks/TP1_Nuancier_Etudiant.ipynb` | `data/references.csv` |
| TP2 · 180 min | Procédés | `notebooks/TP2_Procedes_Etudiant.ipynb` | `data/procedes.csv` |
| TP3 · 180 min | Commande | `notebooks/TP3_Commande_Etudiant.ipynb` | `data/ventes.csv` |

Dans Jupyter ou dans Colab (Fichier → Importer un notebook), ouvrir le carnet et exécuter les cellules dans l’ordre. Le tableau de travail est intégré. Les fonctions à compléter indiquent leur nom lors du premier passage. Les carnets portant le suffixe `Corrige` contiennent les fonctions complètes et leurs vérifications.

Les diapositives du [CM](../projection.html) et celles du [TD et des trois TP](../projection-ateliers.html) peuvent aussi être ouvertes dans le navigateur.

Avec Python 3 seul, ouvrir le fichier `*_etudiant.py` de la séance et compléter les fonctions selon la fiche. Pour exécuter directement les corrigés depuis le dossier du laboratoire :

```bash
python python/tp1_recherche.py
python python/tp2_procedes.py
python python/tp3_ventes.py
```

Les trois scripts corrigés lisent les CSV du sous-dossier `data`. Les fiches de `text` rassemblent le travail demandé, les temps de travail et les solutions. Tous les jeux d’essai sont fictifs.
