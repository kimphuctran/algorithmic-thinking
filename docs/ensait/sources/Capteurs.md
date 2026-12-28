# Du fil sensible à une décision vérifiable

Une équipe développe un bandeau dont un fil sensible recueille la sueur. Une seconde équipe tricote des électrodes dans un vêtement pour recueillir un signal électrique. Dans les deux cas, la structure textile fait partie de la mesure. Une technicienne vous remet quatre lectures et demande lesquelles elle peut conserver pour comparer deux prototypes. Comment écrire la règle de tri avant de regarder les résultats ?

Ce dossier prolonge le cas « Données » et le TD de la capsule Indigo. Tous les nombres ci-dessous sont inventés pour le cours. L’expérience se déroule sur un banc avec des échantillons de référence. Elle porte sur l’enregistrement d’un essai textile. Le résultat décrit le prototype et son montage.

## Le fil sensible au glucose : que mesure-t-on ?

Dans le projet BioWeave, des chercheurs ont tissé des fils sensibles à certains constituants de la sueur, dont le glucose. La construction du tissu permet de placer ces fils à des endroits précis. Ren et ses collègues ont étudié un autre prototype, où les deux faces d’un textile Janus ont des propriétés différentes pour la détection électrochimique du glucose sudoral. Le textile peut donc guider un liquide et mettre une zone sensible en position, en plus de servir de support souple. Voir les références en fin de dossier.

Pour un projet touchant au diabète, écrivez le **milieu mesuré** en haut de la fiche. Les capteurs médicaux courants de mesure continue du glucose utilisent pour la plupart un capteur sous la peau, dans le liquide interstitiel. Le glucose de la sueur et le glucose interstitiel désignent deux mesures distinctes. Dans notre essai, nous déposons de la sueur artificielle sur un fil et enregistrons un indice optique fictif sans unité. Aucune conversion de cet indice en glycémie n’est prévue. Le geste à décider est de reprendre ou d’archiver une lecture de banc.

Le **témoin** est une zone de référence relue avec le même montage. Si le témoin échoue, l’équipe recommence cette vérification avant d’examiner l’échantillon. Si la zone sensible est sèche, on réhumidifie le banc avec le liquide d’essai selon la consigne de l’exercice. Si la zone est alimentée mais que le lecteur ne transmet rien, on reprend la lecture. Dans les autres cas, on archive l’indice avec l’identifiant du textile et la version du montage. Un indice zéro peut être enregistré : la présence d’une valeur et sa grandeur sont deux propriétés indépendantes.

| Essai | Témoin conforme | Zone alimentée | Indice optique fictif | Geste à prévoir |
|---|---|---|---|---|
| G01 | oui | oui | 41 | … |
| G02 | oui | non | 41 | … |
| G03 | non | oui | 44 | … |
| G04 | oui | oui | absent | … |
| G05 | oui | oui | 0 | … |

### Corrigé à suivre sur papier

G01 a franchi les trois vérifications. On archive 41. G02 porte le même nombre, mais le tissu est sec ; on réhumidifie le banc et on recommence l’essai. Pour G03, le témoin a échoué. Le nombre 44 reste dans le journal brut avec la cause du rejet. G04 demande une nouvelle lecture. Pour G05 le lecteur a envoyé le nombre 0 : on l’archive. La comparaison de G04 et G05 permet de détecter un programme qui confond une absence et zéro.

```python
def geste_glucose(temoin_ok, zone_alimentee, indice):
    if not temoin_ok:
        return "reprendre le témoin"
    if not zone_alimentee:
        return "réhumidifier le banc"
    if indice is None:
        return "reprendre la lecture"
    return "archiver la lecture du banc"

assert geste_glucose(True, True, 0) == "archiver la lecture du banc"
assert geste_glucose(True, True, None) == "reprendre la lecture"
assert geste_glucose(False, False, None) == "reprendre le témoin"
```

**Défi de conception.** Deux montages conduisent 4 lectures sur 5 à l’archivage. Dans le premier, l’essai manquant correspond à un fil sec. Dans le second, le connecteur s’est ouvert. Quel prochain essai permet de départager les causes ? **Corrigé.** Sur le premier, maintenir électronique et lecteur identiques et changer seulement le trajet du liquide dans le textile. Sur le second, utiliser la même étoffe humide et contrôler la fixation du connecteur. Consigner le nombre total de tentatives et la cause de chaque reprise. Un taux d’archivage seul masque ces deux décisions de conception.

## Un vêtement à électrodes tricotées : que faire d’un contact perdu ?

Une électrode textile en fil conducteur peut être intégrée dans un vêtement pour recueillir un électrocardiogramme (ECG). Les codes ECG-01 à ECG-04 identifient quatre instants d’observation fictifs de l’électrode sur le banc. Fobelets, Hammour et Thielemans ont étudié la structure des électrodes tricotées et leur fixation au vêtement, notamment vis-à-vis des mouvements. Pour comprendre la partie algorithmique, nous remplaçons ici le porteur par un mannequin et le signal corporel par un signal électrique d’essai.

Sur la fiche fictive, le contrôle du contact est soit réussi, soit échoué. La référence du générateur vaut 10 unités. Une lecture avec un écart absolu inférieur ou égal à 2 est dans la tolérance **du banc**. L’écart absolu entre 8 et 10 vaut 2, comme entre 12 et 10. En appliquant la règle, décidez quel geste effectuer pour les quatre fenêtres suivantes. On peut écrire la consigne « 10 ± 2 unités du banc ». Le signe ± se lit « plus ou moins » et limite la plage de 8 à 12 unités, bornes comprises.

| Fenêtre | Contact | Lecture (unité de banc) | Corrigé et justification |
|---|---|---:|---|
| ECG-01 | établi | 12 | Archiver : écart 2, la borne est comprise. |
| ECG-02 | perdu | 10 | Replacer l’électrode : même un nombre égal à 10 ne valide pas le contact. |
| ECG-03 | établi | absente | Relancer l’acquisition : un écart ne peut pas être calculé. |
| ECG-04 | établi | 14 | Vérifier le montage : écart 4, supérieur à la tolérance. |

Dans le simulateur *Banc de textiles de santé*, changez seulement l’état du contact pour ECG-01. Expliquez pourquoi l’action change alors que le nombre affiché reste 12. Proposez deux solutions textiles modifiant une seule chose à la fois, par exemple la zone de fixation puis, séparément, la structure de maille. L’algorithme travaille sur la qualité de l’acquisition et ne classe aucun rythme cardiaque.

## TEX-KNOW : quelles mailles réexaminer après un changement ?

Le nom TEX-KNOW vient de *Testable Experiments & Knowledge*. Le projet de Kim Duc Tran et Kim Phuc Tran permet de retracer des décisions d’inspection et d’examiner ce qu’une nouvelle règle fait perdre ou gagner sur les mêmes cas. Voici un exercice autonome avec six cartes fictives. On veut reconnaître la bonne spécification textile. Les colonnes A et B désignent deux procédures. Une personne a vérifié la fiche de référence. « OK » veut dire que la proposition de la procédure correspond à cette référence.

| Carte | Maille | A correcte ? | B correcte ? |
|---|---|---|---|
| T1 | Jersey uni | oui | oui |
| T2 | Côte fine | oui | non |
| T3 | Piqué | non | oui |
| T4 | Interlock | non | oui |
| T5 | Jersey rayé | oui | oui |
| T6 | Côte large | non | non |

**Question.** Comptez les bonnes décisions de chaque procédure. Entourez ensuite chaque carte dont le résultat change. Si l’atelier peut rouvrir deux fiches aujourd’hui, lesquelles proposeriez-vous et quelle question restera ouverte ?

**Correction.** A réussit T1, T2 et T5, soit 3 sur 6. B réussit T1, T3, T4 et T5, soit 4 sur 6. Le gain net est de une décision. Les changements portent sur trois cartes. B répare T3 et T4, mais perd T2. Si la priorité est de comprendre ce qu’on a dégradé et ce qu’on a amélioré, étudiez T2 et l’une de T3 ou T4. L’autre réparation restera à confirmer sur le terrain. Si la priorité est de comprendre un échec partagé, T6 mérite une place, au prix d’une information en moins sur les désaccords. Ces six cartes illustrent une méthode de comparaison. Elles ne constituent pas une estimation des performances du projet.

### Lire les sources et essayer les interfaces

- J. Zhu et coll., *BioWeave: Weaving Thread-Based Sweat-Sensing On-Skin Interfaces*, UIST, 2023. [Projet du Hybrid Body Lab, Cornell](https://www.hybridbody.human.cornell.edu/bioweave).
- J. Ren et coll., *A wearable sensor based on janus fabric upon an electrochemical analysis platform for sweat glucose detection*, Talanta, 284, 127236, 2025. [Article](https://doi.org/10.1016/j.talanta.2024.127236).
- K. Fobelets, G. Hammour et K. Thielemans, *Knitted ECG electrodes in relaxed fitting garments*, IEEE Sensors Journal, 2023. [Article](https://doi.org/10.1109/JSEN.2023.3236723).
- Centers for Disease Control and Prevention, *Continuous Glucose Monitors*, 2025. [Principe de mesure du dispositif médical](https://www.cdc.gov/diabetes/treatment/continuous-glucose-monitors.html).
- K. D. Tran et K. P. Tran, *Sampling disagreements to audit changes in textile specification recovery*, manuscrit soumis, 2026. Logiciel associé : *TEX-KNOW: Testable Experiments & Knowledge*. [Dépôt de réplication](https://github.com/kimphuctran/TEX-KNOW) et [atelier public](https://kimphuctran.github.io/TEX-KNOW/).
- Pour refaire les deux exercices sur banc avec les conditions de votre choix, ouvrir [le banc de textiles de santé](https://kimphuctran.github.io/algorithmic-thinking/ensait/labo/texsante.html). Le [studio de la manchette](https://kimphuctran.github.io/algorithmic-thinking/ensait/labo/manchette.html) relie ensuite les résultats de conception de la maille, de la piste conductrice et de l’approvisionnement.
