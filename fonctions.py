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
