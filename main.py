from fonctions import (
    ajouter_note,
    calculer_moyenne,
    calculer_moyenne_generale,
)


def demander_flottant(message):
    while True:
        saisie = input(message).strip().replace(",", ".")
        try:
            return float(saisie)
        except ValueError:
            print("Erreur : veuillez saisir un nombre valide.")


def afficher_menu():
    print("\n=== Gestionnaire de Notes ===")
    print("1. Ajouter une note")
    print("2. Afficher les moyennes par matière")
    print("3. Afficher la moyenne générale")
    print("4. Quitter")


def afficher_details(matieres):
    if not matieres:
        print("Aucune note enregistrée.")
        return
    for matiere, notes in matieres.items():
        moy = calculer_moyenne(notes)
        print(f"\n--- {matiere} ---")
        for i, item in enumerate(notes, start=1):
            print(f"  Note {i} : {item['note']:.2f}/20 (coeff {item['coefficient']})")
        if moy is not None:
            print(f"  Moyenne : {moy:.2f}/20")


def main():
    matieres = {}
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            nom = input("Nom de la matière : ").strip()
            note = demander_flottant("Note (0 à 20) : ")
            coeff = demander_flottant("Coefficient (> 0) : ")
            try:
                ajouter_note(matieres, nom, note, coeff)
                print(f"Note ajoutée en {nom}.")
            except ValueError as erreur:
                print(f"Erreur : {erreur}")
        elif choix == "2":
            afficher_details(matieres)
        elif choix == "3":
            moyenne_gen = calculer_moyenne_generale(matieres)
            if moyenne_gen is None:
                print("Aucune note enregistrée.")
            else:
                print(f"Moyenne générale : {moyenne_gen:.2f}/20")
        elif choix == "4":
            print("À bientôt !")
            break
        else:
            print("Choix invalide, veuillez entrer un nombre entre 1 et 4.")


if __name__ == "__main__":
    main()
