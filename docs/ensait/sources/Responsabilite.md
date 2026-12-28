# Concevoir et vérifier avec une IA

Pour préparer dix fiches matière, l’acheteuse veut relever sur chaque fiche une largeur, son unité et la ligne qui fait foi. Un assistant de rédaction peut proposer un premier tableau. Une seconde personne doit ensuite pouvoir comparer chaque cellule au document source. Si une largeur de 1,42 m devient 1,42 cm dans le tableau, la réponse a la bonne forme et une valeur inutilisable à la coupe.

## Choisir une aide et établir ce qu’elle apporte

Avant un essai, l’équipe fixe une référence de comparaison, un usage pour la proposition et la preuve qu’elle acceptera. En contrôle d’aspect, un modèle peut examiner rapidement de nombreuses photographies et proposer la file d’inspection. Le nombre de défauts effectivement vus dans les places disponibles reste à mesurer. En modélisme, un outil peut proposer trois conditions limites pour une procédure de coupe. La modéliste choisit les cas pertinents et calcule les réponses à la main. En approvisionnement, une IA peut signaler une semaine atypique dans les notes d’un fournisseur. La date de disponibilité et les quantités restent à vérifier dans les documents autorisés.

| Mesure pour dix fiches fictives | Lecture habituelle | Proposition d’un assistant puis relecture |
|---|---:|---:|
| Préparer les dix lignes | 20 min avec vérification incluse | 4 min |
| Vérifier et corriger le tableau proposé | Déjà compté | 12 min |
| Travail total | 20 min | 16 min |

**Exercice.** Calculez le gain en minutes et en pourcentage du temps de référence. Une nouvelle matière porte deux unités possibles ; la vérification passe à 18 minutes. Quelle conclusion donne cette deuxième série ?

**Correction.** Sur la première série, 20 − 16 = 4 minutes sont libérées. Le temps de départ est 20 minutes, donc le gain relatif vaut 4 / 20 = 0,20, soit 20 %. Sur la deuxième série, 4 + 18 = 22 minutes au total. L’assistant ajoute deux minutes. Ces durées sont fictives. Pour mener l’essai sur dix fiches réelles autorisées, convenir à l’avance des champs demandés, compter les erreurs de valeur et d’unité qui restent après relecture, mesurer la durée totale et vérifier qu’un deuxième lecteur retrouve les sources. Un résultat intéressant sur une famille de fils mérite un essai sur une autre famille.

## Un assistant pour écrire une procédure de coupe

Écrivez d’abord le contrat sur papier. Le laboratoire fournit un besoin en centimètres et une longueur disponible entière ou absente. Pour une mesure présente, la règle accepte l’égalité. On souhaite un message en français. Préparez une ligne d’entrée pour chaque sortie. Une demande exploitable à adresser à un assistant ou à un camarade est : « Propose un pseudo-code puis une fonction Python prenant longueur_cm et besoin_cm. Préserve l’égalité et le cas de la mesure absente. Justifie chaque branche. J’ai conservé mes propres tests. »

Supposons que la proposition contienne la condition `longueur_cm > besoin_cm`. Choisissez des valeurs qui feront distinguer cette écriture du contrat. Pour un besoin de 300 cm, 299 doit donner « trop court », 300 et 301 doivent donner « admissible ». La mesure absente doit donner « à mesurer ». En comparant à 300, on découvre donc une erreur qu’un essai limité à 299 et 301 aurait laissée passer.

```python
def avis_coupon(longueur_cm, besoin_cm):
    if longueur_cm is None:
        return "à mesurer"
    if longueur_cm >= besoin_cm:
        return "admissible"
    return "trop court"

assert avis_coupon(299, 300) == "trop court"
assert avis_coupon(300, 300) == "admissible"
assert avis_coupon(301, 300) == "admissible"
assert avis_coupon(None, 300) == "à mesurer"
assert avis_coupon(300, 301) == "trop court"
```

Le dernier essai change le besoin et détecte une erreur différente : une valeur 300 écrite en dur dans la fonction. `assert` demande à Python de vérifier une attente. Une assertion vraie se termine sans affichage. Si l’attente est fausse, Python s’arrête avec une erreur d’assertion. La fonction admet ici un besoin strictement positif et une mesure entière non négative ou absente, conformément à son contrat. Si l’atelier reçoit des chaînes comme « 3 m », il faut ajouter une étape de lecture et de conversion avant d’appeler cette fonction.

## Choisir quoi utiliser et quoi soumettre à une personne

Dans l’atelier du jersey, le seuil appris propose davantage de lots que le banc ne peut en traiter. Conserver pour chaque envoi la mesure, la règle utilisée, la place dans la file et le résultat de l’essai quand il est effectué. Pour un nouveau fil, la responsable du banc peut suspendre le tri appris et revenir au contrôle de référence. Elle peut aussi auditer quelques lots que le modèle n’a pas signalés. Si l’équipe ne vérifie que les alertes, elle n’observera pas les défauts manqués. Pour éviter ce biais dans le petit exemple du cours, les cinq lots possèdent chacun un résultat d’audit indépendant.

Sur le banc de textile porté, l’absence de contact entre le fil et le lecteur appelle une nouvelle mesure du témoin. Un prototype qui répond à plusieurs concentrations fictives de solution décrit un montage ; cette série ne fournit aucune relation validée entre sa sortie et la glycémie d’une personne. Dans le dossier TEX-KNOW, la séparation entre **observation**, **alerte** et **vérification** sert à discuter le même problème pour les défauts de maille. Quelle donnée supplémentaire autoriserait votre équipe à agir ? Qui pourrait reporter cette action ?

## Décider ce que l’on peut transmettre

Le **RGPD**, règlement général sur la protection des données, s’applique aux données personnelles. Avant d’envoyer un document à un outil, repérez les personnes éventuellement identifiables, la finalité du traitement et les informations indispensables. Pour des données personnelles, il faut une base de licéité. Les données de santé font partie des catégories bénéficiant d’une protection particulière ; il faut aussi qu’une condition de l’article 9 autorise leur traitement. Remplacer un nom par un numéro réversible ne rend pas à lui seul le jeu anonyme. Une référence de fibre peut en outre relever de la confidentialité commerciale indépendamment du RGPD.

| Cas soumis au groupe | Proposition pour ce cours | Motif |
|---|---|---|
| Cinq taux de retrait inventés | Transmettre le petit tableau ou l’essayer dans l’atelier hors ligne. | Il suffit pour vérifier la logique sans identifier de personne. |
| Photographie d’une maille avec un badge d’opérateur dans le cadre | Préparer une photo de démonstration recadrée sur l’échantillon, ou une image fictive. | Le badge n’apporte rien à la vérification du défaut. |
| Courbe de santé identifiable d’un porteur de manchette | Remplacer par les signaux fictifs du banc. Pour un projet réel, instruire la finalité, les conditions juridiques et les accès avec les personnes compétentes. | Un test de programme peut être fait sur un cas construit spécialement, avec une réponse attendue connue. |

Texte de référence : [règlement (UE) 2016/679, notamment articles 5, 6 et 9](https://eur-lex.europa.eu/eli/reg/2016/679/oj/fra).

## Appliquer le règlement européen sur l’IA à un usage précis

Repères vérifiés au **28 décembre 2026**. Un **fournisseur** développe ou fait développer un système et le met sur le marché ou en service sous son nom dans les conditions du règlement. Le **déployeur** utilise un système sous sa propre autorité dans le cadre visé. Pour décider quelles obligations entrent en jeu, on examine la finalité annoncée, l’utilisateur réel et les personnes dont la situation peut changer.

| Situation | Point à examiner avec l’équipe |
|---|---|
| Une organisation équipe un atelier d’un nouvel outil d’IA. | L’article 4 modifié en 2026 demande des mesures en faveur de la maîtrise de l’IA. La formation peut s’appuyer sur les données, limites et gestes d’arrêt propres aux postes. Le texte ne fixe pas de niveau uniforme. |
| Une école envisage d’inférer les émotions d’étudiants à partir de données biométriques. | L’article 5, paragraphe 1, point f, interdit l’usage visé dans les établissements d’enseignement, sous réserve des exceptions médicales ou de sécurité. Identifier une maille par photographie et inférer l’émotion d’une personne sont deux finalités différentes. |
| Un agent de dialogue explique une boucle à un étudiant. | L’article 50, paragraphe 1, vise l’information des personnes lorsqu’elles interagissent directement avec certains systèmes d’IA, avec les conditions et exceptions prévues, notamment si l’interaction avec une IA est évidente. |
| Le même projet veut ensuite décider des admissions ou évaluer les acquis. | De telles finalités éducatives figurent à l’annexe III, point 3. La qualification s’examine avec l’article 6 et ses conditions. Le calendrier amendé prévoit l’application du régime de ces systèmes à haut risque le 2 décembre 2027. |

**Exercice.** L’enseignante propose à un assistant la liste fictive `[299, 300, 301]` pour obtenir un exemple de test. L’année suivante un service envisage de lui confier l’évaluation de la progression individuelle et d’en utiliser le résultat pour orienter des étudiants. Qu’est-ce qui a changé ?

**Correction.** Dans le premier essai, l’objet traité est une règle de coupe. La preuve attendue est une sortie correcte sur les valeurs proposées. Dans le second projet, le système utilise des informations relatives à des personnes et sa sortie peut modifier leur parcours. Il faut qualifier la finalité et les rôles, examiner le RGPD ainsi que le régime et le calendrier du règlement sur l’IA, et prévoir qui examine les erreurs et comment contester une décision. La consigne de TP demandant de rendre ses tests et d’indiquer une aide reçue est un choix pédagogique du module.

Textes et ressources pour retrouver les articles : [règlement (UE) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/fra), [modification par le règlement (UE) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/fra), [Commission européenne, questions sur la maîtrise de l’IA](https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers), [calendrier officiel de mise en œuvre](https://ai-act-service-desk.ec.europa.eu/en/ai-act/eu-ai-act-implementation-timeline).

## Une trace que quelqu’un d’autre peut reprendre

En cinq lignes, remettez l’entrée et la sortie voulues, la première idée conçue seul, ce que l’outil ou un camarade a proposé, le test qui a modifié votre décision et la personne qui peut assurer la reprise. Exemple : « Pour une demande de 300 cm, j’ai fixé la sortie à la main. La première suggestion rejetait la borne. J’ai remplacé > par >= et rejoué les cinq assertions. Une mesure absente retourne au poste de mesure. » Cette trace permet à la personne qui reprend votre programme de comprendre la décision quand le patron change.
