import json


def charger_donnees(chemin_fichier):
    try:
        with open(chemin_fichier, "r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def sauvegarder_donnees(chemin_fichier, matieres):
    with open(chemin_fichier, "w", encoding="utf-8") as fichier:
        json.dump(matieres, fichier, ensure_ascii=False, indent=4)


def ajouter_note(matieres, nom_matiere, valeur, coefficient):
    cle = nom_matiere.strip()
    if not cle:
        raise ValueError("Le nom de la matière ne peut pas être vide.")
    if not (0 <= valeur <= 20):
        raise ValueError("La note doit être comprise entre 0 et 20.")
    if coefficient <= 0:
        raise ValueError("Le coefficient doit être strictement positif.")
    if cle not in matieres:
        matieres[cle] = []
    matieres[cle].append({"note": valeur, "coefficient": coefficient})


def calculer_moyenne(notes):
    if not notes:
        return None
    somme_ponderee = sum(item["note"] * item["coefficient"] for item in notes)
    somme_coeffs = sum(item["coefficient"] for item in notes)
    if somme_coeffs == 0:
        return None
    return somme_ponderee / somme_coeffs


def calculer_moyenne_generale(matieres):
    moyennes = []
    for notes in matieres.values():
        moy = calculer_moyenne(notes)
        if moy is not None:
            moyennes.append(moy)
    if not moyennes:
        return None
    return sum(moyennes) / len(moyennes)


def calculer_statistiques(notes):
    if not notes:
        return None
    valeurs = [item["note"] for item in notes]
    moyenne = calculer_moyenne(notes)
    if moyenne is None:
        return None
    if moyenne >= 16:
        mention = "Très Bien"
    elif moyenne >= 14:
        mention = "Bien"
    elif moyenne >= 12:
        mention = "Assez Bien"
    elif moyenne >= 10:
        mention = "Passable"
    else:
        mention = "Insuffisant"
    return {
        "min": min(valeurs),
        "max": max(valeurs),
        "moyenne": moyenne,
        "mention": mention,
        "nombre_notes": len(valeurs),
    }


def supprimer_matiere(matieres, nom_matiere):
    cle = nom_matiere.strip()
    if cle in matieres:
        del matieres[cle]
        return True
    return False
