# CM4 · Quelle consigne imprimer sur l'étiquette ?

**Durée : 60 min.** Question et documents 10 min, recherche et génération 15 min, vérification 15 min, essai en atelier 10 min, exercices et mise en commun 10 min. Manuel de Kim Phuc Tran, chapitres 9 à 12.

Deux robes bleu marine se ressemblent sur les photos du catalogue. La première porte la référence T42, la seconde T24. Le service produit cherche, pour T42, la température maximale de lavage et la consigne de séchage. Une phrase vraisemblable peut concerner l'autre robe ou une ancienne version de sa fiche. Pouvez-vous retrouver les deux informations et indiquer les passages qui les autorisent ? Les fiches ci-dessous sont fictives et servent uniquement à l'exercice.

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

## Du passage à la phrase

Un **modèle de langue** produit le texte morceau après morceau. Ces morceaux sont appelés **jetons** (*tokens*). Un jeton peut être une partie de mot, un mot ou un signe de ponctuation. Le modèle calcule des poids à partir du texte déjà présent, puis attribue des probabilités aux prochains jetons possibles. Le mécanisme d'**attention** permet à un jeton de combiner, avec des poids différents, des informations issues d'autres positions accessibles du texte. Une forte probabilité pour un mot ne prouve pas la conformité d'une étiquette.

Dans un système de **génération augmentée par recherche** (RAG), un premier composant retrouve des passages et un second en tire une réponse rédigée. L'ensemble du texte fourni au modèle est son **contexte**. Un budget de contexte limité oblige à choisir les passages. On peut comparer des règles de recherche en comptant les demandes pour lesquelles tous les passages nécessaires sont effectivement retrouvés. On peut ensuite comparer les réponses en vérifiant, affirmation par affirmation, leur accord avec ces passages.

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

## Du bureau produit à l'atelier

Essayez d'abord la méthode sur des demandes datées déjà closes. Pour chaque demande, utilisez la version du registre et les documents disponibles **ce jour-là**. Conservez la référence, la révision, les identifiants des passages, la proposition et la décision finale. Une autre équipe doit pouvoir **rejouer** le cas : avec le même dossier, retrouver ce qui a conduit à la décision. Introduire une fiche révisée la semaine suivante fausserait cette comparaison.

On peut ensuite essayer la méthode **en parallèle** du travail habituel : le service continue à valider ses étiquettes, tandis que le nouveau dispositif produit des brouillons pour comparaison. Comptez à part les réponses fausses, les bonnes réponses et les dossiers renvoyés pour vérification. Mesurez aussi le temps de vérification. Si l'outil déplace trop de dossiers vers une personne déjà occupée, un bon taux de réponses parmi les seuls dossiers traités peut masquer une file d'attente croissante.

Prévoyez trois gestes simples. **Suspendre** la préparation automatique si le registre ne permet plus d'identifier une révision valable. **Revenir** à la lecture manuelle de la fiche approuvée. **Reprendre** après correction, essai sur les cas qui avaient échoué et accord du responsable. Une explication utile indique ce que la personne peut vérifier ou corriger. « Code scanné T24, demande T42 » est plus exploitable que « confiance faible ».

Le même principe s'applique à une autre décision textile. Une caméra signale une rayure plus pâle sur des mètres de jersey. Entre deux prises, on a changé de lampe. Comparez une même étoffe de référence sous les deux éclairages, puis plusieurs étoffes sous la même lampe. Si le signal change déjà sur la référence, vérifiez l'éclairage avant d'attribuer le phénomène à la teinture. Un résultat produit à un bureau devient une décision de terrain quand une personne sait quelle observation supplémentaire demander.

## Exercices

1. **Budget réduit.** Le budget pour les passages descend de 55 à 30. L'atelier demande toujours lavage et séchage pour T42. Quelle réponse complète peut-on garantir dans ces conditions ? Proposez deux façons honnêtes de poursuivre.
2. **Un classement trompeur.** Un assistant répond « 40 °C, séchage sur fil », en citant P3 et P2. Vérifiez séparément chaque consigne. Donnez le test minimal à conserver afin qu'une prochaine révision du moteur ne reproduise pas cette erreur.
3. **Réussite apparente.** Sur 20 demandes anciennes dont le résultat a été vérifié, la nouvelle méthode propose une réponse complète dans 15 cas, dont 14 sont corrects. Les 5 autres ont été renvoyés au service produit. Calculez la proportion correcte parmi les réponses données, la couverture et la proportion de demandes ayant reçu directement une réponse correcte. Quels nombres inscrire au compte rendu si l'on souhaite décider du temps de présence nécessaire au service produit ?

## Corrigé des exercices

1. P1 et P2 ensemble coûtent 50. Avec 30, chacun rentre isolément et aucune paire valable ne couvre les deux consignes. On peut fournir l'un des champs, citer sa source et inscrire l'autre comme « à vérifier ». On peut aussi demander un deuxième passage de lecture et garder l'impression en attente jusqu'à validation des deux champs. Reprendre le 40 °C de P4 parce qu'il est peu coûteux ferait changer de robe.
2. P2 fournit bien la consigne de séchage de la révision en vigueur. P3 donne une température pour l'ancienne révision ; la valeur à retenir au jour de la demande est 30 °C selon P1. Construire un essai contenant simultanément les deux révisions, avec le registre fixé à 3. Attendre la valeur 30 et la citation P1. Retirer ensuite P1 : le champ « température maximale » doit passer à « à vérifier ». Cette seconde expérience distingue une réponse fondée sur sa source d'une réponse mémorisée par hasard.
3. Parmi les 15 réponses complètes, 14 sont correctes : 14/15, environ 93 %. La **couverture** vaut 15/20 = 75 %. Pour l'ensemble des demandes, 14/20 = 70 % ont reçu directement une réponse complète correcte. Le compte rendu doit permettre de retrouver 14 réponses justes, 1 fausse, 5 renvois et le temps consacré à ces 5 dossiers. Si le service contrôle aussi les brouillons, ajouter la durée de ce contrôle. Distinguer une mauvaise consigne d'une demande de vérification aide à juger les conséquences pour l'atelier.

Au premier cours, 24 mètres physiquement présents ne permettaient pas de promettre 15 mètres à la coupe. Ici, une fiche trouvée ne suffit pas à autoriser une impression. Dans les deux cas, on peut vérifier son raisonnement en donnant les données, la règle applicable, le résultat et l'information qui ferait changer la décision.
