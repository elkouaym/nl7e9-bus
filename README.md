# Nl7e9 Bus

Wach nel7e9 lbus tani ? Pour une personne qui descend du premier bus et doit marcher jusqu'au deuxième arrêt, cet outil choisit le premier départ encore accessible. On peut simuler un retard et voir combien de minutes il faudra attendre sur place.

## Essayer en une minute

Prérequis : Python 3.8 ou plus. Téléchargez et décompressez le projet. Ouvrez un terminal dans le dossier contenant trajet.json et lancez :

~~~sh
python3 correspondance.py trajet.json
python3 correspondance.py trajet.json --retard 4
~~~

Sous Windows, remplacez python3 par py -3. Aucun paquet supplémentaire. Les horaires sont fictifs et modifiables hors connexion.

Le premier bus arrive à 08:10. Après cinq minutes à pied, on est au deuxième arrêt à 08:15. Le départ de 08:12 est passé. Celui de 08:18 laisse trois minutes d'attente. Avec quatre minutes de retard, on arrive à 08:19 et le prochain départ est à 08:30, soit onze minutes d'attente.

## Adapter le trajet

Dans trajet.json, arrivee est l'heure prévue du premier bus, marche_min la durée entre les arrêts et departs les heures du deuxième bus dans la même direction. Une arrivée pile à l'heure du départ compte comme accessible. Pour prévoir le temps de monter, ajoutez-le à marche_min. Après minuit, écrivez 24:05 pour 00:05 le lendemain. Si la liste est épuisée, le programme le signale. Le résultat dépend des horaires saisis, sans suivi en direct.

## Inspirations et attributions

[OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner) combine transport et marche avec un serveur Java. Sa [version 2.10.0](https://github.com/opentripplanner/OpenTripPlanner/releases/tag/v2.10.0) améliore le calcul des itinéraires. Licence principale LGPL-3.0-or-later.

[Public Transport Enabler](https://github.com/schildbach/public-transport-enabler) interroge des fournisseurs d'horaires depuis Java ou Android. Voir la [modification pour Deutsche Bahn](https://github.com/schildbach/public-transport-enabler/commit/52d60eae92e49d8c1062e115ee7cadd6abdce316). Licence GPL-3.0.

Ces projets ont inspiré la question de la correspondance. Le calcul, la démonstration et le texte ont été écrits pour Nl7e9 Bus. Aucun composant tiers ajouté.
