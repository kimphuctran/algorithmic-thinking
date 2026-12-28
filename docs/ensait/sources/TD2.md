# TD2 · Décider avant le départ des colis

À 14 h, une équipe peut ouvrir **deux** colis de vêtements avant le passage du transporteur. Le score de chaque colis est connu à 14 h. Le défaut réel est connu après une vérification indépendante des six colis. Vous allez comparer ce que l'algorithme signale à ce que l'équipe peut effectivement vérifier. Durée 60 minutes.

## S'entraîner avec trois échantillons

Un capteur rend des scores de 0,85, 0,55 et 0,70 sur trois échantillons A, B et C. Le service retient les scores d'au moins 0,60. A puis C entrent dans la file, B reste à côté. Avec une seule place, A est ouvert. Que C soit encore dans la file est déjà une information à noter. Pour les six colis, dessinez de même une zone « signalés » et tracez une barre après la dernière place disponible.

Un score de 0,60 correspond à 60 centièmes. Comparer 0,60 à 0,8 revient à comparer 60 à 80 centièmes. Une fraction comme 1/4 se lit « un cas parmi quatre » et donne 0,25. Multiplier cette valeur par 100 donne 25 %. Prenez le temps d'écrire l'unité ou le groupe de personnes, de colis ou de mesures auquel chaque nombre se rapporte.

## Les six colis

Le score est compris entre 0 et 1. Une valeur élevée place un colis plus haut dans la liste. Pour cet exercice, le seuil est 0,60 inclus. Les scores égaux sont départagés par l'ordre du tableau. La colonne de droite sert uniquement à évaluer la règle après coup.

| Colis | Article | Score à 14 h | Défaut confirmé après contrôle |
|:---|:---|---:|:---|
| C1 | robe | 0,90 | oui |
| C2 | chemise | 0,80 | non |
| C3 | robe | 0,80 | oui |
| C4 | veste | 0,60 | oui |
| C5 | chemise | 0,40 | non |
| C6 | veste | 0,30 | oui |

## Exercice 1 · Séparer alerte et contrôle (15 min)

Écrivez les identifiants signalés, contrôlés avant le départ et signalés mais en attente. Sur les quatre défauts confirmés, combien sont signalés ? Combien se trouvent dans les deux colis ouverts ? Calculez la proportion de défauts parmi les colis ouverts. Si la consigne passe à trois ouvertures, indiquez exactement quels résultats changent.

## Exercice 2 · Vérifier une affirmation (10 min)

Une note de service annonce « Les articles ayant le score 0,80 sont défectueux dans 80 % des cas. » Vérifiez ce que les deux colis à 0,80 permettent de dire. Proposez un relevé qui aiderait à étudier cette affirmation sur plusieurs semaines, y compris pour les colis peu souvent ouverts.

## Exercice 3 · Le signe d'une fuite temporelle (15 min)

Quatre semaines consécutives ont donné 18, 22, 20 et 24 ventes de vestes. Un tableau annonce 22 comme prévision de la semaine 4 car son auteur a fait la moyenne de 20 et 24. Reconstruisez les prévisions des semaines 3 et 4 avec la moyenne des **deux semaines antérieures**, puis avec la dernière valeur connue. Calculez pour chaque règle la moyenne des écarts absolus sur ces deux semaines. Quel choix mérite un essai sur une autre période ? Citez une raison pour laquelle deux semaines suffisent mal à trancher.

## Exercice 4 · Examiner une recommandation de mise en rayon (20 min)

La fiche validée pour la jupe J8, coloris nuit, révision 2, fixe un lavage à 30 °C. Une ancienne révision 1 indique 40 °C. Une robe R8 porte également le nom commercial « Nuit ». Trois réponses sont proposées pour la jupe :

1. « 40 °C, car la fiche J8 de l'an dernier le dit. »
2. « 30 °C d'après J8, rév. 2, ligne lavage. Le séchage reste à confirmer. »
3. « 30 °C et sèche-linge autorisé, la robe Nuit a cette consigne. »

Choisissez les affirmations que la fiche courante permet d'afficher. Expliquez chaque rejet et précisez l'action humaine si la fiche J8 n'est plus accessible. Écrivez le plus petit jeu de tests capable de distinguer confusion d'article, confusion de date et ajout d'une consigne sans source.

### Une feuille pour séparer les deux instants

Copiez deux colonnes sur une feuille que vous plierez en deux. À gauche, inscrivez ce que le responsable sait à 14 h ; à droite, ce qui sera établi après l'audit. Dans l'exercice 1, ne dépliez la feuille qu'après avoir écrit le nom des deux colis prioritaires. Dans l'exercice 3, le bord de la feuille sépare de la même façon le passé et la semaine que l'on souhaite prévoir.

| Travail à rendre | Trace attendue |
|---|---|
| File des colis | Identifiants dans l'ordre et nombre de places disponibles |
| Bilan après contrôle | Trois fractions avec un dénominateur nommé |
| Ventes | Une ligne par semaine visée et par méthode, avec l'erreur en pièces |
| Fiche produit | Une consigne appuyée par un champ valide et une action pour le champ manquant |

Si un pourcentage vous bloque, commencez par dessiner quatre carrés représentant les quatre défauts confirmés. Colorez uniquement les carrés des colis ouverts à temps. Écrivez le résultat sous la forme « ... sur quatre » avant de prendre la calculatrice.

## Défi de parcours · Wearable · un contact textile interrompu

En prolongement, après le travail commun.

Un prototype de manche instrumentée sert uniquement à étudier les gestes d'un mannequin d'essai. Son fil conducteur donne une résistance en ohms (Ω). Une valeur numérique est interprétable seulement si le contact est présent. La règle pédagogique est « contact absent : demander une reconnexion ; contact présent et résistance au moins égale à 120 Ω : revoir la couture ; sinon : continuer ». On reçoit quatre mesures dans l'ordre.

| Instant (s) | Contact | Résistance affichée |
|---|---|---|
| 0 | présent | 105 Ω |
| 1 | absent | valeur manquante |
| 2 | présent | 120 Ω |
| 3 | présent | 118 Ω |

Dessinez votre arbre de décision en commençant par une question oui/non. Écrivez les quatre actions. Un collègue propose de coder toute mesure manquante par 0 Ω. Quel est le premier instant auquel les deux programmes pourraient agir différemment si le sien teste seulement la résistance ?

### Variante de la mise en commun · Deux cartes d’inspection

Dans le dossier TEX-KNOW en fin de polycopié, ouvrez les cartes T2 et T3. L’ancienne procédure identifie correctement la spécification de T2 et se trompe sur T3. La nouvelle fait l’inverse. Quelle information disparaît si vous notez seulement le nombre total de réponses exactes ? Quelle carte revoir en priorité si votre objectif du jour est de comprendre une dégradation ?

## Corrigé détaillé

### 1. Refaire la file au moment du choix

C1, C2, C3 et C4 atteignent le seuil, C4 inclus car il vaut exactement 0,60. Les deux places vont à C1 et C2, puisque C2 précède C3 dans le tableau. La file d'attente contient C3 et C4. En ouvrant ensuite la colonne « défaut », on trouve quatre vrais défauts (C1, C3, C4, C6). Trois ont déclenché une alerte, soit 3/4 = 75 %. Un seul est contrôlé à temps, soit 1/4 = 25 %. Parmi les deux colis ouverts, la proportion qui présente un défaut est 1/2 = 50 %. Les dénominateurs répondent à deux questions différentes.

Avec trois places, on ouvre aussi C3. C4 reste en attente. Le seuil signale toujours trois vrais défauts sur quatre. Les contrôles couvrent désormais 2/4 des vrais défauts et 2/3 des colis ouverts ont un défaut. C6 est toujours sous le seuil. Remplacer l'ordre du tableau par un ordre décidé après avoir vu les défauts donnerait un avantage fictif.

### 2. Lire « 0,80 »

Sur les deux colis qui portent cette valeur, un seul a un défaut, soit 1/2. Le calcul est descriptif et l'effectif est deux. Pour examiner la calibration (accord entre un risque annoncé et une fréquence observée), conserver les scores *avant* inspection et constituer des groupes de scores voisins. Faire auditer des colis tirés au sort aussi sous le seuil, puis compter les défauts et les audits dans chaque groupe. Si le taux de sondage varie, en tenir compte dans les estimations. Distinguer une série très courte d'une tendance répétée et examiner les modèles d'articles séparément si leur composition change.

### 3. Revenir au bon instant

Quand on prépare la semaine 4, sa vente finale de 24 est encore inconnue. La valeur de 22 obtenue dans l'énoncé a donc utilisé le futur.

| Semaine visée | Ventes réelles | Moyenne des deux précédentes | Écart absolu | Dernière valeur | Écart absolu |
|:---|---:|---:|---:|---:|---:|
| 3 | 20 | (18 + 22)/2 = 20 | 0 | 22 | 2 |
| 4 | 24 | (22 + 20)/2 = 21 | 3 | 20 | 4 |

La moyenne sur deux semaines donne (0 + 3)/2 = 1,5 veste d'erreur absolue moyenne. La dernière valeur donne (2 + 4)/2 = 3 vestes. Sur ce petit essai, la moyenne mobile mérite une évaluation ultérieure. Deux points pourraient appartenir à la même promotion. Pour annoncer une performance, figer le choix puis évaluer sur des semaines ultérieures restées à part.

### 4. Contrôler chaque consigne

La réponse 2 cite la référence, la révision et le champ appropriés. On peut afficher le lavage à 30 °C. On garde le séchage à confirmer. Dans 1, la révision a expiré. Dans 3, le nom de coloris a servi à joindre deux articles différents et la source J8 ne dit rien du séchage. Si l'atelier a besoin d'une étiquette complète, garder celle-ci en attente et demander au responsable produit la fiche validée de J8. Un journal utile indique la référence, la révision consultée, le champ vérifié et la personne qui a validé.

| Test de régression | Une seule modification | Résultat attendu |
|:---|:---|:---|
| Article | Fournir seulement la fiche R8 de même coloris | Aucune consigne publiée pour J8 |
| Révision | Fournir les deux révisions J8 dans l'ordre inverse | Toujours 30 °C avec la révision 2 |
| Champ manquant | Fournir J8 rév. 2 sans champ « séchage » | Lavage confirmé, séchage en attente |

Si un colis ouvert contient une étiquette erronée, qui peut autoriser le remplacement ? Donnez le nom d'un rôle dans l'atelier et l'information dont cette personne a besoin. L'algorithme peut préparer une file et un dossier. L'autorisation demande une responsabilité identifiée.

### Rendre visible la logique des deux filtres

Voici l'état des six colis. Ouvrir les trois premières lignes du tableau des scores parce que les « trois grands scores » sautent aux yeux ajouterait une place imaginaire. La colonne « défaut » n'intervient dans aucune des décisions d'ouverture.

| Colis | Atteint 0,60 ? | Dans la file des alertes | Ouvert avec 2 places ? | Lecture de l'audit |
|---|---|---:|---|---|
| C1 | oui | 1 | oui | Défaut rencontré à temps |
| C2 | oui | 2 | oui | Colis ouvert, conforme |
| C3 | oui | 3 | non | Défaut signalé, contrôle différé |
| C4 | oui | 4 | non | Défaut signalé, contrôle différé |
| C5 | non | — | non | Conforme |
| C6 | non | — | non | Défaut sans alerte |

Les définitions répondent à des questions formulées en français. « Parmi tous les colis réellement défectueux, lesquels ont été signalés ? » fixe en premier le groupe de quatre colis. Cette fraction est le rappel des alertes. « Parmi les colis ouverts, lesquels sont réellement défectueux ? » fixe en premier un groupe de deux. Cette fraction est la précision des contrôles. Avec une capacité nulle, aucun colis n'est ouvert : la couverture des quatre défauts devient 0/4, tandis que la proportion de défauts parmi les contrôles ne peut être calculée, car son dénominateur vaut zéro.

### Un algorithme que l'équipe peut suivre sur papier

```text
LIRE le seuil et le nombre de places autorisées
ÉCARTER les scores situés sous le seuil
RANGER les fiches retenues par score décroissant
À score égal, GARDER leur ordre d'entrée
PRENDRE au plus le nombre de places disponibles
NOTER les autres fiches retenues dans la file d'attente
APRÈS l'audit, compter séparément défauts signalés et défauts contrôlés
```

En Python on peut coder les scores en centièmes, par exemple `80` pour 0,80. Les valeurs 0 à 100 sont ici des entiers qui gardent exactement le seuil et les ex æquo de l'énoncé. Le tri ci-dessous ne dépend pas de la position des articles dans la boutique. En cas d'égalité, Python conserve l'ordre d'entrée, propriété qu'on appelle stabilité.

```python
def organiser_controle(fiches, seuil, places):
    if type(places) is not int or places < 0:
        raise ValueError("Le nombre de places doit être un entier positif ou nul.")
    alertes = []
    for code, score in fiches:
        if score >= seuil:
            alertes.append((code, score))
    def score_de(fiche):
        return fiche[1]
    alertes.sort(key=score_de, reverse=True)
    codes = [fiche[0] for fiche in alertes]
    return codes[:places], codes[places:]

fiches = [("C1", 90), ("C2", 80), ("C3", 80),
          ("C4", 60), ("C5", 40), ("C6", 30)]
assert organiser_controle(fiches, 60, 2) == (["C1","C2"], ["C3","C4"])
assert organiser_controle(fiches, 60, 0) == ([], ["C1","C2","C3","C4"])
assert organiser_controle([("X", 60)], 60, 1) == (["X"], [])
```

Le contrôle sur `places` interdit une capacité négative. Une file vide se représente par `[]`. La tranche `codes[:places]` prend les premiers codes, jusqu'à la limite exclue ; avec deux places, elle contient les positions 0 et 1. Le second morceau commence à la position 2. La mesure d'audit peut être ajoutée après cet appel, ce qui évite d'utiliser par mégarde les vrais défauts comme données d'entrée du choix.

### Distinguer une note, une fréquence et une décision

Le responsable lit 0,80 sur le colis C2 et entend « quatre chances sur cinq ». Cette interprétation nécessite de savoir comment le score a été construit et validé. Un score de priorité peut seulement refléter un rang. Si le concepteur présente le chiffre comme une probabilité, on peut tester cette prétention en gardant les dates et en réalisant des contrôles indépendants. Huit erreurs sur dix cas d'un groupe donneraient une fréquence de 0,8 ; un seul groupe de dix serait encore peu précis. Deux cas du jour donnent une observation de 1/2. Le chiffre de 0,5 décrit ces deux essais.

### Refaire un exercice en changeant une seule donnée

Pour une série pédagogique de cinq plaques d'essai, un instrument rend des scores 75, 60, 60, 40 et 15 en centièmes. Le seuil est 60 et il n'y a qu'une place. Les plaques P2 et P5 sont ensuite déclarées défectueuses dans l'audit complet. P1, P2 et P3 sont signalées ; P1 est examinée. Le rappel des alertes vaut 1/2, le rappel des contrôles 0/2 et la précision des contrôles 0/1. En accordant une deuxième place, P2 est examinée, ces deux dernières fractions deviennent respectivement 1/2 et 1/2. Une colonne « action réellement effectuée à temps » évite de confondre l'existence du signal avec le travail réalisé. Dans un laboratoire, la personne qui peut accepter ou écarter un lot doit être identifiée par la procédure du site.

### Solution du défi · Wearable · un contact textile interrompu

L'arbre commence par « le contact est-il présent ? ». Sur la branche « non », on demande une reconnexion et l'on termine le traitement de cette ligne. Sur la branche « oui », on compare la résistance mesurée au seuil inclus de 120 Ω. Les quatre actions sont, dans l'ordre, continuer, demander la reconnexion, revoir la couture, continuer. À 1 s, remplacer le manque de mesure par zéro puis tester seulement le seuil afficherait « continuer ». Le journal doit conserver la raison « contact absent ». Un test avec 120 exactement contrôle l'inclusion du seuil. Une lecture du mannequin ne suffit pas à attribuer un problème à la fibre : vérifier le raccord et refaire la mesure dans les mêmes conditions avant une décision de conception.

### Correction de la variante TEX-KNOW

Chaque procédure a une réponse exacte sur les deux cartes. La comparaison carte par carte révèle pourtant une perte sur T2 et une réparation sur T3. Pour enquêter sur la dégradation, rouvrir T2 et vérifier la spécification de référence et la mesure qui a changé la décision. Le dossier textile de santé et inspection étend le calcul à six cartes et donne la référence du projet.
