# Premiers pas · Du geste de laboratoire à l’algorithme

Une collègue doit prendre votre place à la réception des éprouvettes. Vous lui laissez un pied à coulisse, un tableau de mesures et cette phrase sur un papier : « Garder les éprouvettes à la bonne largeur. » Elle examine une pièce qui mesure exactement 12 mm. La garde-t-elle ? Et une pièce dont la largeur n’est pas encore inscrite ? Pour pouvoir lui passer le travail, il faut régler ces deux questions. C’est déjà faire de l’algorithmique.

Dans ces pages, vous pouvez commencer avec un crayon, sans ordinateur. Le premier objectif est de donner à une autre personne une méthode qu’elle pourra exécuter. Le deuxième est de trouver comment vérifier le résultat. Python entre en jeu lorsqu’on souhaite faire exécuter cette méthode par une machine, la répéter sur davantage de lignes et comparer les résultats.

Pendant la séance, prenez d’abord le temps d’effectuer les petits calculs et les traces à la main. Les paragraphes qui étudient une autre matière, un plus grand catalogue ou une variante de la règle peuvent être repris ensuite en autonomie. Les quatre CM restent d’une heure chacun. Pour choisir un exercice à refaire, identifiez l’étape à laquelle vous hésitez : lire la consigne, nommer les données, répéter les gestes ou vérifier le résultat.

## Une règle, trois métiers du textile

En conception de matériaux textiles, choisir l’armure d’un échantillon demande d’indiquer à quel croisement le fil de chaîne passe au-dessus du fil de trame. En textile porté instrumenté (*wearable*), décider si un relevé de capteur est exploitable demande de connaître son unité et les conditions du test. En gestion de la chaîne logistique (*supply chain management*, SCM), réserver un rouleau demande de savoir si le stock disponible couvre la coupe. Dans ces trois situations, la consigne doit devenir assez précise pour que deux personnes, devant les mêmes données, retrouvent le même résultat. Les notions de logique et les petits calculs des pages suivantes se construisent à partir de ces décisions d’ingénierie textile.

Dans le premier atelier, les éprouvettes sont des bandelettes de tissu destinées à l’assemblage d’un prototype. Les nombres et tolérances sont ceux de cet exercice. Pour refaire le calcul en ligne, ouvrez le [laboratoire de logique](https://kimphuctran.github.io/algorithmic-thinking/ensait/labo/logique.html). Dans le dossier hors ligne, sa page se trouve dans `labo/logique.html`.

## Lire une consigne comme un problème

Pour notre petit laboratoire fictif, le cahier de réception dit : « Conserver pour l’essai les éprouvettes de largeur comprise entre 10 mm et 12 mm, bornes incluses, dont la fiche est validée. » Ici, « incluses » signifie qu’une pièce à 10 mm ou à 12 mm satisfait la condition de largeur. La décision porte sur **une** éprouvette à la fois. Chaque fiche porte un identifiant unique. La mesure est fournie en millimètres, ou bien elle manque. La case de validation porte « oui » ou « non ».

Le laboratoire a prévu quatre réponses. Si aucune largeur n’est inscrite, la réponse est « à mesurer ». Une largeur mesurée hors de l’intervalle conduit à « écarter » pour cet essai. Si la largeur convient et que la fiche reste à valider, la réponse est « attendre ». Une pièce à la bonne largeur avec sa fiche validée peut recevoir « accepter ». Ces réponses indiquent quatre gestes différents. Il est notamment utile de savoir qu’une pièce attend seulement sa validation avant qu’on puisse décider de l’employer.

| Éprouvette | Largeur mesurée (mm) | Fiche validée | Réponse à prévoir sur papier |
|---|---:|---|---|
| A3 | 10 | oui | … |
| B2 | 12 | oui | … |
| C7 | 11 | non | … |
| D1 | 12,5 | oui | … |
| E4 | absente | oui | … |

Posez un doigt sur la ligne B2. Le nombre 12 n’apparaît à aucun moment dans le nom B2. Un identifiant sert à retrouver une pièce. Une mesure peut être ordonnée, comparée et convertie. La différence devient visible si deux pièces ont la même largeur : elles gardent deux références, et il faudra peut-être les contrôler toutes les deux.

## Partir d’une phrase que l’on peut déclarer vraie ou fausse

Pour B2, la phrase « la largeur atteint au moins 10 mm » est vraie. La phrase « elle ne dépasse pas 12 mm » est vraie également. Pour D1, la première est vraie et la seconde est fausse. Une telle phrase, appliquée à une fiche déterminée, s’appelle une **proposition**. Une question plus générale comme « cette largeur appartient-elle à l’intervalle ? » est un **prédicat** : il lui faut une valeur pour recevoir une réponse.

Dans la table, la lettre P résume « la largeur convient » et Q résume « la fiche est validée ». On peut joindre deux propositions. « P ET Q » exige qu’elles soient vraies toutes les deux. « P OU Q » accepte aussi le cas où les deux sont vraies : c’est le *ou inclusif*. « NON P » inverse la réponse à P. Deux questions fermées admettent quatre combinaisons. La **table de vérité** les donne toutes.

| P : la largeur convient | Q : la fiche est validée | P ET Q | P OU Q | NON P |
|---|---|---|---|---|
| Faux | Faux | Faux | Faux | Vrai |
| Faux | Vrai | Faux | Vrai | Vrai |
| Vrai | Faux | Faux | Vrai | Faux |
| Vrai | Vrai | Vrai | Vrai | Faux |

Sur C7, la largeur convient mais la fiche n’est pas validée. La troisième ligne de la table donne donc « faux » pour l’autorisation. Sur E4, la mesure manque. On ne peut même pas répondre à la question sur la largeur. L’algorithme traite ce cas **avant** d’appliquer la table. Le zéro, lui, serait un nombre mesuré situé hors de l’intervalle. Remplacer une case vide par zéro déclencherait une autre action.

## Écrire les instructions dans l’ordre

Avant d’écrire un programme, on peut employer quelques verbes ordinaires et mettre en retrait les instructions qui dépendent d’un choix. Cette écriture s’appelle le **pseudo-code**. Elle n’exige aucun logiciel. Lisez-la à voix haute à une autre personne. Demandez-lui d’appliquer chaque ligne avec E4, puis avec B2.

```text
Recevoir une largeur en mm et l'état de validation d'une fiche.
SI la largeur est absente
    RENDRE « à mesurer ».
SI la largeur est inférieure à 10 OU supérieure à 12
    RENDRE « écarter ».
SI la fiche est non validée
    RENDRE « attendre ».
RENDRE « accepter ».
```

« Rendre » signifie livrer le résultat et terminer le traitement de cette éprouvette. Sur E4, on termine dès la première condition. Sur B2, la première condition est fausse. La seconde est fausse également car 12 appartient encore à l’intervalle. La fiche est validée, donc la troisième condition est fausse. On va jusqu’à la dernière instruction et on rend « accepter ». C7 a une bonne largeur mais sa fiche attend une validation. On s’arrête à la troisième condition avec « attendre ». Cette succession est appelée un **branchement**. La suite ordonnée de plusieurs instructions s’appelle une **séquence**. Pour faire subir cette séquence à chacune des cinq éprouvettes, on la répète : c’est une **boucle**.

## Écrire la même règle en Python

Dans le code, la virgule sépare les informations d’un appel et le point écrit la partie décimale d’un nombre. Ainsi `decision(12.5, True)` demande le résultat pour une largeur de 12,5 mm accompagnée d’une fiche validée. Les mots `True` et `False` représentent les deux valeurs logiques. La valeur spéciale `None` représente ici une mesure absente. La fiche de cet exemple peut seulement être validée ou non.

```python
def decision(largeur_mm, validee):
    if largeur_mm is None:
        return "à mesurer"
    if largeur_mm < 10 or largeur_mm > 12:
        return "écarter"
    if not validee:
        return "attendre"
    return "accepter"

assert decision(10, True) == "accepter"
assert decision(12, True) == "accepter"
assert decision(11, False) == "attendre"
assert decision(12.5, True) == "écarter"
assert decision(None, True) == "à mesurer"
```

La première ligne nomme la règle `decision` et ses deux entrées. Elle définit une **fonction**. L’entrée `largeur_mm` porte son unité dans son nom. Les deux-points annoncent un bloc ; les espaces à gauche de chaque ligne indiquent à quel bloc elle appartient. Le signe `<=` signifie « inférieur ou égal ». L’écriture `10 <= largeur_mm <= 12` demande simultanément si la largeur est assez grande et si elle reste sous la limite haute. La condition `largeur_mm < 10 or largeur_mm > 12` demande au contraire si l’une des limites a été dépassée. Aux bornes, cette condition est fausse. La dernière instruction est alignée avec les trois `if`. Elle appartient à la fonction et s’exécute quand les trois retours précédents n’ont pas eu lieu.

Une ligne qui commence par `assert` compare le résultat à une réponse attendue. Si l’affirmation est vraie, Python continue et peut rester silencieux. Pour voir une réponse à l’écran, écrire `print(decision(12, True))`. La réponse apparaît sous la cellule : `accepter`. Une fonction qui ne fait qu’afficher un texte ne fournit pas nécessairement cette valeur au programme suivant. Pour que la réponse puisse être réutilisée, la fonction ci-dessus la rend avec `return`.

## Trois calculs qui donnent du sens aux données

Une **unité** indique ce qu’une valeur compte. La largeur 0,011 m correspond à 11 mm, car 1 m vaut 1 000 mm. Une largeur de 0,011 déjà exprimée en mm correspondrait à une toute autre pièce. Pour travailler avec la règle précédente, convertir toutes les largeurs en mm à l’entrée, puis comparer des millimètres avec des millimètres.

Une **proportion** rapporte un effectif à la population dont il provient. Dans le tableau, deux éprouvettes sont retenues sur les cinq présentées. La proportion est 2/5, soit 0,4 ; multiplier par 100 donne 40 %. Sur les quatre pièces *déjà mesurées*, la proportion retenue est 2/4, soit 50 %. Les deux calculs sont justes. Inscrire le dénominateur sur la feuille empêche de donner un même sens à leurs résultats.

La **moyenne** répartit un total à parts égales. Deux éprouvettes ont des largeurs de 10 et 12 mm. Leur total est 22 mm. Si l’on partage ce total en deux, on obtient une largeur moyenne de 11 mm. Cet exemple ne prouve pas qu’une éprouvette mesurait 11 mm. Les deux largeurs 8 et 14 mm ont même 11 mm de moyenne alors que les deux pièces seraient écartées. Si le cahier impose une limite **à chaque pièce**, il faut tester les observations individuelles.

## S’installer et vérifier son premier essai

Dans les TP, un carnet contient des textes et des cellules de code. Ouvrez une copie du carnet étudiant. Exécutez d’abord la cellule qui définit la fonction. Dans une cellule suivante, saisissez `print(decision(10, True))` après avoir copié la définition ci-dessus. Essayez ensuite une valeur à la fois. Un nom inconnu peut simplement indiquer que la cellule qui le définit n’a pas encore été exécutée. Une erreur de retrait demande de regarder les espaces à gauche des lignes. Après une modification, réexécutez la définition, puis l’appel. Pour vérifier ce qu’une autre personne recevra, redémarrez le noyau du carnet et exécutez toutes les cellules dans leur ordre.

Sur papier, essayez trois modifications. Répondez avant d’ouvrir le corrigé.

1. Un instrument rend 0,011 m avec une fiche validée. Quelle conversion écrire sur la feuille de réception ? Quelle décision obtient-on si l’on oublie la conversion ?
2. Un programme utilise « largeur supérieure à 10 et inférieure à 12 ». Quelle est la plus petite modification d’une ligne existante qui révélerait sa faute ? Faut-il en tester d’autres ?
3. Pour chaque largeur mesurée d’une nouvelle série, une collègue veut enregistrer le nombre de pièces retenues. Elle repart de zéro à chaque fiche. Que se passe-t-il et à quel moment faut-il effectivement partir de zéro ?

## Corrigé de la prise en main

1. Multiplier 0,011 par 1 000 donne 11 mm. Avec une fiche validée, on retient l’éprouvette. L’appel `decision(0.011, True)` traite la valeur reçue comme des millimètres et renvoie « écarter ». L’unité doit être fixée avant d’arriver à la comparaison. Garder la lecture initiale et son unité aide à retrouver la cause d’une erreur de conversion.
2. A3 et B2 sont déjà des essais de frontière. Le programme aux inégalités strictes écarte 10 et 12, tandis que le cahier demande de les retenir. Examiner les deux bornes a un intérêt : une erreur peut ne toucher que la borne du haut. Une valeur intérieure, par exemple 11 avec une fiche validée, peut passer dans les deux programmes et cacher la faute.
3. En remettant le compteur à zéro à chaque passage, on n’observe que le résultat de la dernière fiche : 1 si elle a été retenue, 0 sinon. Initialiser le compteur *avant* la boucle, puis ajouter 1 à chaque réponse « accepter ». Sur A3 à E4, on doit voir successivement 1, 2, 2, 2 et 2. Le compteur final est bien 2. Cette suite de valeurs est la **trace d’exécution**. On s’en servira pour retrouver une erreur dans un calcul plus long.
