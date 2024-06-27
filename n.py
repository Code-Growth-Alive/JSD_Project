# Liste pour stocker les contacts (sous forme de listes)
contacts = []

# Fonction pour afficher la liste des contacts
def afficher_contacts():
    if contacts:
        print("\nListe des contacts :")
        for index, contact in enumerate(contacts):
            print(f"{index + 1}. {' '.join(contact)}")  # Affichage du nom et du prénom
    else:
        print(" Aucun contact trouvé.")

# Fonction pour ajouter un nouveau contact
def ajouter_contact():
    nouveau_nom = input("Entrez le nom du contact : ")
    nouveau_prenom = input("Entrez le prénom du contact : ")
    contacts.append([nouveau_nom, nouveau_prenom])  # Ajouter à la liste
    print("Contact ajouté avec succès !")

# Fonction pour supprimer un contact
def supprimer_contact():
    if contacts:
        afficher_contacts()
        index_a_supprimer = int(input("Entrez le numéro du contact à supprimer : ")) - 1
        if 0 <= index_a_supprimer < len(contacts):
            del contacts[index_a_supprimer]
            print("Contact supprimé avec succès !")
        else:
            print("Numéro de contact invalide.")
    else:
        print("Aucun contact trouvé.")

# Fonction pour rechercher un contact
def rechercher_contact():
    if contacts:
        nom_recherche = input("Entrez le nom du contact à rechercher : ")
        contacts_trouves = []
        for contact in contacts :
            if nom_recherche.lower() in contact[0].lower() or nom_recherche.lower() in contact[1].lower() :
                contacts_trouves.append(contact)
        if contacts_trouves:
            print(f"\nRésultat de la recherche pour '{nom_recherche}' :")
            for index, contact in enumerate(contacts_trouves):
                print(f"{index + 1}. {' '.join(contact)}")
        else:
            print(f"Aucun contact trouvé pour '{nom_recherche}'.")
    else:
        print("Aucun contact trouvé.")

def modifier_contact():
    if contacts:
        afficher_contacts()
        index_a_modifier = int(input("Entrez le numéro du contact à modifier : ")) - 1
        if 0 <= index_a_modifier < len(contacts):
            contact_a_modifier = contacts[index_a_modifier]
            print(f"\nModification du contact {' '.join(contact_a_modifier)}")
            nouveau_nom = input("Entrez le nouveau nom (ou laissez vide pour conserver) : ") or contact_a_modifier[0]
            nouveau_prenom = input("Entrez le nouveau prénom (ou laissez vide pour conserver) : ") or contact_a_modifier[1]
            contacts[index_a_modifier] = [nouveau_nom, nouveau_prenom]
            print("Contact modifié avec succès !")
        else:
            print("Numéro de contact invalide.")
    else:
        print("Aucun contact trouvé.")

# Menu principal et boucle d'exécution
while True:
    print("\nMenu Gestion de Contacts")
    print("1. Afficher la liste des contacts")
    print("2. Ajouter un nouveau contact")
    print("3. Supprimer un contact")
    print("4. Rechercher un contact")
    print("5. Modifier un contact")
    print("6. Quitter")

    choix = input("Entrez votre choix (1-6) : ")

    # Validation du choix de l'utilisateur
    if not (1 <= int(choix) <= 6):
        print("Choix invalide. Veuillez entrer un numéro entre 1 et 6.")
        continue
    choix = int(choix)

    # Traitement du choix de l'utilisateur
    if choix == 1:
        afficher_contacts()
    elif choix == 2:
        ajouter_contact()
    elif choix == 3:
        supprimer_contact()
    elif choix == 4:
        rechercher_contact()
    elif choix == 5:
        modifier_contact()
    else:
        print("Merci d'avoir utilisé l'application de gestion de contacts !")
        break