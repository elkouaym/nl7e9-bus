import argparse
import json
import re
from pathlib import Path


def minutes(horaire):
    if not isinstance(horaire, str) or not re.fullmatch(r"[0-4][0-9]:[0-5][0-9]", horaire):
        raise ValueError("Heure attendue au format HH:MM, entre 00:00 et 47:59")
    heures, mins = map(int, horaire.split(":"))
    if heures > 47:
        raise ValueError("Dernière heure admise : 47:59")
    return 60 * heures + mins


def afficher(total):
    return f"{total // 60:02d}:{total % 60:02d}"


def main():
    parser = argparse.ArgumentParser(description="Trouver le premier départ accessible à pied.")
    parser.add_argument("trajet", type=Path, help="Fichier JSON des horaires")
    parser.add_argument("--retard", type=int, default=0, help="Retard du premier bus en minutes")
    args = parser.parse_args()
    try:
        trajet = json.loads(args.trajet.read_text(encoding="utf-8"))
        marche = trajet["marche_min"]
        if type(marche) is not int or marche < 0 or args.retard < 0:
            raise ValueError("Marche et retard doivent être des minutes entières positives ou nulles")
        pret = minutes(trajet["arrivee"]) + args.retard + marche
        if not isinstance(trajet["departs"], list):
            raise ValueError("departs doit être une liste d'heures")
        departs = sorted(minutes(h) for h in trajet["departs"])
    except (ValueError, KeyError, TypeError, OSError) as erreur:
        parser.error(str(erreur))
    print(f"Arrivée au deuxième arrêt : {afficher(pret)}")
    for depart in departs:
        if depart >= pret:
            print(f"Bus à prendre : {afficher(depart)} | Attente : {depart - pret} min")
            break
    else:
        print("Aucun départ accessible dans les horaires fournis.")


if __name__ == "__main__":
    main()
