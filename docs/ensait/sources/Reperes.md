# Revenir au manuel et poursuivre

Le parcours reprend les quinze chapitres de *Algorithmic Thinking in the Age of Generative AI – From Real-World Problems to Responsible Computational Solutions*, de Kim Phuc Tran, manuscrit soumis, version de décembre 2026. Les renvois ci-dessous suivent les numéros de chapitre du manuscrit. La lecture de chaque chapitre peut commencer par la question indiquée.

| Chapitre | Question dans le manuel | Où la retrouver dans le parcours ENSAIT |
|---|---|---|
| 1 · Pourquoi étudier les algorithmes ? | Quelle question est-on vraiment en train de résoudre ? | Ouverture et cas « Stock », longueur continue d'un rouleau |
| 2 · Espace d'états | Que faut-il garder en mémoire après chaque événement ? | cas « Stock », stock admis et stock en attente |
| 3 · Structures de données | Quelles opérations une représentation rend-elle possibles ? | cas « Stock » et TD, listes, dictionnaires et références en double |
| 4 · Conception classique | Quand une solution partielle permet-elle d'écarter des choix ? | cas « Laize » et TD, dichotomie, graphe et assortiment |
| 5 · Correction, approximation et taille | Comment justifier le résultat et compter le travail ? | cas « Laize » et TP1, invariant, pire cas, coût de préparation |
| 6 · Parcours en profondeur et composantes | Où le prototype peut-il revenir en retouche ? | cas « Laize » et prolongement Réseaux, suivre des flèches et vérifier le retour |
| 7 · Plus courts chemins entre tous les sites | Quel délai obtenir si un site relais est autorisé ? | Prolongement Réseaux, stock, atelier relais et montage |
| 8 · Flots, coupes et couplages | Peut-on tester tous les lots sur des bancs compatibles ? | cas « Laize » et prolongement Réseaux, deux lots et deux bancs |
| 9 · Données et apprentissage | L'information était-elle disponible au moment de décider ? | cas « Données », TP2 et TP3, unités, normalisation et séparation chronologique |
| 10 · Évaluation et capacité | Combien d'alertes deviennent des contrôles effectifs ? | cas « Données » et TD, rappel, précision, calibration et capacité |
| 11 · Explication et contrôle humain | Quelle observation peut faire réviser une décision ? | cas « Données », TD et cas « Étiquette », justification et vérification humaine |
| 12 · Recherche et génération | Quelles sources entrent dans la réponse, et peut-on les vérifier ? | cas « Étiquette » et TD, tri des fiches, budget, réponse étayée ou en attente |
| 13 · Décisions dans plusieurs secteurs | La même règle garde-t-elle le même sens ailleurs ? | cas « Étiquette » et TP3, référence exacte, tailles, transfert prévision–commande |
| 14 · Évaluer en situation | Peut-on rejouer le choix, l'arrêter et reprendre ? | cas « Étiquette » et TP3, essai chronologique, journal et repli |
| 15 · Retour à la question de départ | Que faudrait-il changer dans l'énoncé initial ? | Question finale ci-dessous sur l'affectation de stock |

Le cours en 15 h met au premier plan des calculs qu'on peut refaire à la main. Le chapitre 4 prolonge le graphe par les plus courts chemins pondérés et les plans de tâches. Le chapitre 5 approfondit les garanties d'approximation et les coûts de mémoire. Les chapitres 9 et 12 prolongent le parcours vers les modèles statistiques et la recherche avec génération. L'annexe E du manuel propose le prolongement théorique sur les circuits et les limites de la vérification.

## Un dernier bon de commande

Une boutique commande trois vestes taille M pour vendredi. La vue nationale affiche quatre unités M. Deux sont à Lille et disponibles jeudi. Une est à Lyon et arriverait lundi. Une quatrième, à Lille, est réservée. Quelle quantité l'équipe peut-elle promettre ? Donnez un test qui distingue une erreur de délai d'une erreur de réservation. Indiquez ce qu'il faudrait connaître pour réviser la promesse.

**Correction.** À vendredi, deux unités satisfont simultanément les contraintes de taille, de délai et de disponibilité. La proposition est une livraison de deux, avec une unité restant à arbitrer. Pour tester le délai, avancer seulement l'arrivée de l'unité de Lyon au jeudi : la promesse passe à trois. Revenir aux données d'origine et libérer seulement la réservation lilloise : on passe aussi à trois. Partir à chaque fois du même état sépare les deux causes. L'accord du client pour une livraison partielle ou pour un report relève d'une décision distincte. Un total stocké seul ne permet pas de reconstruire cette réponse.

## Glossaire des symboles et notations

Pour lire une ligne de calcul, repérez d’abord l’objet, puis son unité, puis l’action demandée. Dans « R03, 320 cm », R03 nomme le rouleau, 320 donne la mesure et cm précise l’unité. Changer la référence peut changer la décision même si le nombre reste le même.

### Lire les sigles et les identifiants

| Écriture rencontrée | Signification et exemple |
|---|---|
| CM, TD, TP | Cours magistral, travail dirigé, travaux pratiques. Le TD de la capsule Indigo occupe une seule séance de 2 heures. |
| R03, C1, F2, J8 | Références locales aux tableaux du TD. R03 repère un rouleau, C1 un colis, F2 une fiche documentaire et J8 une jupe. Le zéro de R03 fait partie de son nom. |
| S5, k, n, i | S5 désigne la semaine 5. Dans le TP des ventes, k compte les semaines de la fenêtre, n les semaines évaluées et i est un indice de liste. Dans le TP des procédés, k compte les groupes. La signification dépend de la question. |
| OK, ECG, SCM | OK est le statut « admis » du magasin. ECG signifie électrocardiogramme. Dans le banc simulé, ECG-01 nomme une fenêtre de lecture. SCM, de l’anglais *supply chain management*, signifie gestion de la chaîne logistique. |
| TEX-KNOW, DFS, RAG | TEX-KNOW est le nom du projet d’inspection *Testable Experiments & Knowledge*. DFS signifie *depth-first search*, parcours en profondeur. RAG signifie *retrieval-augmented generation*, génération augmentée par recherche de documents. |
| BFS, kNN, VP, FP, FN, VN | BFS (*breadth-first search*) est le parcours en largeur. kNN (*k-nearest neighbors*) consulte les k voisins les plus proches. VP désigne un vrai positif, FP un faux positif, FN un faux négatif et VN un vrai négatif. « Positif » signifie ici envoyé en revue. |
| IA, RGPD, UE | Intelligence artificielle, règlement général sur la protection des données, Union européenne. Un « art. » désigne un article de règlement. |
| CSV et extensions | CSV, *comma-separated values*, désigne un tableau enregistré en texte avec un séparateur entre les colonnes. Un fichier `.py` contient des instructions Python. Un `.ipynb` est un carnet formé de cellules de texte et de code. |
| §, §§ et rév. | § 4.1 renvoie à la section 4.1 du manuel. §§ 5.1–5.2 désigne plusieurs sections. « rév. 2 » est la révision 2 d’une fiche produit. |

### Lire les mesures et leurs unités

| Écriture | Comment la lire ou la convertir |
|---|---|
| m, cm, mm, µm | Mètre, centimètre, millimètre, micromètre. 1 m = 100 cm = 1 000 mm. 1 mm = 1 000 µm. La lettre grecque µ signifie un millionième de l’unité. |
| cm², m², g/m² | Un carré de 1 cm de côté a une aire de 1 cm². Un mètre carré contient 10 000 cm². Le grammage en grammes par mètre carré vaut la masse en g divisée par l’aire en m². |
| g, kg, L, mL | Gramme et kilogramme pour une masse, litre et millilitre pour un volume. 1 kg = 1 000 g et 1 L = 1 000 mL. |
| L/kg, kg/100 kg | La barre se lit « par ». À 42 L/kg, un lot de 2 kg utilise 84 L. Une fiche à 12 kg/100 kg indique 12 kg de polyester vierge pour 100 kg de produit. |
| h, min, s, µs | Heure, minute, seconde, microseconde. 1 h = 60 min, 1 min = 60 s et 1 s = 1 000 000 µs. « µs par appel » mesure la durée moyenne d’une exécution. |
| °C, Ω, ± | °C se lit « degré Celsius ». Ω (oméga) note l’ohm, unité de résistance électrique. Une tolérance écrite « 10 ± 2 unités du banc » accepte ici les lectures comprises entre 8 et 12, bornes incluses. |

### Comparer, calculer, expliquer une mesure d’erreur

| Signe ou nom | Lecture | Exemple à refaire |
|---|---|---|
| =, ≠, ≈ | Sur papier : égal, différent, approximativement égal. | 1/4 = 0,25. En arrondissant à trois décimales, 2/34 ≈ 0,059. |
| <, >, ≤, ≥ | Plus petit, plus grand, inférieur ou égal, supérieur ou égal. Le petit trait autorise l’égalité. | 300 ≥ 300 est vrai. 300 > 300 est faux. |
| [g, d[ et [g, d] | g désigne ici la position gauche, d la droite. Dans [g, d[, d est exclu. Dans [g, d], les deux extrémités sont incluses. | Pour des indices entiers, [2, 5[ contient 2, 3 et 4. [2, 5] contient aussi 5. |
| +, −, ×, /, ( ) | Addition, soustraction, multiplication, division. Calculez d’abord ce qui est entre parenthèses. | (110 − 100) / 100 = 0,10. C’est une variation de 10 %. |
| %, point de pourcentage | % signifie « pour cent ». Un point de pourcentage mesure l’écart entre deux pourcentages. | Passer de 25 % à 50 % représente 25 points de plus. |
| Δ et valeur absolue | Δ (delta) désigne une différence dont il faut préciser l’ordre. La valeur absolue garde la grandeur de l’écart. | Δ = observé − prévu donne −2 pour 18 observés et 20 prévus. La grandeur de cet écart est 2, soit `abs(18 - 20)`. |
| ², √ et distance au carré | Le carré multiplie un nombre par lui-même. La racine carrée de 9 est le nombre positif dont le carré vaut 9. | Sur deux axes, les écarts 2 et 1 donnent une distance au carré de 2² + 1² = 5. La distance vaut √5. |
| MAE | *Mean absolute error*, moyenne des erreurs absolues. Additionnez leurs grandeurs, puis divisez par le nombre de prévisions évaluées. | Pour deux erreurs de 0 et 4 pièces, MAE = (0 + 4) / 2 = 2 pièces. |
| RMSE | *Root mean squared error*, racine de la moyenne des erreurs au carré. Le carré donne davantage de poids aux grandes erreurs. | Avec les mêmes erreurs, RMSE = √((0² + 4²) / 2) = √8 ≈ 2,83 pièces. |

### Lire les structures et les instructions de Python

| Écriture | Ce que Python en fait | Un exemple du cours |
|---|---|---|
| `=`, `==`, `!=` | `=` affecte une valeur. Les deux autres testent l’égalité et la différence. | `stock = 10` fixe le stock. `stock == 10` donne `True`, « vrai ». `stock != 10` donne `False`, « faux ». |
| `<`, `>`, `<=`, `>=` | Comparaisons strictes et comparaisons incluant l’égalité. | `10 <= largeur <= 12` demande si la largeur est comprise entre 10 et 12, bornes comprises. |
| `+`, `-`, `*`, `/`, `//`, `%`, `**` | Addition, soustraction, multiplication, division, division arrondie vers le bas, reste, puissance. | `5 / 2` vaut 2.5. `5 // 2` vaut 2 et `5 % 2` vaut 1. `3 ** 2` vaut 9. |
| `+=`, `-=` et ← | Mettre à jour la valeur conservée. Dans le pseudo-code, la flèche pointe vers le nom dont la valeur change. | Pour un compteur entier, `total += 1` est l’écriture courte de `total = total + 1`. |
| `[ ]` et indices | Les crochets délimitent une liste ou sélectionnent un élément. Les indices commencent à zéro. | Si `x = [18, 20, 22]`, `x[1]` vaut 20 et `x[-1]` vaut 22. `len(x)` compte 3 éléments. |
| `x[g:d]`, `x[:i]`, `x[-k:]` | Une tranche commence au premier indice indiqué et s’arrête avant le dernier. Une borne omise désigne le début ou la fin. | Avec la même liste, `x[0:2]` contient 18 et 20. `x[-2:]` contient 20 et 22. |
| `( )`, virgule, `{ }` | Les parenthèses servent au calcul et aux appels de fonctions. La virgule sépare des éléments. Les accolades servent notamment aux ensembles et aux dictionnaires. | `(320, "R03")` est un couple. `{"R03": 320}` relie une clé à une valeur. `{"R03", "R04"}` est un ensemble de deux codes. |
| `and`, `or`, `not`, `in` | Les trois premiers signifient ET, OU (l’un ou l’autre ou les deux), NON. `in` peut tester l’appartenance. | `"R03" in {"R03", "R04"}` est vrai. `True and False` est faux. |
| `None`, `is None`, `[]` | `None` représente une absence prévue par le contrat. `is None` la vérifie. `[]` est une liste vide. | Un stock vide peut être une entrée valide. « Aucun rouleau suffisant » peut être le résultat `None`. Une lecture mesurée à 0 garde sa valeur numérique. |
| `if`, `elif`, `else`, `for`, `while` | Tester une condition, essayer une autre condition, exécuter le cas restant, parcourir des éléments ou répéter tant qu’une condition est vraie. Les deux-points et le retrait des lignes délimitent un bloc. | `for i in range(3):` fait prendre à i les valeurs 0, 1 et 2. Le code placé en retrait s’exécute pour chacune. |
| `def`, `return`, `assert`, `raise` | Définir une fonction, rendre sa réponse, vérifier une attente, signaler une erreur. | `assert 5 // 2 == 2` vérifie le milieu calculé. `raise ValueError(...)` signale une entrée hors du contrat ; les points remplacent ici le message à préciser. |

### Lire les graphes et le coût d’une recherche

| Notation | Sens dans l’exercice |
|---|---|
| A → B | Dans un graphe, la flèche autorise un transfert de A vers B. Vérifiez séparément s’il existe un trajet de retour. Dans une trace « avant → après », la même flèche indique la succession de deux états. |
| ∞ | L’infini désigne ici l’absence de trajet connu. La diagonale du tableau vaut 0 heure car l’origine et la destination sont le même site. En Python, `float("inf")` représente l’infini positif. |
| O(n) | La lettre O indique une borne sur la croissance du travail quand la taille n augmente. Un parcours séquentiel sur n fiches en lit au plus n. Les opérations comptées ici sont les lectures de fiches. |
| O(log n) | « log », le logarithme, compte à un facteur constant près les divisions successives par deux. Une zone de 16 références se réduit de 16 à 8, 4, 2 puis 1 en quatre divisions. Le dernier élément peut encore devoir être vérifié. |

### Lire le jeu du jersey et les coûts de calcul

| Notation | Lecture et usage |
|---|---|
| x, y, T01, V01 | x est le retrait rapide mesuré en pour cent. y est l’étiquette de l’essai complet, 1 pour un défaut confirmé et 0 sinon. T01 désigne un lot servant à entraîner, V01 un lot tenu à part pour vérifier. |
| Seuil, paramètre | Le seuil est une valeur frontière. Dans la famille « si x ≥ seuil », on choisit sa valeur sur les lots T, puis elle reste fixe quand on vérifie les lots V. |
| O(1), O(n log n), O(n²) | O majuscule indique ici une borne de croissance. La première ne croît pas avec n, le nombre d’entrées. Le tri fusion combine environ n opérations par niveau et un nombre de niveaux qui croît comme log n. Les paires de n éléments peuvent demander un travail de l’ordre de n², « n au carré ». |
| n, d, k, q | Lire chaque lettre dans le contexte de la méthode. Pour les voisins, n compte typiquement les exemples, d les caractéristiques par exemple et k les voisins retenus. Pour tester q seuils sur n exemples, une vérification simple effectue q fois n comparaisons. |
| V, E, B, I | Dans un graphe V compte les sommets et E les liaisons. O(V + E) correspond au parcours sur listes de voisins. Pour un choix de pièces avec budget entier B, O(nB) correspond à n pièces et B + 1 capacités à traiter. I compte les tours ; O(Inkd) borne ici le coût de I tours d’affectation de n lots à k centres sur d mesures. Les lettres juxtaposées se multiplient. |
| Faux positif, faux négatif | Une alerte sans défaut à l’essai est un faux positif. Un défaut qu’aucune alerte n’a signalé est un faux négatif. Un défaut signalé mais bloqué dans la file demande encore une analyse de capacité. |

## Choisir un outil de données

Le TP se résout avec Python seul. Quand un atelier transmet plusieurs milliers de relevés, les bibliothèques peuvent reprendre les mêmes opérations. Une ligne doit toujours garder le même sens entre deux étapes. Dans cet exemple autonome, une ligne est un lot, « eau » est un nombre de litres par kg de tissu et « masse » est la masse produite en kg.

```python
import pandas as pd
import matplotlib.pyplot as plt

lots = pd.DataFrame({"lot": ["A", "B"], "eau": [40, 60],
                     "masse": [80, 20]})
litres = lots["eau"] * lots["masse"]
print(litres.sum() / lots["masse"].sum())
ax = lots.plot.bar(x="lot", y="eau", legend=False)
ax.set_ylabel("Eau (L/kg de tissu)")
plt.tight_layout()
plt.show()
```

**Calcul à vérifier.** Les deux lots ont utilisé 3 200 et 1 200 litres. Les 100 kg produits ont donc utilisé 44 L/kg. La moyenne simple, 50 L/kg, donne le même poids au petit et au grand lot ; elle répond à la question « quelle est la moyenne des deux lots ? ». Pour une comparaison de procédés, préciser le produit, le périmètre et les masses observées. Dans NumPy, un tableau représente ces nombres en colonnes ou en lignes. Dans pandas, des noms de colonnes désignent les grandeurs. Matplotlib sert à mettre ces valeurs en graphique. Dans scikit-learn, `fit` apprend avec les données fournies et `predict` applique ce qui a été appris. Conserver à part ce qui servira à évaluer.

## Quatre idées à essayer après les séances

**Un tri garde-t-il l'ordre d'arrivée ?** Trois commandes entrent dans l'ordre B, C, A avec les priorités 2, 1, 2. Un tri par priorité croissante qui est *stable* donne C, B, A. La priorité 1 passe devant. B a précédé A dans le groupe de priorité 2. Changer la clé de tri pour ajouter la référence ferait passer A avant B. Décider quelle règle l'atelier veut appliquer avant de trier.

**Une règle récursive pour un motif de tissage.** Un rapport d'armure est un petit motif que l'on répète. Pour découper mentalement un motif de huit fils en deux moitiés jusqu'aux fils isolés, dessiner les tailles 8, 4, 2, 1 sur une branche. L'appel sur une seule case s'arrête. Les appels sur des moitiés strictement plus petites garantissent qu'on atteint ce cas. Le dessin complet a huit feuilles et sept divisions ; la profondeur d'une branche seule ne compte pas tout le travail.

**Qu'est-ce que le programme vérifie ?** Une proposition d'assortiment occupe 3 + 3 = 6 m et rapporte 5 + 5 = 10 points. On vérifie facilement que cette solution respecte un budget de 6 m. Pour affirmer que 10 est le meilleur score possible, il faut en plus écarter chaque meilleure solution éventuelle. Dans le cas « Laize », le tableau des sous-problèmes réalise ce travail pour la petite collection proposée.

**Une recommandation modifie ce que l'on observe.** Une boutique place la veste A en vitrine 8 jours et réalise 4 ventes ; la veste B est exposée 2 jours et se vend 2 fois. A a le total le plus élevé, B le taux par jour le plus élevé. Si B n'a été exposée que le samedi, les jours ne sont pas comparables. Avant de modifier toute la collection, alterner les emplacements sur des jours comparables et noter fréquentation, stock et ruptures.

## Reconstituer une décision

À la fin d'un TP, une autre personne doit pouvoir reprendre la feuille suivante.

| Information à conserver | Exemple de réponse attendue |
|---|---|
| Question et unité | Combien de pièces commander pour une semaine ? |
| Entrées connues au moment du choix | Ventes arrêtées à la fin de la semaine 8, stock vérifié |
| Règle et contrainte | Dernière valeur, réserve annoncée, commande en colis entiers |
| Comparaison | Rejouer la même date avec une moyenne mobile et le même stock |
| Cas qui ferait réviser | Rupture en rayon ayant limité les ventes observées |
| Action et responsable | Quantité proposée au responsable approvisionnement ; confirmation consignée |

## Référence du manuel soumis

Tran, K. P. (2026). *Algorithmic Thinking in the Age of Generative AI: From Real-World Problems to Responsible Computational Solutions*. University textbook, December 2026.

Cette référence reprend la forme donnée par l’auteur à la page de titre intérieure du manuscrit. Les exemples de la capsule Indigo sont des adaptations pédagogiques pour l’ENSAIT. Pour refaire un raisonnement, retrouvez la section numérotée, puis reprenez vos propres données de coupe ou d’expédition. Le [compagnon du manuel](https://kimphuctran.github.io/algorithmic-thinking/) donne accès aux exemples et aux carnets associés.

| Lorsque vous reprenez le dossier du TD | Passage à ouvrir | Question à vous poser sur le cas Indigo |
|---|---|---|
| Choix du rouleau | § 3.6, *What must a solution promise?* et § 3.8, *How can we check the result?* | Quelle condition prouve qu’un bon de coupe peut être exécuté ? |
| Index des longueurs | § 4.1, *When can a search skip half the work?* | Quelles longueurs puis-je écarter sans perdre la première pièce suffisante ? |
| Coût de la recherche | §§ 5.1–5.2, correction et choix de l’opération à compter | Compte-t-on les fiches consultées ou les centimètres de tissu ? |
| Prévision des ventes | § 9.2, *A wrong thermometer and a forecast from the future* | La vente que j’utilise était-elle déjà connue ? |
| File de colis à 14 h | §§ 10.1 et 10.3, score, alerte et capacité | Combien de défauts restent derrière la dernière place disponible ? |
| Transmission à l’atelier | § 11.2, *What can the person do with the explanation?*, et §§ 12.1, 12.10 | Quelle fiche ou quelle personne permet de confirmer une consigne en attente ? |
