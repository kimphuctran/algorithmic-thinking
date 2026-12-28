# Algorithmique

Kim Phuc Tran · ENSAIT – Université de Lille · Étudiants de première année de l’ENSAIT

Ouvrir **index.html** pour lire le cours. Les élèves ingénieurs textiles conçoivent leurs algorithmes sur papier et en pseudo-code, puis les réalisent en Python. Les applications relient la conception des matériaux textiles, les textiles instrumentés et la chaîne logistique. La page, la projection et le laboratoire fonctionnent aussi après extraction du dossier sur un ordinateur, sans connexion.

Dans le calendrier, CM signifie « cours magistral », TD « travaux dirigés » et TP « travaux pratiques ». Le chiffre suivant un sigle donne le rang de la séance de ce type. CM2 est donc le deuxième cours magistral. Un fichier PDF se lit ou s’imprime, un PPTX s’ouvre comme diaporama modifiable et un CSV contient un tableau de données. Le fichier ZIP rassemble le cours à décompresser.

## Supports

La [fiche des symboles](supports/Fiche_des_symboles.pdf) regroupe les signes de comparaison, les notations Python et les unités utilisés dans les exemples.

- **supports/Polycopie_ENSAIT_Premiere_annee.pdf** réunit le cours, les exercices de chaque séance, les corrigés pas à pas et les correspondances avec les 15 chapitres du manuel.
- **supports/Algorithmique_ENSAIT_Premiere_annee.pdf** et **supports/Algorithmique_ENSAIT_Premiere_annee.pptx** rassemblent les diapositives des quatre CM, du TD de deux heures et des trois TP. Le PowerPoint inclut les notes pour l'enseignement. **projection.html** permet de les parcourir au clavier dans le navigateur.
- [Énoncé et feuilles de travail du TD](supports/TD_ENSAIT_Premiere_annee.pdf) et [corrigé détaillé](supports/TD_ENSAIT_Premiere_annee_Corrige.pdf). Le [simulateur de la capsule indigo](labo/capsule-indigo.html) permet de rejouer les décisions après le travail sur papier.
- **supports/TP_ENSAIT_Premiere_annee.pdf** regroupe les trois travaux pratiques. Chaque TP dispose aussi de son propre PDF.
- **sources/** contient les textes modifiables du cours et du TD. Les textes sources des TP sont dans **labo/text/**.

## Séances

Les huit séances totalisent 15 heures. Après les deux premiers CM d’une heure, le TD de deux heures suit une capsule indigo de la coupe au départ des colis. Viennent ensuite le TP1, le CM3, le TP2, le CM4 et le TP3. Chacun des quatre CM dure une heure et chacun des trois TP individuels dure trois heures. Chaque TP compte pour un tiers de la note finale. Les trois sujets portent sur la recherche dans un nuancier, la comparaison de procédés de textiles synthétiques et la commande de T-shirts.

## Travaux pratiques

Ouvrir **labo/index.html** dans un navigateur. Commencer par **labo/logique.html** pour suivre une décision sur éprouvette, ou explorer **labo/manchette.html** pour passer de l’essai de maille à la mesure de résistance et au réassort. **labo/texsante.html** propose de contrôler sur banc une lecture simulée de fil sensible au glucose et d’électrode tricotée. Les trois onglets du laboratoire des TP utilisent des données pédagogiques fictives disponibles en CSV dans **labo/data/**. Les six carnets de **labo/notebooks/** sont autonomes. Choisir le carnet étudiant pour commencer, puis consulter le corrigé après l'essai. Un carnet peut être ouvert dans Jupyter ou importé dans Google Colab.

Avec Python 3.10 ou plus récent, lancer depuis la racine du dossier :

```bash
python labo/python/tp1_recherche.py
python labo/python/tp2_procedes.py
python labo/python/tp3_ventes.py
```

Des versions à compléter portent le suffixe **_etudiant.py**. Les trois TP principaux utilisent la bibliothèque standard. L'exemple facultatif sur les tableaux et graphiques dans les repères du polycopié utilise pandas et Matplotlib.

Le [projet de recherche TEX-KNOW](https://kimphuctran.github.io/TEX-KNOW/) prolonge la question de l’inspection textile.

## Référence

Tran, K. P. (2026). *Algorithmic Thinking in the Age of Generative AI: From Real-World Problems to Responsible Computational Solutions*. University textbook, December 2026. Manuscrit soumis. [Compagnon du manuel](https://kimphuctran.github.io/algorithmic-thinking/).
