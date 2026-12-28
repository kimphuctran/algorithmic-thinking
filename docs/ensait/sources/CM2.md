# CM2 · Trouver une laize et choisir les pièces d'une capsule

Durée en classe : 60 minutes. Recherche sur papier 12 min, programme et coût 13 min, trajets 8 min, choix de pièces 17 min, exercices et mise en commun 10 min. Manuel de Kim Phuc Tran, chapitres 4 et 5 ; ouverture sur les réseaux des chapitres 6 à 8.

Un patron exige une **laize**, c'est-à-dire une largeur utilisable, d'au moins 145 cm. Le magasin propose 90, 110, 130, 140, 150, 160 et 180 cm. On veut la plus petite largeur qui convienne. Un deuxième problème se posera à la styliste : avec une longueur limitée de tissu, quelles pièces retenir pour présenter sa capsule ? Ces deux décisions demandent chacune une justification différente.

## Poser le doigt sur une réponse, puis préciser ce qu’on cherche

Disposez les sept largeurs sur des cartes, dans l’ordre indiqué. Masquez le texte après « 145 cm » et demandez à votre voisin de vous donner *une* largeur convenable. Il peut montrer 160 cm et avoir suivi sa consigne. Si vous lui demandez *la plus petite* largeur convenable, il doit montrer 150. S’il doit annoncer *où* la prendre dans le catalogue, sa réponse sera la cinquième carte, d’indice 4 en Python. Valeur, position et objectif doivent figurer dans le contrat.

Voici une première méthode qui peut aussi se servir d’une liste non triée. On lit toutes les cartes et, à chaque largeur suffisante, on remplace la meilleure largeur gardée si celle qu’on vient de lire est plus petite. Sur les cartes 160, 130 et 150, pour un besoin de 145, les résultats provisoires sont 160, puis 160, puis 150. Renvoyer le premier tissu qui convient aurait rendu 160. Dans la suite, le magasin s’engage à fournir une liste déjà triée. Cette information permet une autre économie : on peut écarter des cartes sans les lire.

Une question analogue se pose en caractérisation de matériaux. Une armoire possède des calibres d’ouverture 63, 90, 125, 180 et 250 µm. Un micromètre (µm) est un millième de millimètre. Une ouverture de 250 µm mesure donc 0,25 mm. Pour trouver le plus petit calibre d’au moins 110 µm, les opérations logiques sont les mêmes. On teste un seuil, on exploite une liste ordonnée et on conserve la première valeur suffisante. Le passage de centimètres à micromètres change la lecture physique, tandis que le raisonnement sur les cartes se transfère.

## Lire dans l'ordre ou couper en deux

Avec un **parcours séquentiel**, on essaie les largeurs une à une. Il faut ici cinq comparaisons de largeur pour atteindre 150. Si la liste est classée par ordre croissant, on peut tester la largeur centrale. Quand celle-ci est trop petite, toutes les valeurs à sa gauche le sont aussi. C'est l'idée de la **recherche dichotomique**, mot qui signifie « couper en deux ».

En Python, les indices commencent à 0. On garde deux positions, `g` pour la gauche et `d` pour la droite. On note la zone restante [g, d[. La position g y entre et la position d en sort. Ainsi [0, 3[ contient les indices 0, 1 et 2. Les indices avant `g` sont connus pour être trop petits. Ceux à partir de `d` sont connus pour convenir. Au départ, `d` peut valoir la taille de la liste, même si aucun élément ne porte cet indice.

| Étape | g | d | Indice testé | Largeur lue | Nouvelles bornes |
|---|---:|---:|---:|---:|---|
| 1 | 0 | 7 | 3 | 140 cm | 4 et 7 |
| 2 | 4 | 7 | 5 | 160 cm | 4 et 5 |
| 3 | 4 | 5 | 4 | 150 cm | 4 et 4 |

La zone à explorer est vide. L'indice 4 est la frontière entre les valeurs trop petites et celles qui conviennent. La réponse est 150 cm. Notez le détail de la deuxième étape : 160 convient, mais il reste peut-être une largeur plus proche de 145 à sa gauche.

### Dessiner les bornes comme des séparateurs

Posez un marque-page avant la première carte : il sépare la zone que l’on sait trop petite de la zone à vérifier. Placez l’autre marque-page après la dernière carte : il sépare la zone à vérifier de celle que l’on sait suffisante. Les bornes sont des **positions de séparation**. La position 7, après sept cartes, est utile même si lire une huitième carte provoque une erreur. La boucle s’exécute tant qu’il reste au moins une carte entre les marque-pages.

Le milieu se calcule en additionnant les deux positions, puis en divisant par deux et en arrondissant vers le bas. Avec 0 et 7, on obtient 3,5, dont on garde la partie entière 3. Lire une largeur au milieu pose une seule question : cette largeur est-elle trop petite ? Si oui, on déplace la borne gauche **après** cette carte. Sinon, on déplace la borne droite à sa position. La séquence complète en pseudo-code tient sur une petite fiche.

```text
gauche ← 0 ; droite ← nombre de cartes
TANT QUE gauche est strictement avant droite
    milieu ← partie entière de (gauche + droite) / 2
    SI la carte du milieu est trop étroite
        gauche ← milieu + 1
    SINON
        droite ← milieu
SI gauche est après la dernière carte, rendre « aucune »
SINON rendre la position gauche
```

Le mot *tant que* appelle un test à chaque nouveau tour. Dans l’exemple avec deux cartes restant à examiner, enlever un seul caractère dans le programme suffit à empêcher l’arrêt : si l’on écrit `gauche = milieu` sur une carte insuffisante et que `milieu` vaut déjà `gauche`, aucune borne ne bouge. Une bonne question de débogage est donc « de combien la zone encore possible diminue-t-elle à ce tour ? ».

```python
def premiere_laize(largeurs, minimum):
    """Indice de la première largeur suffisante, ou None."""
    g, d = 0, len(largeurs)
    while g < d:
        milieu = (g + d) // 2
        if largeurs[milieu] < minimum:
            g = milieu + 1
        else:
            d = milieu
    return g if g < len(largeurs) else None

rayon = [90, 110, 130, 140, 150, 160, 180]
assert premiere_laize(rayon, 145) == 4
assert premiere_laize(rayon, 181) is None
```

Pourquoi s'arrête-t-on ? La distance `d - g` diminue à chaque tour, et elle ne peut pas devenir négative. Pourquoi le résultat est-il correct ? Le test préserve les deux affirmations sur les indices avant `g` et à partir de `d`. À la fin ces bornes se rejoignent. Le contrat suppose la liste déjà triée. Avec une liste vide, la fonction rend `None`, qui marque l'absence de réponse.

## Compter avant de chronométrer

Appelons **n** le nombre de largeurs. La lettre O (« grand O ») indique une borne sur la croissance du nombre de comparaisons quand on agrandit la liste. « log » abrège logarithme. Une recherche qui divise la zone par deux passe de 16 possibilités à 8, puis 4, puis 2, puis 1 en quatre divisions. Un parcours séquentiel peut en examiner n. On dit que son coût dans le pire cas est en **O(n)**. La dichotomie réduit environ de moitié le nombre de valeurs restantes à chaque tour. Son coût est en **O(log n)** comparaisons pour n assez grand. Doubler une très grande liste ajoute au plus un tour au pire cas. Sur 1 024 valeurs, le programme ci-dessus peut aller jusqu'à 11 comparaisons.

Si le catalogue est livré en désordre chaque matin, il faut compter le prix du tri ou celui du contrôle de l'ordre. Pour une seule recherche, parcourir toutes les largeurs en gardant la meilleure largeur suffisante peut convenir. Pour de nombreuses recherches sur le même catalogue, trier une fois peut être rentable. Dans le TP, notez séparément le nombre de comparaisons, le temps de préparation et celui des recherches. Répétez les mesures avec les mêmes entrées. Le temps affiché dépend aussi de la machine.

### Essayer une règle simple contre une règle plus rapide

Comment contrôler une nouvelle implémentation sans devoir connaître de tête le résultat de cent recherches ? Partir d’une règle courte dont on peut vérifier directement le sens. Sur un catalogue trié, le parcours de gauche à droite rend la première largeur suffisante. Choisir ensuite des demandes juste avant, sur et juste après chaque valeur. Comparer les résultats de ce parcours à ceux de la dichotomie pour les mêmes entrées.

```python
def premiere_sur_papier(largeurs, minimum):
    for indice, largeur in enumerate(largeurs):
        if largeur >= minimum:
            return indice
    return None

for essai in [[], [100], [100, 100, 150], [90, 130, 180]]:
    for demande in [89, 90, 99, 100, 101, 130, 145, 150, 181]:
        attendu = premiere_sur_papier(essai, demande)
        obtenu = premiere_laize(essai, demande)
        assert obtenu == attendu
```

Une boucle est écrite à l’intérieur d’une autre pour essayer toutes les paires formées d’un catalogue et d’une demande. Le premier catalogue est vide, le deuxième contient une seule largeur, le troisième contient un doublon. Une recherche peut rendre un résultat qui a l’air raisonnable, par exemple le deuxième 100 au lieu du premier, et enfreindre malgré tout le contrat. L’accord de ces essais apporte une vérification concrète. L’argument sur les deux bornes explique pourquoi on peut aussi avoir confiance pour d’autres listes triées.

### Compter des opérations avec peu d’algèbre

Posez la question sur une série de huit cartes, puis sur seize. Avec un parcours séquentiel, une demande au-delà de la plus grande carte fait lire jusqu’à huit, puis seize cartes. Avec une méthode qui divise la zone en deux, les tailles 16, 8, 4, 2 et 1 s’enchaînent. Une série deux fois plus grande demande environ une division supplémentaire. La notation « log », prononcée *logarithme*, résume ici le nombre de divisions par deux nécessaires. Le symbole O indique une borne de croissance quand la taille augmente. Pour huit fiches, il est plus instructif de donner le compte réel. Pour discuter d’un catalogue qui grandit pendant plusieurs années, il devient utile de décrire cette croissance.

## Le bon chemin dépend de ce qu'on mesure

Un **graphe** représente des lieux par des points, les **sommets**, et les déplacements permis par des flèches, les **arcs**. De la réception au contrôle, un trajet direct prend 8 minutes. La réception rejoint aussi la réserve en 2 minutes, puis la réserve rejoint le contrôle en 3 minutes.

Si l'on minimise le nombre d'arcs, le trajet direct gagne avec un seul arc. Une exploration par couches (parcours en largeur) convient quand chaque arc compte pour une unité. Si l'on minimise le temps, le passage par la réserve prend 5 minutes. Pour des durées non négatives, l'algorithme de Dijkstra développe d'abord le sommet dont le meilleur temps provisoire est le plus petit. Ici il développe la réserve à 2, puis améliore le temps du contrôle de 8 à 5. Pour ordonner les tâches d'une gamme, les arcs peuvent aussi signifier « doit précéder ». Une tâche peut commencer quand tous ses prédécesseurs sont terminés et que les ressources requises sont libres.

### Aller, revenir, faire passer une quantité

Une flèche peut représenter un sens de circulation imposé. Si la réception mène à la réserve et la réserve au contrôle, le contrôle est accessible depuis la réception. Pour rapporter le chariot, il faut examiner les flèches dans le sens du retour. Une route d’aller n’établit pas à elle seule une route de retour. Dans un réseau plus grand, repérer un groupe de lieux qui peuvent tous s’atteindre dans les deux sens donne une *composante fortement connexe*. C’est la question du chapitre 6 du manuel. Le chapitre 7 reprend les trajets lorsqu’on veut connaître les distances entre toutes les paires de lieux.

Pour une autre question, inscrivons 8 bacs par heure sur un passage et 5 bacs par heure sur le passage suivant. Si tous les bacs doivent prendre ces deux passages en série et qu’il n’y a pas d’autre voie, le second laisse passer au plus 5 bacs par heure. Additionner 8 et 5 serait compter deux fois le même trajet. Avec une sortie supplémentaire, il faut dessiner les différentes routes et leurs capacités avant de donner un débit. Le chapitre 8 développe ce calcul de flux et le rapproche de l’affectation d’essais à des appareils disponibles.

## Six mètres pour la présentation

La styliste dispose de 6 m d'une même étoffe. Chaque pièce est prise entière, une seule fois. L'équipe a attribué des **points de présentation** à chaque pièce. Dans ce modèle simplifié, les points et les mètres s'additionnent. Les chutes et les contraintes de placement sont déjà intégrées aux longueurs données.

| Pièce | Longueur | Points |
|---|---:|---:|
| A · veste | 4 m | 7 |
| B · jupe | 3 m | 5 |
| C · gilet | 3 m | 5 |

Une règle **gloutonne** choisit d'abord la pièce qui semble la meilleure à cet instant. Choisir le plus grand nombre de points prend A ; les 2 m restants ne permettent plus rien. Total : 7. Essayer toutes les paires fait apparaître B et C : 6 m et 10 points. Ce seul exemple suffit pour écarter la règle « toujours choisir la pièce ayant le plus de points » comme garantie de meilleur choix.

Pour plus de pièces, la **programmation dynamique** conserve les meilleures réponses aux petits problèmes. À chaque ligne du tableau, on autorise une pièce supplémentaire. Dans chaque colonne, on fixe une longueur maximale. Pour remplir une case, on compare « laisser la nouvelle pièce » et, si elle tient, « la prendre et ajouter le meilleur score déjà calculé avec les mètres restants ». On lit la ligne précédente pour ne jamais prendre deux fois la même pièce.

| Pièces permises / capacité en m | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Aucune | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A | 0 | 0 | 0 | 0 | 7 | 7 | 7 |
| A, B | 0 | 0 | 0 | 5 | 7 | 7 | 7 |
| A, B, C | 0 | 0 | 0 | 5 | 7 | 7 | 10 |

Dans la dernière case, laisser C donne 7. La prendre donne 5 plus le score de la ligne précédente pour 3 m, soit 5 + 5. Pour retrouver les pièces, remontez : la dernière ligne a amélioré le score, donc on a pris C ; il reste 3 m, sur lesquels B a apporté 5 points. Si les capacités vont de 0 à M mètres entiers, ce tableau a M + 1 colonnes. Passer du mètre au centimètre multiplie presque par cent le nombre de colonnes.

### Un plan réalisable et une preuve qu’il est le meilleur

Avec trois pièces que l’on peut prendre ou laisser, chaque pièce offre deux possibilités. Il existe donc 2 × 2 × 2 = 8 sélections, en comptant la sélection vide. C’est encore assez peu pour écrire une liste exhaustive. On obtient vide (0 m, 0 point), A (4, 7), B (3, 5), C (3, 5), AB (7, 12), AC (7, 12), BC (6, 10) et ABC (10, 17). Rayer toutes les sélections au-delà de 6 m, puis choisir le meilleur score parmi celles qui restent. Le maximum est bien de 10 points. Un bon score sur une combinaison impossible, comme ABC, n’apporte aucune solution au magasin.

Le tableau de programmation dynamique est un moyen de ne pas réexaminer la même question un grand nombre de fois. Pour vérifier la case « pièces A et B, capacité 5 », essayez les deux choix de la dernière pièce B. Laisser B permet de garder les 7 points de A. Prendre B consomme 3 mètres, laissant 2 m où A ne tient pas ; on obtient 5 + 0 = 5. On conserve donc 7. La case suivante peut s’appuyer sur ces calculs déjà établis. Cette économie a un coût : il faut stocker ou recalculer certaines réponses. Si le budget était donné avec beaucoup de chiffres après la virgule, il faudrait repenser l’unité de découpage ou la méthode.

Pour transposer le problème au laboratoire, remplacez les mètres par des heures d’utilisation d’un appareil et les pièces de vêtement par des séries d’essais de durées connues. Une simple addition des durées convient si les séries peuvent se succéder sans temps de changement. Si un étalonnage s’impose entre deux familles d’échantillons, la dernière famille traitée devient une partie de l’état. Le résultat optimal du petit tableau n’a de sens que pour les contraintes annoncées.

## Choix de conception · Quel ruban réserver au prototype porté ?

Une équipe prépare un brassard textile muni d’un capteur de déformation. Le dessin exige une bande d’au moins 16 mm pour laisser la place aux connexions. Les bandes disponibles ont des largeurs de 12, 14, 16, 16 et 20 mm. La recherche de la première largeur suffisante doit rendre l’indice 2. Dessinez les bornes, puis regardez si votre programme s’arrête au premier 16 rencontré. Si l’on exige en plus un lot homologué par l’équipe projet, la largeur seule ne suffit plus : une bande de 16 mm en attente de validation doit être écartée des candidates disponibles. Ce petit cas relie le choix géométrique de la designer à la manière dont la chaîne d’approvisionnement suit un lot.

Dans la liste triée, chaque valeur peut être accompagnée de la référence du lot et du statut de réception. Filtrer les statuts, rechercher la première largeur suffisante, puis rendre **la référence** à réserver. Le résultat employé à l’atelier est une décision de réservation. Une sortie limitée à « 16 mm » ne dirait pas au magasinier quelle bobine sortir.

## Exercices de fin de séance

1. **Une égalité.** Sur `[120, 140, 140, 160]`, cherchez le premier indice d'une largeur d'au moins 140. Écrivez les trois indices visités puis expliquez l'erreur si l'on renvoyait le premier 140 rencontré.
2. **Confirmer un optimum.** Reprenez la capsule. Aucun article ne rapporte plus de 1,75 point par mètre. Utilisez cette information pour établir une limite supérieure avec 6 m. Pouvez-vous prouver que le choix B et C est optimal sans lister toutes les sélections ?
3. **Une carte modifiée.** La liaison réserve–contrôle ferme. Le nouveau trajet passe de la réserve à la finition en 2 minutes puis de la finition au contrôle en 5 minutes. Le trajet direct reste ouvert. Quel chemin choisir pour minimiser le temps ? Quel renseignement faut-il mettre à jour avant de refaire tourner le calcul ?

## Corrigé des exercices

1. Avec les bornes (0, 4), on lit l'indice 2, qui vaut 140. On garde la moitié gauche, avec `d = 2`. Puis on lit l'indice 1, également égal à 140, et l'on pose `d = 1`. À l'indice 0, 120 est insuffisant, donc `g = 1`. La réponse est 1. Renvoyer 2 au premier test respecterait la largeur demandée, mais manquerait la première occurrence promise par le contrat.
2. Pour toute sélection, le score total ne dépasse pas 1,75 multiplié par les mètres employés. Même avec 6 m, on ne dépasse donc pas 10,5 points. Comme tous les scores sont entiers, on peut gagner au plus 10 points. B et C tiennent et atteignent 10. La sélection réalisable et cette limite suffisent ensemble à établir l'optimum. Le résultat glouton, à 7, laisse ici 3 points sur la table.
3. En passant par la réserve puis la finition, on totalise 2 + 2 + 5 = 9 minutes. L'arc direct fait toujours 8 minutes. Il faut retirer l'arc fermé et enregistrer les nouveaux arcs et leurs durées. Un programme exact lancé sur l'ancienne carte continuerait à proposer les 5 minutes de l'ancien trajet.

### Pour relire le manuel

Relisez K. P. Tran (2026), § 4.1, puis cachez la moitié droite d’un nuancier. Quelle propriété de la liste permet de dire que l’article ne s’y trouve pas ? Le § 5.2 vous invite ensuite à choisir ce que vous allez compter : dans ce cours, un accès à une fiche du nuancier compte pour une consultation.
