# Algorithmique

Kim Phuc Tran · ENSAIT – Université de Lille · Première année E1 et A1

Ouvrir **index.html** pour lire le cours. Les élèves ingénieurs textiles conçoivent leurs algorithmes sur papier et en pseudo-code, puis les réalisent en Python. Les applications relient la conception des matériaux textiles, les textiles instrumentés et la chaîne logistique. La page, la projection et le laboratoire fonctionnent aussi après extraction du dossier sur un ordinateur, sans connexion.

## Supports

- **supports/Polycopie_ENSAIT_E1_A1.pdf** réunit le cours, les exercices de chaque séance, les corrigés pas à pas et les correspondances avec les 15 chapitres du manuel.
- **supports/CM_ENSAIT_E1_A1.pdf** et **supports/CM_ENSAIT_E1_A1.pptx** rassemblent les diapositives des quatre CM, deux TD et trois TP. Le PowerPoint inclut les notes pour l'enseignement. **projection.html** permet de les parcourir au clavier dans le navigateur.
- **supports/TD_ENSAIT_E1_A1.pdf** et **supports/TP_ENSAIT_E1_A1.pdf** contiennent les énoncés. Chaque séance dispose également de son propre PDF.
- **sources/** contient les textes modifiables du cours et des TD. Les textes sources des TP sont dans **labo/text/**.

## Séances

Le parcours alterne 4 CM d'une heure, 2 TD d'une heure et 3 TP individuels de trois heures, dans l'ordre indiqué au sommaire du polycopié. Chaque TP compte pour un tiers de la note finale. Les trois sujets portent sur la recherche dans un nuancier, la comparaison de procédés de textiles synthétiques et la commande de T-shirts.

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

Kim Phuc Tran, *Algorithmic Thinking in the Age of Generative AI – From Real-World Problems to Responsible Computational Solutions*, manuscrit d'enseignement révisé en décembre 2026. [Compagnon du manuel](https://kimphuctran.github.io/algorithmic-thinking/).
