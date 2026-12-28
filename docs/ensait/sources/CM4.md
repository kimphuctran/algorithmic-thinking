# CM4 · Quelle consigne imprimer sur l'étiquette ?

Durée en classe : 60 minutes. Question et documents 10 min, recherche et génération 15 min, vérification 15 min, essai en atelier 10 min, exercices et mise en commun 10 min. Manuel de Kim Phuc Tran, chapitres 12 à 15.

Deux robes bleu marine se ressemblent sur les photos du catalogue. La première porte la référence T42, la seconde T24. Le service produit cherche, pour T42, la température maximale de lavage et la consigne de séchage. Une phrase vraisemblable peut concerner l'autre robe ou une ancienne version de sa fiche. Pouvez-vous retrouver les deux informations et indiquer les passages qui les autorisent ? Les fiches ci-dessous sont fictives et servent uniquement à l'exercice.

## Découper une question en affirmations à vérifier

Pour T42, la responsable doit remplir deux champs sur une épreuve d’étiquette : la température maximale de lavage et la méthode de séchage. Chaque champ a son type de valeur. Une température peut être comparée en degrés Celsius (°C). Une méthode de séchage est ici un libellé précis du registre. Si la température est documentée et que le séchage manque, leur état est différent. Écrire « dossier correct » dans une seule case ferait disparaître cette différence.

On rencontre la même difficulté dans un laboratoire de matériaux. Une même désignation commerciale peut recouvrir deux éprouvettes préparées à des dates différentes. Pour interpréter une mesure, il faut joindre la ligne de mesure à la bonne fiche, grâce à une référence stable et à une date qui rend la révision applicable. Un nom familier aide à chercher une fiche. Pour autoriser l’usage d’une valeur, la relation exacte entre la fiche, l’échantillon et la date doit être vérifiable.

Prenez quatre cartes. Sur chacune, écrivez dans le même ordre l’identifiant du passage, celui de l’article, le numéro de révision, le champ, sa valeur et son coût de lecture. Construisez votre première réponse sans logiciel. Écrivez la phrase qui ferait écarter chaque carte inutilisable. Pour une carte conservée, entourez la partie de la réponse qu’elle justifie. Ce travail prépare deux opérations algorithmiques différentes, **filtrer** et **assembler**.

## Chercher le bon passage

Un **document** peut avoir plusieurs pages. Un **passage** en est un extrait assez court pour répondre à une partie de la question. Une recherche par mots retrouve vite « séchage » ou « T42 ». Une recherche par ressemblance de sens peut aussi rapprocher « comment sécher » de « étendre sur un fil ». Cette ressemblance aide à retrouver un texte ; elle ne garantit ni la bonne référence ni la bonne version.

Le registre des modèles désigne la révision 3 de T42 comme celle à appliquer le jour de la demande. Pour cette séance, les codes sont des identifiants distincts et les coûts sont fournis. Le budget de lecture disponible pour les passages est de 55 unités après réservation de la place pour la question et la réponse.

| Passage | Référence et révision | Information | Coût |
|---|---|---|---:|
| P1 | T42, rév. 3 | Lavage à 30 °C maximum | 28 |
| P2 | T42, rév. 3 | Séchage sur fil | 22 |
| P3 | T42, rév. 2 | Lavage à 40 °C maximum | 18 |
| P4 | T24, rév. 3 | Lavage à 40 °C maximum | 16 |

Appliquez d'abord les deux conditions obligatoires : référence T42 et révision 3. P1 et P2 restent. Ils coûtent 28 + 22 = 50 unités. La réponse complète tient dans les 55 disponibles : « T42, rév. 3 : lavage à 30 °C maximum (P1), séchage sur fil (P2). » Un choix fondé uniquement sur les textes les plus courts commencerait par P4 et P3, pourtant inutilisables ici. On retrouve le problème de capacité du CM2, avec une contrainte métier supplémentaire sur l'origine de chaque passage.

### Du filtre logique au dossier de preuves

Écrivez les trois conditions successives « bon article », « révision applicable » et « champ demandé ». Pour la carte P3 de T42, la première est vraie et la deuxième est fausse. P3 reste inutilisable même si sa formulation est très claire et son coût faible. Pour P4, l’article est déjà incorrect. Une carte valable mais redondante ne couvre pas forcément un champ supplémentaire. Deux passages qui répètent tous deux « lavage à 30 °C » laissent toujours le séchage sans preuve.

```text
Lire dans le registre la révision applicable à l'article et à la date.
POUR chaque passage
    SI article et révision correspondent
        ranger le passage sous le champ qu'il décrit
POUR chacun des champs demandés
    vérifier qu'il dispose d'une valeur identifiable et cohérente
Choisir les passages qui apportent les preuves dans le budget disponible.
Préparer la réponse avec leurs identifiants, signaler les champs en attente.
```

Le budget représente ici une quantité de lecture disponible. Les unités sont données directement pour pouvoir calculer sur papier. Le problème ressemble à celui des 6 mètres du CM2 : on veut sélectionner des éléments dans une limite. Cette fois, la valeur d’un passage dépend des champs déjà couverts. Une deuxième preuve identique peut avoir une utilité documentaire, mais n’autorise pas à déclarer le séchage connu. Écrire à côté du coût le *champ couvert* évite d’optimiser un simple nombre de passages.

On peut donner une mesure de performance au filtre avant de faire rédiger une phrase. Sur dix questions dont on connaît à l’avance les pièces justificatives nécessaires, relever, pour chacune, si toutes ces pièces ont été retrouvées. S’il en manque une sur deux pour une question, le dossier est incomplet. Mesurer ensuite les affirmations réellement appuyées du texte produit. Un bon score sur la recherche des fiches et un bon score sur l’emploi de ces fiches répondent à deux questions distinctes.

## Du passage à la phrase

Un **modèle de langue** produit le texte morceau après morceau. Ces morceaux sont appelés **jetons** (*tokens*). Un jeton peut être une partie de mot, un mot ou un signe de ponctuation. Le modèle calcule des poids à partir du texte déjà présent, puis attribue des probabilités aux prochains jetons possibles. Le mécanisme d'**attention** permet à un jeton de combiner, avec des poids différents, des informations issues d'autres positions accessibles du texte. Une forte probabilité pour un mot ne prouve pas la conformité d'une étiquette.

Dans un système de **génération augmentée par recherche** (RAG, de l’anglais *retrieval-augmented generation*), un premier composant retrouve des passages et un second en tire une réponse rédigée. L'ensemble du texte fourni au modèle est son **contexte**. Un budget de contexte limité oblige à choisir les passages. On peut comparer des règles de recherche en comptant les demandes pour lesquelles tous les passages nécessaires sont effectivement retrouvés. On peut ensuite comparer les réponses en vérifiant, affirmation par affirmation, leur accord avec ces passages.

Un **agent** est ici un programme qui peut choisir une action parmi un ensemble prévu. Il pourrait demander le code cousu à l'intérieur d'un vêtement, consulter le registre puis présenter un brouillon. Une nouvelle lecture a un coût et peut lever une ambiguïté. La validation pour impression reste une action distincte, confiée dans cet exercice à la responsable produit.

## Vérifier une affirmation simple sans interroger un service

Le tableau du registre utilise des champs précis. « Lavage maximal » contient un nombre en degrés Celsius. Une proposition qui porte précisément sur ce champ peut être vérifiée par une simple comparaison. Le code ci-dessous reçoit seulement des fiches déjà sélectionnées et validées pour la référence et sa révision. Une liste vide signifie qu'il manque la pièce justificative. Deux fiches qui se contredisent demandent une vérification.

```python
def verifier_temperature(proposition, temperatures_validees):
    valeurs = set(temperatures_validees)
    if len(valeurs) != 1:
        return "à vérifier"
    valeur = valeurs.pop()
    if proposition == valeur:
        return "conforme à la fiche"
    return "écart avec la fiche"

assert verifier_temperature(30, [30]) == "conforme à la fiche"
assert verifier_temperature(40, [30]) == "écart avec la fiche"
assert verifier_temperature(30, []) == "à vérifier"
assert verifier_temperature(30, [30, 40]) == "à vérifier"
```

Le mot « maximum » compte. La phrase « laver à 20 °C » et l'affirmation « la température maximale autorisée est 20 °C » répondent à deux questions différentes. Cette fonction vérifie la deuxième sorte d'affirmation. Elle n'examine ni le séchage ni l'authenticité d'une fiche. Et deux copies du même document qui répètent une erreur ne constituent pas deux contrôles indépendants.

### Suivre un registre ligne par ligne en Python

Chaque ligne du tableau suivant contient cinq éléments : l’identifiant du passage, la référence de l’article, la révision, le champ et sa valeur. Les valeurs d’un même champ utilisent la même unité ou le même vocabulaire convenu. L’identifiant de passage garde la trace de l’origine. Commençons par écrire la partie qui extrait les preuves d’un seul champ. Le paramètre `revision` vient du registre qui a déjà déterminé la version applicable à la date de la demande.

```python
passages = [
    ("P1", "T42", 3, "lavage_max", 30),
    ("P2", "T42", 3, "sechage", "sur fil"),
    ("P3", "T42", 2, "lavage_max", 40),
    ("P4", "T24", 3, "lavage_max", 40),
]

def lire_champ(lignes, article, revision, champ):
    preuves = []
    for identifiant, ref, rev, nom, valeur in lignes:
        if ref == article and rev == revision and nom == champ:
            preuves.append((identifiant, valeur))
    if not preuves:
        return "absent", None, []
    valeurs = {valeur for identifiant, valeur in preuves}
    ids = [identifiant for identifiant, valeur in preuves]
    if len(valeurs) > 1:
        return "conflit", None, ids
    return "documenté", preuves[0][1], ids

assert lire_champ(passages, "T42", 3, "lavage_max") == (
    "documenté", 30, ["P1"])
assert lire_champ(passages, "T42", 3, "repassage") == (
    "absent", None, [])
```

À la lecture de P1, la liste `preuves` reçoit une paire. À la lecture de P2, le champ demandé élimine la carte. P3 est écartée sur la révision ; P4 sur l’article. En fin de boucle, il reste une valeur, 30, et une source, P1. Une paire identifiant–valeur rend la justification communicable. Dans `preuves[0][1]`, le premier indice désigne la première paire et le second sa deuxième composante, ici 30. L’instruction qui forme `valeurs` conserve une seule copie de chaque valeur distincte. Si deux passages éligibles donnent 30 et 40, la taille de cet ensemble passe à 2. La sortie « conflit » invite à lever l’incohérence avant d’imprimer.

```python
conflit = passages + [("P5", "T42", 3, "lavage_max", 40)]
assert lire_champ(conflit, "T42", 3, "lavage_max") == (
    "conflit", None, ["P1", "P5"])
```

Une validation comporte aussi un cas où l’ordre des lignes change. En permutant les cartes d’entrée du dossier initial, le lavage documenté reste 30. Une fonction qui prenait simplement le premier passage portant « lavage » pourrait changer sa réponse. Ce test supplémentaire cible une faute précise que le seul exemple bien rangé pouvait masquer.

## Du bureau produit à l'atelier

Essayez d'abord la méthode sur des demandes datées déjà closes. Pour chaque demande, utilisez la version du registre et les documents disponibles **ce jour-là**. Conservez la référence, la révision, les identifiants des passages, la proposition et la décision finale. Une autre équipe doit pouvoir **rejouer** le cas : avec le même dossier, retrouver ce qui a conduit à la décision. Introduire une fiche révisée la semaine suivante fausserait cette comparaison.

On peut ensuite essayer la méthode **en parallèle** du travail habituel : le service continue à valider ses étiquettes, tandis que le nouveau dispositif produit des brouillons pour comparaison. Comptez à part les réponses fausses, les bonnes réponses et les dossiers renvoyés pour vérification. Mesurez aussi le temps de vérification. Si l'outil déplace trop de dossiers vers une personne déjà occupée, un bon taux de réponses parmi les seuls dossiers traités peut masquer une file d'attente croissante.

Prévoyez trois gestes simples. **Suspendre** la préparation automatique si le registre ne permet plus d'identifier une révision valable. **Revenir** à la lecture manuelle de la fiche approuvée. **Reprendre** après correction, essai sur les cas qui avaient échoué et accord du responsable. Une explication utile indique ce que la personne peut vérifier ou corriger. « Code scanné T24, demande T42 » est plus exploitable que « confiance faible ».

Le même principe s'applique à une autre décision textile. Une caméra signale une rayure plus pâle sur des mètres de jersey. Entre deux prises, on a changé de lampe. Comparez une même étoffe de référence sous les deux éclairages, puis plusieurs étoffes sous la même lampe. Si le signal change déjà sur la référence, vérifiez l'éclairage avant d'attribuer le phénomène à la teinture. Un résultat produit à un bureau devient une décision de terrain quand une personne sait quelle observation supplémentaire demander.

### Ce que voit le bureau produit pendant un essai

Sur un lot d’étiquettes anciennes, la nouvelle règle reconstitue 20 décisions. Pour comparer honnêtement deux méthodes, fixer les mêmes dossiers d’entrée, le même temps disponible et la même liste de champs exigés. Un *essai rétrospectif* rejoue des dossiers déjà clos. Un *essai en parallèle* confronte les nouveaux brouillons aux décisions du service qui continue de travailler normalement. Un passage au poste d’impression demande ensuite de savoir qui règle les cas sans source ou en conflit.

Imaginons que le lundi le registre réponde, mais que des fiches nouvelles aient remplacé les anciennes dans l’archive. Si l’on rejoue alors une décision du vendredi, on peut produire une consigne correcte *pour lundi* tout en jugeant injustement celle du vendredi. Pour que le travail soit reproductible, conserver le numéro de révision ou une copie datée des passages effectivement accessibles au moment de la décision. Noter aussi si un dossier a été différé, corrigé par l’opératrice ou repris après rétablissement du registre.

Un petit exercice de transfert aide à juger si l’on a appris l’algorithme ou mémorisé « T42 donne 30 ». Remplacez la robe par une éprouvette E17 et la fiche d’entretien par la fiche de mesure approuvée d’un lot. Demandez la largeur mesurée et l’unité. Le filtre sur identifiant et révision se transfère. La règle sur le champ change : une largeur en mm exige un nombre et son unité. Une ancienne méthode pouvait rendre une bonne température par hasard. Seule la capacité à repérer les champs, les preuves et les cas manquants permet de résoudre le nouveau problème.

## De la fiche au lot expédié

Une collection prévoit deux références proches : une manche ordinaire et une manche instrumentée avec un module amovible. Les deux portent le même nom de coloris. Avant de déclencher l’impression, la production doit identifier la référence associée au lot, la révision de fiche et le texte de la consigne approuvée. Dans cet exemple, supposons que seule la fiche de la manche ordinaire soit accessible. Copier sa consigne sur la manche instrumentée laisserait la procédure sans preuve. Le magasin peut en revanche préparer l’étiquette de l’article qu’il a correctement identifié.

Tracez les deux lignes du bon d’expédition. Sur chacune, écrivez « article lu → document retrouvé → champ justifié → rôle qui peut valider ». Une rupture dans cette chaîne place cette ligne en attente. En conservant l’identifiant du lot après avoir sélectionné la révision, l’équipe peut déterminer quels colis sont concernés et les retrouver sans bloquer tous les autres. Le service logistique reçoit ainsi deux sorties exploitables : les colis que l’on peut préparer selon les règles de l’exercice et ceux qu’il faut transmettre au service produit.

## Exercices de fin de séance

1. **Budget réduit.** Le budget pour les passages descend de 55 à 30. L'atelier demande toujours lavage et séchage pour T42. Quelle réponse complète peut-on garantir dans ces conditions ? Proposez deux façons honnêtes de poursuivre.
2. **Un classement trompeur.** Un assistant répond « 40 °C, séchage sur fil », en citant P3 et P2. Vérifiez séparément chaque consigne. Donnez le test minimal à conserver afin qu'une prochaine révision du moteur ne reproduise pas cette erreur.
3. **Réussite apparente.** Sur 20 demandes anciennes dont le résultat a été vérifié, la nouvelle méthode propose une réponse complète dans 15 cas, dont 14 sont corrects. Les 5 autres ont été renvoyés au service produit. Calculez la proportion correcte parmi les réponses données, la couverture et la proportion de demandes ayant reçu directement une réponse correcte. Quels nombres inscrire au compte rendu si l'on souhaite décider du temps de présence nécessaire au service produit ?

## Corrigé des exercices

1. P1 et P2 ensemble coûtent 50. Avec 30, chacun rentre isolément et aucune paire valable ne couvre les deux consignes. On peut fournir l'un des champs, citer sa source et inscrire l'autre comme « à vérifier ». On peut aussi demander un deuxième passage de lecture et garder l'impression en attente jusqu'à validation des deux champs. Reprendre le 40 °C de P4 parce qu'il est peu coûteux ferait changer de robe.
2. P2 fournit bien la consigne de séchage de la révision en vigueur. P3 donne une température pour l'ancienne révision ; la valeur à retenir au jour de la demande est 30 °C selon P1. Construire un essai contenant simultanément les deux révisions, avec le registre fixé à 3. Attendre la valeur 30 et la citation P1. Retirer ensuite P1 : le champ « température maximale » doit passer à « à vérifier ». Cette seconde expérience distingue une réponse fondée sur sa source d'une réponse mémorisée par hasard.
3. Parmi les 15 réponses complètes, 14 sont correctes : 14/15, environ 93 %. La **couverture** vaut 15/20 = 75 %. Pour l'ensemble des demandes, 14/20 = 70 % ont reçu directement une réponse complète correcte. Le compte rendu doit permettre de retrouver 14 réponses justes, 1 fausse, 5 renvois et le temps consacré à ces 5 dossiers. Si le service contrôle aussi les brouillons, ajouter la durée de ce contrôle. Distinguer une mauvaise consigne d'une demande de vérification aide à juger les conséquences pour l'atelier.

Au premier cours, 24 mètres physiquement présents ne permettaient pas de promettre 15 mètres à la coupe. Ici, une fiche trouvée ne suffit pas à autoriser une impression. Dans les deux cas, on peut vérifier son raisonnement en donnant les données, la règle applicable, le résultat et l'information qui ferait changer la décision.

### Pour relire le manuel

K. P. Tran (2026), § 11.2, propose de relier une explication à ce que la personne peut faire. Pour la fiche d’entretien, nommez le champ manquant et la personne qui peut le valider. Les §§ 12.1 et 12.10 permettent ensuite de suivre une source et de rejouer une décision avec les documents disponibles ce jour-là.
