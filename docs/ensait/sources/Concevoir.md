# Du nuancier au banc de contrôle : choisir et construire un algorithme

Un rouleau de jersey quitte l’atelier de finition. Quel contrôle lui réserver avant de couper 300 pièces ? Pour répondre, il faut une mesure disponible maintenant, une action possible et un moyen de savoir plus tard si cette action était justifiée. Cette question guidera deux séquences du cours magistral de 4 h. La première (45 min) met plusieurs méthodes à l’épreuve sur des objets que l’on peut déplacer à la main. La suivante (40 min) construit deux réponses à la même décision de qualité. Les nombres sont ceux d’un exercice pédagogique.

## De la demande à une méthode

À la matériauthèque, on peut chercher la référence 147, ranger tout le nuancier ou décider quelles références emporter au salon. Une recherche rend une position ou « absent ». Un tri rend toutes les fiches dans un ordre défini. Une sélection rend une partie des fiches respectant un budget. Écrire la sortie attendue évite, par exemple, de trier tout un carton pour savoir si une seule référence s’y trouve.

**Chercher à la main.** Les huit références d’un rayon sont 104, 108, 115, 126, 133, 147, 152 et 168, dans cet ordre. Une recherche *séquentielle* lit une fiche après l’autre. Elle atteint 147 à la sixième lecture. Sa position en Python est 5 car la première position, appelée *indice*, vaut 0. Si 148 est absente, un parcours séquentiel sans exploiter l’ordre lira les huit fiches.

Une recherche *dichotomique* utilise une propriété du rayon : il est déjà trié. Entre les indices 0 et 7, on lit celui du milieu en arrondissant vers le bas, soit 3. La fiche porte 126. Comme 147 est plus grand, les indices 0 à 3 peuvent être écartés. Le milieu des indices 4 à 7 vaut 5. On y trouve 147 à la deuxième lecture. Une référence introuvable produit l’état « absent » quand la zone à vérifier est vide. En mélangeant les fiches, on perd le droit d’écarter toute une moitié après une lecture. Il faut aussi pouvoir accéder directement à la case du milieu pour obtenir le gain attendu.

**Ranger les fiches.** Écrivez séparément 147, 104, 126 et 108 sur quatre cartes. Pour le *tri par insertion*, commencez par 147, glissez 104 devant, puis insérez 126 entre les deux. Enfin, 108 se place après 104. À chaque étape, le paquet constitué est trié. Pour le *tri par fusion*, partagez les quatre cartes en deux paires. Triez les paires et réunissez les deux paquets en prenant toujours la plus petite carte visible. Les deux méthodes donnent 104, 108, 126, 147. À références égales, garder l’ordre d’arrivée des fiches définit un tri *stable*. En fusion, choisir d’abord la carte du paquet de gauche en cas d’égalité permet de le conserver si les deux demi-paquets sont eux-mêmes triés de manière stable.

### Compter le travail et la mémoire

La taille d’entrée, écrite *n*, est ici le nombre de fiches. On fixe d’abord l’action élémentaire que l’on compte, par exemple lire une case ou comparer deux références. La notation *O(…)* indique une borne de croissance quand la taille augmente. Elle ignore les constantes et les petites différences fixes. Le *pire cas* décrit l’entrée qui fait travailler la méthode le plus pour une taille donnée.

| Forme | Si l’on passe de 8 à 16 fiches | Méthode et condition |
|---|---|---|
| O(1), coût constant | Une consultation par indice dans les deux cas | Lecture directe d’une case dans un tableau |
| O(log n), coût logarithmique | Passer de 8 à 1 par divisions par deux prend 3 divisions, de 16 à 1 en prend 4 | Recherche dichotomique sur tableau trié. Il reste éventuellement une dernière fiche à vérifier. |
| O(n), coût linéaire | Un parcours complet lit 8 puis 16 fiches | Recherche séquentielle lorsque la référence est absente |
| O(n log n) | Pour le tri par fusion de tailles 8 et 16, les fiches traversent 3 puis 4 niveaux de fusion | À chaque niveau, un travail proportionnel au nombre de fiches suffit. La version usuelle sur tableau utilise un tampon de taille O(n). |
| O(n²), coût quadratique | Les paires distinctes passent de 8 × 7 / 2 = 28 à 16 × 15 / 2 = 120 | Dans l’ordre inverse, une insertion de chaque nouvelle carte tout à gauche déplace toutes les cartes précédentes. |

*log₂ n* se lit « logarithme en base deux de n ». Pour une puissance de deux, c’est le nombre de divisions par deux pour atteindre 1. Trier un rayon rarement consulté demande du travail initial. Une liste triée une seule fois puis interrogée cent fois répartit cette préparation sur cent recherches. Le temps en secondes dépend aussi de la machine, du type de données et de leur disposition en mémoire.

### Suivre des connexions et choisir un trajet

Dans un *graphe*, un *sommet* représente un poste et une *arête* une liaison. Une flèche précise quel déplacement est autorisé. Dessinez Réception vers Maille et vers Finition, Maille vers Contrôle, Finition vers Presse et Presse vers Contrôle. En partant de Réception, quel ordre de visite obtient-on si l’on considère Maille avant Finition ?

- Le parcours en largeur, *BFS* (*breadth-first search*), place les voisins dans une file où le premier arrivé sort le premier. Un ordre possible est Réception, Maille, Finition, Contrôle, Presse. La première arrivée au Contrôle utilise deux passages. BFS minimise leur nombre quand tous les passages comptent pareil.
- Le parcours en profondeur, *DFS* (*depth-first search*), suit une branche avant de revenir au dernier embranchement. On peut visiter Réception, Maille, Contrôle, Finition, Presse. Il sert par exemple à explorer tous les postes accessibles. Marquer chaque poste déjà découvert évite de tourner en boucle s’il existe des retours.

Si le graphe est représenté par une liste des voisins de chaque poste, ces parcours demandent O(V + E) pour visiter le graphe entier. *V* compte les sommets et *E* les liaisons. Une arête inspectée ne prend pas autant de temps que le transport qu’elle représente.

**Un trajet en minutes.** Sur un autre plan, Réception mène directement à Contrôle en 8 min, ou à Réserve en 2 min. Réserve mène à Contrôle en 3 min. L’algorithme de *Dijkstra* minimise la somme de durées fixes, positives ou nulles. Écrivez 0 au départ et ∞ (infini, ici « aucun trajet connu ») ailleurs. Après la visite de Réception, les meilleures durées connues sont 2 pour Réserve et 8 pour Contrôle. Choisissez le poste encore ouvert dont le temps connu est le plus petit : Réserve. Le passage par ce poste donne 2 + 3 = 5, plus court que 8. Mémorisez « Réserve » comme poste précédent de Contrôle pour pouvoir reconstituer le trajet. Le trajet direct reste le meilleur pour le *nombre de passages*. Une carte comportant des coûts négatifs ferait perdre à Dijkstra sa garantie habituelle.

### Composer une capsule dans 6 m

Une veste A consomme 4 m et vaut 7 points de présentation. Une jupe B et un gilet C consomment chacun 3 m et valent chacun 5 points. On peut retenir chaque pièce au plus une fois. La règle *gloutonne* « prendre d’abord la pièce la mieux notée qui tient encore » prend A. Il reste 2 m, trop peu pour B ou C. B et C ensemble donnent pourtant 10 points. Un bon choix local peut fermer une meilleure combinaison.

La *programmation dynamique* garde la meilleure valeur obtenue pour chaque petit problème. Une case se lit « score maximal avec les pièces déjà disponibles et un budget d’au plus tant de mètres ». On commence avec zéro point partout. À chaque pièce, on compare deux choix : la laisser (reprendre la case précédente au même budget) ou la prendre si elle tient (ajouter ses points à la case précédente du budget restant). Lire la **ligne précédente** empêche d’utiliser deux fois la même pièce.

| Pièces disponibles | 0 m | 1 m | 2 m | 3 m | 4 m | 5 m | 6 m |
|---|---|---|---|---|---|---|---|
| Aucune | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A | 0 | 0 | 0 | 0 | 7 | 7 | 7 |
| A et B | 0 | 0 | 0 | 5 | 7 | 7 | 7 |
| A, B et C | 0 | 0 | 0 | 5 | 7 | 7 | 10 |

**Vérification.** En bas à droite, laisser C donne 7 points. Prendre C laisse 3 m pour A et B, dont le meilleur score à ce budget vaut 5. Ajouter les 5 points de C donne 10. Pour *n* pièces et un budget entier *B*, le tableau a (n + 1) × (B + 1) cases. On compte O(nB) opérations si chaque case coûte un travail constant. Passer de 6 unités d’un mètre à 600 unités d’un centimètre augmente le nombre de cases, même si la longueur physique reste identique.

## Quand le comportement dépend d’exemples

Une *variable d’entrée* ou *caractéristique*, souvent écrite *x*, est une information disponible au moment de décider. Une *étiquette*, souvent écrite *y*, est la réponse observée par un moyen indépendant. L’apprentissage *supervisé* dispose de telles réponses pendant l’ajustement. L’apprentissage *non supervisé* cherche une structure dans les entrées sans disposer des réponses recherchées. Les réglages numériques appris, tels qu’un seuil ou les coefficients d’une droite, sont des *paramètres*. L’*inférence* applique les réglages figés à une nouvelle observation.

| Famille | Entrée d’apprentissage et sortie sur une nouvelle fiche | Quel calcul ou contrôle prévoir ? |
|---|---|---|
| Régression | Avec composition, grammage et retraits mesurés après essai, apprendre à estimer un retrait final en %. | Une droite ajuste par exemple une pente et une constante à partir d’exemples renseignés. Mesurer l’écart entre estimation et observation dans l’unité prévue. |
| Arbre de classification | Avec des fiches dont le statut de qualité est connu, apprendre des questions successives, puis rendre une classe telle que « revoir ». | Chaque nœud interne pose une question. Une feuille donne la décision. Le nombre de tests pour une fiche dépend de la profondeur atteinte. |
| *k* plus proches voisins (kNN) | Mémoriser des références avec leurs familles connues. Pour une nouvelle fiche, les *k* références les plus proches votent pour une classe. | *k* est le nombre de voisins retenus. En recherche exhaustive, une fiche nouvelle est comparée à chaque référence. Choisir les unités, la notion de distance et le départage des votes avant le test. |
| *k*-moyennes (k-means) | À partir de fiches sans famille fournie, former *k* groupes et calculer un centre par groupe. | Alterner « affecter au centre le plus proche » et « refaire les moyennes ». Avec 600 fiches, 2 centres et 2 variables, une affectation fait 1 200 calculs de distance, soit 2 400 écarts coordonnée par coordonnée. |
| Réseau de neurones | Des mesures ou pixels entrent dans des unités reliées. Un réseau entraîné peut rendre un score de défaut sur une image de maille. | Trois nombres d’entrée reliés chacun à deux unités demandent six produits entrée × poids, avant addition, biais et activation. L’entraînement ajuste les poids. Plusieurs couches successives donnent un réseau profond. |
| Transformer génératif | Le texte est découpé en jetons (mots ou fragments). Un modèle de langage apprend, par exemple, à prédire le jeton suivant à partir du texte précédent. | L’attention pondère les relations entre positions accessibles. Une attention complète sur 4 positions peut former une grille de 16 couples, sur 8 une grille de 64. La génération répète la prédiction de jeton. Vérifier toute consigne d’entretien dans la fiche validée du produit. |

**Lire les lettres d’une estimation de coût.** Si *n* compte les lots, *d* les mesures par lot, *k* les centres et *I* les tours de calcul (la lettre i majuscule), l’affectation aux centres demande O(nkd) par tour. Sur *I* tours, le calcul usuel des *k*-moyennes demande O(Inkd) lorsque chaque coordonnée se traite en temps constant. Ainsi, cinq tours sur 600 lots avec deux centres et deux mesures correspondent à 5 × 600 × 2 × 2 = 12 000 écarts pour les seules affectations. Pour les voisins, *k* change de sens : il indique combien de voisins participent au vote. La recherche exhaustive d’une fiche parmi *n* références lit *n* distances, chacune calculée à partir de *d* mesures. Il reste ensuite à sélectionner les voisins et à compter leurs votes.

**Vérifier sa compréhension.** Pour regrouper des recettes de teinture dont les familles sont inconnues, on peut essayer les *k*-moyennes. Les noms de famille restent ensuite à interpréter. Pour attribuer une famille dans un catalogue de recettes déjà étiquetées, un vote de voisins peut convenir. Une différence de prix en euros et une différence de consommation en millilitres n’ont pas spontanément la même importance dans une distance. Fixer la signification des écarts et apprendre une éventuelle mise à l’échelle uniquement sur l’ensemble de préparation.

## Un même banc de jersey, deux façons de choisir le seuil

**La décision.** Un retrait rapide de 3 % signifie qu’une éprouvette de 100 mm mesure 97 mm après l’essai court. En général, le retrait en % vaut 100 × (longueur initiale − longueur finale) / longueur initiale, pour une longueur initiale positive. L’équipe dispose du retrait rapide *x* d’une éprouvette de chaque lot. Elle décide « contrôle complet » (1) ou « passage ordinaire » (0). Plus tard, un essai indépendant indique si le lot présente réellement le défaut de stabilité étudié. Sa réponse *y* vaut 1 si le défaut est confirmé et 0 sinon. Un retrait rapide élevé peut donner une alerte alors que l’essai complet conclut que le lot est conforme.

**Le protocole.** Tous les prélèvements d’un même lot restent dans une seule partie. Les lots T01 à T06 servent à l’apprentissage. Cinq autres lots, V01 à V05, sont réservés au test final. On sépare les identifiants avant de choisir un seuil. Dans cet exercice, on dispose finalement d’un essai indépendant pour chacun des cinq lots réservés, y compris ceux passés en circuit ordinaire. Masquer ses résultats jusqu’après les prédictions. Si la même pièce ou un quasi-double apparaît des deux côtés, on risque de récompenser une reconnaissance de la pièce déjà vue.

### Apprendre un seuil à la main

La règle d’atelier, écrite à l’avance, demande un contrôle si *x* ≥ 4 %. Le symbole ≥ se lit « supérieur ou égal ». Le modèle proposé est un arbre à une question, « *x* ≥ seuil ? ». Le protocole autorise sept réglages entiers de 1 à 7 % inclus. Cette grille est fixée avant de regarder les résultats des lots réservés. On retient le seuil qui commet le moins d’erreurs sur T et, en cas d’égalité, le plus petit seuil. Le modèle apprend donc un paramètre dans une famille de sept règles. La règle d’atelier et le modèle rendent le même type de décision pour la même entrée.

| Lot d’apprentissage | T01 | T02 | T03 | T04 | T05 | T06 |
|---|---|---|---|---|---|---|
| Retrait rapide *x* (%) | 1 | 2 | 3 | 4 | 5 | 6 |
| Défaut confirmé *y* | 0 | 0 | 1 | 1 | 0 | 1 |

**Exercice.** Commencez avec le seuil 4. Écrivez les six décisions, une par lot, puis entourez les décisions qui diffèrent de *y*. Refaites la même chose pour 3, puis pour 5. Quel seuil la machine doit-elle garder après les sept essais ?

| Seuil candidat (%) | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Nombre d’erreurs sur T | 3 | 2 | 1 | 2 | 3 | 2 | 3 |

**Correction.** À 4 %, les décisions sont 0, 0, 0, 1, 1, 1. T03, réellement défectueux, est manqué, et T05, conforme, est signalé. À 3 %, on obtient 0, 0, 1, 1, 1, 1. Seul T05 reste mal classé. À 5 %, T03 et T04 sont manqués et T05 est signalé à tort. La plus petite valeur de la ligne des erreurs est 1. Elle correspond au seuil de 3 %. On le fige avant l’évaluation.

```python
lots_T = [(1, 0), (2, 0), (3, 1), (4, 1), (5, 0), (6, 1)]

def classe(retrait, seuil):
    return int(retrait >= seuil)

def erreurs(seuil):
    nombre = 0
    for retrait, reference in lots_T:
        if classe(retrait, seuil) != reference:
            nombre += 1
    return nombre

candidats = range(1, 8)
seuil_appris = min(candidats, key=erreurs)
print(seuil_appris, erreurs(seuil_appris))  # affiche 3 puis 1
```

`>=` inclut la borne. `int` traduit ici `True` (vrai) en 1 et `False` (faux) en 0. `!=` signifie « différent de ». `+= 1` ajoute une unité au compteur existant. `range(1, 8)` énumère 1 à 7 en ordre croissant. `min(..., key=erreurs)` rend le premier seuil ayant le compte minimal, ce qui applique le départage annoncé. On compare ici sept seuils à six références, soit 42 comparaisons entre classe et référence. Avec *q* seuils candidats et *n* lots, ce balayage demande O(qn). Les deux lettres côte à côte se multiplient : pour q = 7 et n = 6, qn = 42. Une fois le seuil choisi, une seule fiche nécessite un unique test de seuil, O(1).

### Prédire, révéler la référence, puis examiner les désaccords

**Exercice.** Cachez les trois dernières colonnes et remplissez les deux colonnes de décisions. Révélez ensuite les références. Identifiez un lot où le seuil appris aide l’équipe et un autre où il crée du travail inutile.

| Lot réservé | Retrait rapide (%) | Règle d’atelier (4 %) | Modèle appris (3 %) | Référence indépendante |
|---|---|---|---|---|
| V01 | 1,5 | 0 | 0 | 0 |
| V02 | 3,2 | 0 | 1 | 1 |
| V03 | 3,5 | 0 | 1 | 0 |
| V04 | 4,2 | 1 | 1 | 0 |
| V05 | 5,1 | 1 | 1 | 1 |

**Correction.** V02 est un défaut récupéré. V03 est une alerte supplémentaire sur un lot conforme. V04 est une fausse alerte commune. Un vrai positif (VP) est un défaut signalé. Un faux positif (FP) est une alerte sur un lot conforme. Un faux négatif (FN) est un défaut manqué. Un vrai négatif (VN) est un lot conforme laissé en passage ordinaire.

| Résultat sur les mêmes cinq lots | Atelier | Seuil appris |
|---|---|---|
| VP, FP, FN, VN | 1, 1, 1, 2 | 2, 2, 0, 1 |
| Erreurs parmi les cinq lots | 2/5 | 2/5 |
| Précision, part des alertes qui sont de vrais défauts | 1 sur 2 | 2 sur 4 |
| Rappel, part des défauts qui ont été signalés | 1 sur 2 | 2 sur 2 |

La *précision* divise VP par le nombre total d’alertes. Le *rappel* divise VP par le nombre total de défauts confirmés. Un dénominateur nul rend le taux correspondant indéfini. Le seuil appris récupère les deux défauts en envoyant quatre lots au banc. Cinq lots fictifs permettent de vérifier ce calcul. Pour estimer les performances d’un atelier, il faudrait des lots représentatifs supplémentaires et conserver un autre ensemble indépendant si l’on modifie les règles après cet exercice.

### Le banc ferme après trois contrôles

**Exercice.** L’équipe traite ses alertes par retrait rapide décroissant. À retrait égal elle garde l’ordre d’arrivée. Trois contrôles sont possibles avant la coupe. Qui attend ? Combien de défauts pourront réellement être contrôlés avant la fermeture ?

**Correction.** La règle de 4 % propose V05 et V04, tous deux contrôlés. Un seul des deux défauts confirmés, V05, a été détecté à temps. La règle apprise propose V05, V04, V03 puis V02. La quatrième place manque. Le défaut de V02 est bien **signalé** mais son essai est en attente. Un seul des deux défauts confirmés a également été contrôlé à temps. Le responsable doit pouvoir identifier le lot en attente et décider du report éventuel de la coupe.

**Choix de coût.** Si un défaut manqué vaut 3 points et une fausse alerte 1 point, le coût des décisions de signalement est de 1 × 3 + 1 × 1 = 4 points pour l’atelier et de 0 × 3 + 2 × 1 = 2 pour le seuil appris. Inversez les poids : on obtient 4 et 6 points. Ce calcul juge les signaux avant application de la limite de places. La planification tient son propre compte des contrôles aboutis. Les deux poids de coût et l’ordre de priorité doivent être discutés avec l’équipe chargée des essais.

**À remettre en fin de séquence.** En trois phrases, nommez l’information présente avant la coupe, une donnée qui arriverait trop tard pour prendre la décision, et un test à refaire sur un autre tissu. Exemple : le retrait rapide est déjà mesuré, le résultat de l’essai complet est encore inconnu, et un nouveau jersey élasthanne exige des lots distincts pour vérifier la méthode avec le seuil figé. Si la mesure rapide manque, la procédure doit spécifier qui la refait et ce qu’il advient du lot en attendant.

Le programme autonome `labo/python/cm_conception.py` livré dans l’archive reconstruit les sept scores, garde les références finales à part, affiche chaque décision et vérifie par des assertions le départage, les coûts et la file d’attente. Exécuter `python cm_conception.py` depuis le répertoire du script. C’est la même expérience sur papier et dans Python.

**Lecture du manuel.** Kim Phuc Tran, *Algorithmic Thinking in the Age of Generative AI – From Real-World Problems to Responsible Computational Solutions*, manuscrit soumis, décembre 2026. Pour la conception classique et le coût, voir chapitres 3 à 6, notamment §§ 3.6, 4.1–4.3, 4.8–4.10, 4.14 et 5.2–5.3. Pour les familles apprises, leur évaluation, la génération et le contrôle en situation, voir chapitres 9, 10, 12 et 14. Les jeux de jersey, le nuancier et les calculs présentés ici sont élaborés pour cette séance.
