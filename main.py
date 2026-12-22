from fonctions import (
    ajouter_note,
    calculer_moyenne_generale,
    calculer_statistiques,
    charger_donnees,
    sauvegarder_donnees,
    supprimer_matiere,
)

FICHIER_DONNEES = "notes.json"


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
    print("2. Afficher les notes et statistiques par matière")
    print("3. Afficher la moyenne générale")
    print("4. Supprimer une matière")
    print("5. Sauvegarder et quitter")


def afficher_details(matieres):
    if not matieres:
        print("Aucune note enregistrée.")
        return
    for matiere, notes in matieres.items():
        stats = calculer_statistiques(notes)
        print(f"\n--- {matiere} ---")
        for i, item in enumerate(notes, start=1):
            print(f"  Note {i} : {item['note']:.2f}/20 (coeff {item['coefficient']})")
        if stats:
            print(
                f"  Moyenne : {stats['moyenne']:.2f}/20 | "
                f"Min : {stats['min']:.2f} | "
                f"Max : {stats['max']:.2f} | "
                f"Mention : {stats['mention']}"
            )


def main():
    matieres = charger_donnees(FICHIER_DONNEES)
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
            nom = input("Nom de la matière à supprimer : ").strip()
            if supprimer_matiere(matieres, nom):
                print(f"Matière '{nom}' supprimée.")
            else:
                print(f"Matière '{nom}' introuvable.")
        elif choix == "5":
            sauvegarder_donnees(FICHIER_DONNEES, matieres)
            print("Données sauvegardées. À bientôt !")
            break
        else:
            print("Choix invalide, veuillez entrer un nombre entre 1 et 5.")


if __name__ == "__main__":
    main()
