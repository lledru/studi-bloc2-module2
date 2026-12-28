
import csv
import json
from datetime import datetime, timezone

# Seuil de freinage violent : l'axe Y doit être inférieur à -2.5 m/s².
SEUIL_FREINAGE = -2.5

# Fichiers utilisés par le programme
FICHIER_CSV = "data/accelerometer_data.csv"
FICHIER_JSON = "output/daily_score.json"



def lire_donnees():

    """Lit les mesures de l'accéléromètre dans le fichier CSV."""

    mesures = []

    with open(FICHIER_CSV, "r", encoding="utf-8") as fichier:

        # Vérification du fichier vide
        contenu = fichier.read()

        if not contenu.strip():
            raise ValueError("Le fichier CSV est vide.")

        # Retour au début du fichier
        fichier.seek(0)

        lecteur = csv.DictReader(fichier)

        # Vérification de la présence de l'en-tête
        if lecteur.fieldnames is None:
            raise ValueError("Le fichier CSV est vide.")

        for ligne in lecteur:
            mesures.append({
                "timestamp": int(ligne["timestamp"]),
                "acc_y": float(ligne["acc_y"])
            })

    return mesures


def detecter_freinages(mesures):

    """Conserve les mesures dont la décélération dépasse le seuil."""

    evenements = []

    for mesure in mesures:

        print(f"Analyse {mesure}")

        if mesure["acc_y"] < SEUIL_FREINAGE:

            date_utc = datetime.fromtimestamp(
                mesure["timestamp"], tz=timezone.utc
            )

            print("FREINAGE_VIOLENT")

            evenements.append({
                "timestamp": mesure["timestamp"],
                "date_utc": date_utc.isoformat(),
                "acc_y_m_s2": mesure["acc_y"],
                "type": "FREINAGE_VIOLENT"
            })

    return evenements


def creer_score_journalier(evenements):

    """Regroupe les freinages détectés par jour (date UTC)."""

    scores = {}

    for evenement in evenements:

        jour = evenement["date_utc"][:10]

        if jour not in scores:
            scores[jour] = {
                "date": jour,
                "nombre_freinages_violents": 0,
                "evenements": []
            }

        scores[jour]["nombre_freinages_violents"] += 1
        scores[jour]["evenements"].append(evenement)

    return {
        "unite": "m/s2",
        "axe_analyse": "Y",
        "seuil_freinage": SEUIL_FREINAGE,
        "jours": list(scores.values())
    }


def main():

    try:
        # Lecture des données
        mesures = lire_donnees()

        # Détection des freinages
        evenements = detecter_freinages(mesures)

        # Calcul du score journalier
        score = creer_score_journalier(evenements)

        # Génération du fichier JSON
        with open(FICHIER_JSON, "w", encoding="utf-8") as fichier:
            json.dump(score, fichier, indent=4, ensure_ascii=False)

        print("Analyse terminée.")
        print("Nombre de freinages violents détectés :", len(evenements))
        print("Résultat enregistré dans", FICHIER_JSON)

    except FileNotFoundError:
        print("ERREUR : fichier CSV introuvable :", FICHIER_CSV)

    except ValueError:
        print("ERREUR : fichier CSV vide ou données invalides.")

    except KeyError:
        print("ERREUR : en-tête CSV absent ou incorrect.")


if __name__ == "__main__":
    main()

