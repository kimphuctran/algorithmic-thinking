# Trois problèmes de réseau dans une microcollection

Une équipe prépare une manchette de sport avec une bande de tricot conducteur. Elle doit savoir où un prototype peut repartir en retouche, quand une pièce peut arriver à l’assemblage et quelles éprouvettes pourront passer sur les bancs d’essai cet après-midi. Chaque question a son propre dessin. Ce prolongement du cas « Laize » reprend les chapitres 6 à 8 du manuel. On peut en faire une première lecture avec quatre cartes et quelques flèches.

## Peut-on revenir à l’atelier de départ ?

Posez quatre cartes sur la table. A représente le tricotage du prototype, B la mise en forme, C l’intégration de la bande et D l’essai sur mannequin. Une flèche désigne un transfert autorisé de l’échantillon. Le dossier de ce prototype donne A → B, B → A, B → C, C → D et D → C. On peut donc passer de A à D. Essayez de ramener le même échantillon de D à A en suivant les flèches. Où vous arrêtez-vous ?

Un **graphe orienté** est un ensemble de points et de flèches. Un **chemin** est une suite de flèches raccordées dans le bon sens. Pour lister les destinations atteignables, placez D dans une pile de cartes à visiter. Prenez la carte du dessus, marquez-la si vous ne l’avez pas encore vue, puis ajoutez ses voisins non marqués. Ici, vous prenez D, puis C. La flèche de C revient à D, déjà marqué. Il n’y a plus de carte à prendre. Cette façon de s’engager sur une branche avant de remonter s’appelle le *parcours en profondeur*, ou DFS, de l’anglais *depth-first search*.

| Départ | Ateliers atteignables, départ compris | Ateliers qui peuvent aussi revenir au départ |
|---|---|---|
| A | A, B, C, D | A, B |
| B | A, B, C, D | A, B |
| C | C, D | C, D |
| D | C, D | C, D |

Les ensembles {A, B} et {C, D} sont des **composantes fortement connexes**. À l’intérieur de chacun, un échantillon peut voyager dans les deux sens, éventuellement en plusieurs étapes. Entre les deux, le trajet va seulement du premier groupe au second. Pour la conception, il faut donc enregistrer les mesures de mise en forme avant de remettre cette version au poste C si un retour chez A est nécessaire.

```python
voisins = {"A": ["B"], "B": ["A", "C"], "C": ["D"], "D": ["C"]}

def atteignables(graphe, depart):
    pile = [depart]
    vus = set()
    while pile:
        ici = pile.pop()
        if ici in vus:
            continue
        vus.add(ici)
        for suivant in graphe[ici]:
            if suivant not in vus:
                pile.append(suivant)
    return vus

assert atteignables(voisins, "D") == {"C", "D"}
assert "D" in atteignables(voisins, "A")
```

**À essayer.** Un poste de démontage autorise désormais D → A. Refaites le parcours depuis C. **Corrigé.** C mène à D, D à A, A à B. Depuis B, on revient à C. Toutes les cartes sont sur un cycle qui les relie. Elles forment maintenant une seule composante. Une amélioration physique du procédé a modifié la réponse algorithmique.

## Quel envoi arrive le plus vite ?

Passons à la chaîne logistique. Sur une nouvelle carte, A est le stock d’étoffe, B un atelier relais et C le site de montage. Un transport direct A → C prend neuf heures. A → B prend deux heures et B → C trois heures. Les durées de ce modèle incluent toute l’attente annoncée. Il n’existe aucun retour planifié. Le transport direct utilise moins de trajets, mais le relais permet une arrivée en cinq heures.

Pour consulter toutes les origines et destinations, mettez ces durées dans un tableau. Chaque diagonale vaut zéro car rester au point de départ ne demande aucun transfert. Le symbole ∞ (« infini ») signifie ici « aucun chemin connu ». En Python, la valeur `float("inf")` joue ce rôle. Dans `d[origine][arrivee]`, le premier crochet choisit la ligne de départ et le second la colonne de destination. Pour chaque relais autorisé, essayez de passer par ce relais. Remplacez la valeur de la case seulement si ce détour réduit le total. C’est la règle de Floyd–Warshall.

| Origine → destination | Avant d’autoriser le relais B | En passant par B | Meilleur temps connu |
|---|---:|---|---:|
| A → C | 9 h | 2 + 3 = 5 h | 5 h |
| A → B | 2 h | 2 + 0 = 2 h | 2 h |
| C → A | ∞ | C ne mène pas à B | ∞ |

L’algorithme considère chaque site à son tour comme relais, pour chaque origine, puis pour chaque destination. Avec trois sites, cela donne 3 × 3 × 3 = 27 comparaisons. Avec dix, il en fait 1 000. On consacre ce travail initial à une carte stable pour lire ensuite n’importe quelle réponse dans une seule case.

```python
inf = float("inf")
d = [[0, 2, 9], [inf, 0, 3], [inf, inf, 0]]
for relais in range(3):
    for origine in range(3):
        for arrivee in range(3):
            via = d[origine][relais] + d[relais][arrivee]
            d[origine][arrivee] = min(d[origine][arrivee], via)
assert d[0][2] == 5
assert d[2][0] == inf
```

**À essayer.** Le relais impose maintenant six heures d’attente supplémentaires pour un transfert de B vers C. Le trajet direct reste à neuf heures. **Corrigé.** Le détour dure 2 + 6 + 3 = 11 heures. Le direct reprend l’avantage à 9 heures. Il faut repartir de la carte des durées corrigées. Conserver l’ancienne réponse de 5 heures introduirait un trajet qui n’est plus disponible à ce coût. Quand les départs ont des horaires précis, il faut aussi vérifier la correspondance. Additionner des moyennes ne garantit pas une arrivée donnée.

## Deux lots, deux bancs d’essai, un seul créneau

Le lot L1 est un tricot de base, accepté sur le banc universel M1 ou le banc M2. L2 est une bande conductrice dont le connecteur exige M1. Chaque banc reçoit au plus **un** lot sur le créneau. Combien de lots peut-on tester ? Commencez par réserver L1 sur M1. Vous vous retrouvez avec un lot en attente et un banc libre. Le problème vient de l’affectation.

| Proposition | M1 | M2 | Lots servis |
|---|---|---|---:|
| Première réservation | L1 | libre | 1 |
| Après réaffectation | L2 | L1 | 2 |

Un **couplage** relie chaque lot à un seul banc compatible et ne réutilise aucun banc. Sur papier, partez du lot libre L2, tracez vers M1, remontez la réservation de M1 à L1, puis allez de L1 vers M2 qui est libre. En inversant les réservations sur cette chaîne, on gagne une place. C’est un *chemin augmentant*. L’étape de retour annule une réservation provisoire, sans déplacer d’échantillon déjà en cours d’essai.

On peut aussi dessiner une source reliée aux deux lots et un point de sortie relié aux deux bancs. Un passage vaut un lot. Chaque liaison de la source à un lot et chaque liaison d’un banc à la sortie a une capacité de un. La quantité totale qui atteint la sortie est le **flot**. Séparez la sortie du reste du dessin. Les deux liaisons traversées autorisent ensemble deux lots au plus : c’est une **coupe** de capacité deux. Le planning qui sert deux lots atteint cette borne, ce qui prouve qu’il est optimal. Une coupe est une frontière sur le dessin, pas un geste sur le tissu.

**À essayer.** M2 tombe en panne pour ce créneau. La cheffe de projet souhaite ajouter un troisième lot. Y a-t-il intérêt à changer l’ordre dans lequel on réserve ? **Corrigé.** Il reste un seul banc actif avec une place. La coupe qui sépare la sortie du reste a maintenant une capacité de un. Un lot compatible suffit à atteindre ce maximum. L’ordre peut déterminer *quel* lot part en premier, mais servir deux lots exige un banc ou un créneau supplémentaire. La priorité métier reste à fixer entre L1 et L2.

## Choisir la bonne représentation

Si l’on vous dit « optimiser le circuit du prototype », posez une question avant d’ouvrir Python. Veut-on pouvoir remettre le tricot en forme après l’essai ? Cherche-t-on une heure d’arrivée ? Faut-il servir le plus de lots possible avec les connecteurs disponibles ? Écrivez l’unité de la réponse : ensemble d’ateliers, heures, ou nombre de lots. Ce choix explique pourquoi trois dessins semblables appellent trois algorithmes différents.
