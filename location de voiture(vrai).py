import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


conn = sqlite3.connect("C:/Users/Admin/Documents/Projet kenza/location de voitures(vrai).db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS utilisateurs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)""")
cursor.execute("""
    CREATE TABLE IF NOT EXISTS voitures (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    marque TEXT NOT NULL,
    modele TEXT NOT NULL,
    annee INTEGER NOT NULL,
    matricule TEXT NOT NULL,
    disponibilite TEXT NOT NULL
);
""")
cursor.execute("""
               DROP TABLE IF EXISTS locations """)


cursor.execute("""
     CREATE TABLE locations (
        voiture_id INTEGER PRIMARY KEY,       
        client_id INTEGER,     
        date_debut DATE,       
        date_fin DATE      
               )
""")

cursor.execute("""
               DROP TABLE IF EXISTS clients """)


cursor.execute("""
CREATE TABLE clients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    prenom TEXT NOT NULL,
    age INTEGER NOT NULL,
    email TEXT,
    telephone TEXT NOT NULL
)
""")


cursor.execute("""
               DROP TABLE IF EXISTS Paiements """)

cursor.execute("""
CREATE TABLE Paiements (
    client_ID INTEGER,
    montant TEXT,
    date TEXT,
    statut TEXT,
    mode_paiement TEXT
)
""")
conn.commit()


def go_to(page):
    for widget in root.winfo_children():
        widget.destroy()
    page()


def signup_page():
    def inscrire():
        username = username_entry.get()
        password = password_entry.get()
        if username and password:
            try:
                cursor.execute("INSERT INTO utilisateurs (username, password) VALUES (?, ?)", (username, password))
                conn.commit()
                messagebox.showinfo("Succès", "Inscription réussie !")
                go_to(login_page)
            except sqlite3.IntegrityError:
                messagebox.showerror("Erreur", "Nom d'utilisateur déjà pris.")
        else:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs.")

    root.title("Inscription")
    tk.Label(root, text="Inscription", font=("Arial", 24), bg="#728FCE").pack(pady=20)
    tk.Label(root, text="Nom d'utilisateur :", bg="#728FCE").pack(pady=5)
    username_entry = tk.Entry(root)
    username_entry.pack(pady=5)
    tk.Label(root, text="Mot de passe :", bg="#728FCE").pack(pady=5)
    password_entry = tk.Entry(root, show="*")
    password_entry.pack(pady=5)
    tk.Button(root, text="S'inscrire", command=inscrire, bg="#48C9B0").pack(pady=10)
    tk.Button(root, text="Retour", command=lambda: go_to(login_page), bg="#E74C3C").pack(pady=10)


def login_page():
    def connecter():
        username = username_entry.get()
        password = password_entry.get()
        cursor.execute("SELECT * FROM utilisateurs WHERE username = ? AND password = ?", (username, password))
        user = cursor.fetchone()
        if user:
            go_to(menu_page)
        else:
            messagebox.showerror("Erreur", "Nom d'utilisateur ou mot de passe incorrect.")

    root.title("Connexion")
    tk.Label(root, text="Connexion", font=("Arial", 24), bg="#728FCE").pack(pady=20)
    tk.Label(root, text="Nom d'utilisateur :", bg="#728FCE").pack(pady=5)
    username_entry = tk.Entry(root)
    username_entry.pack(pady=5)
    tk.Label(root, text="Mot de passe :", bg="#728FCE").pack(pady=5)
    password_entry = tk.Entry(root, show="*")
    password_entry.pack(pady=5)
    tk.Button(root, text="Se connecter", command=connecter, bg="#48C9B0").pack(pady=10)
    tk.Button(root, text="S'inscrire", command=lambda: go_to(signup_page), bg="#E74C3C").pack(pady=10)


def menu_page():
    root.title("QuickRide")
    tk.Label(root, text="QuickRide", font=("Racing Power DEMO", 40), bg="#728FCE").pack(pady=20)
    tk.Button(root, text="Gestion des Voitures", command=lambda: go_to(voitures_page), width=25, bg="#FFA500").pack(pady=10)
    tk.Button(root, text="Gestion des Locations", command=lambda: go_to(locations_page), width=25, bg="#FFFF00").pack(pady=10)
    tk.Button(root, text="Gestion des Clients", command=lambda: go_to(clients_page), width=25, bg="#00FF00").pack(pady=10)
    tk.Button(root, text="Gestion des Paiements", command=lambda: go_to(Paiement_page), width=25, bg="#00FA9A").pack(pady=10)
    tk.Button(root, text="Quitter l'application", command=lambda: quitter_application(), width=25, bg="red").pack(pady=10)


def voitures_page():
    root.title("Gestion des Voitures")
    tk.Label(root, text="Gestion des Voitures", font=("Arial", 24), bg="#728FCE").pack(pady=20)

    form_frame = tk.Frame(root, bg="#728FCE")
    form_frame.pack(pady=10)

    tk.Label(form_frame, text="Marque :", bg="#728FCE").grid(row=0, column=0, padx=5, pady=5)
    marque_entry = tk.Entry(form_frame)
    marque_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Modèle :", bg="#728FCE").grid(row=1, column=0, padx=5, pady=5)
    modele_entry = tk.Entry(form_frame)
    modele_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Année :", bg="#728FCE").grid(row=2, column=0, padx=5, pady=5)
    annee_entry = tk.Entry(form_frame)
    annee_entry.grid(row=2, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Matricule :", bg="#728FCE").grid(row=3, column=0, padx=5, pady=5)
    matricule_entry = tk.Entry(form_frame)
    matricule_entry.grid(row=3, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Disponibilité :", bg="#728FCE").grid(row=4, column=0, padx=5, pady=5)
    disponibilite_entry = tk.Entry(form_frame)
    disponibilite_entry.grid(row=4, column=1, padx=5, pady=5)

    def ajouter_voiture():
        marque = marque_entry.get()
        modele = modele_entry.get()
        annee = annee_entry.get()
        matricule = matricule_entry.get()
        disponibilite = disponibilite_entry.get()

        if marque and modele and annee.isdigit() and matricule and disponibilite:
            cursor.execute(
                "INSERT INTO voitures (marque, modele, annee, matricule, disponibilite) VALUES (?, ?, ?, ?, ?)",
                (marque, modele, int(annee), matricule, disponibilite)
            )
            conn.commit()
            afficher_voitures()
            marque_entry.delete(0, tk.END)
            modele_entry.delete(0, tk.END)
            annee_entry.delete(0, tk.END)
            matricule_entry.delete(0, tk.END)
            disponibilite_entry.delete(0, tk.END)
            messagebox.showinfo("Succès", "Voiture ajoutée avec succès.")
        else:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs correctement.")

    tk.Button(form_frame, text="Ajouter", command=ajouter_voiture, bg="#48C9B0").grid(row=5, column=0, columnspan=2, pady=10)

    columns = ("id", "marque", "modele", "annee", "matricule", "disponibilite")
    tree = ttk.Treeview(root, columns=columns, show="headings", height=8)
    tree.heading("id", text="ID")
    tree.heading("marque", text="Marque")
    tree.heading("modele", text="Modèle")
    tree.heading("annee", text="Année")
    tree.heading("matricule", text="Matricule")
    tree.heading("disponibilite", text="Disponibilité")
    
    tree.pack(pady=20)

    def afficher_voitures():
        for row in tree.get_children():
            tree.delete(row)
        cursor.execute("SELECT * FROM voitures")
        for voiture in cursor.fetchall():
            tree.insert("", tk.END, values=voiture)

    afficher_voitures()

    def supprimer_voiture():
        selected_item = tree.selection()
        if selected_item:
            voiture_id = tree.item(selected_item)["values"][0]
            cursor.execute("DELETE FROM voitures WHERE id = ?", (voiture_id,))
            conn.commit()
            afficher_voitures()
            messagebox.showinfo("Succès", "Voiture supprimée avec succès.")
        else:
            messagebox.showerror("Erreur", "Veuillez sélectionner une voiture à supprimer.")

    tk.Button(root, text="Supprimer", command=supprimer_voiture, bg="#E74C3C").pack(pady=10)
    tk.Button(root, text="Retour", command=lambda: go_to(menu_page), bg="#E74C3C").pack(pady=10)

def locations_page():
    root.title("Gestion des Locations")
    tk.Label(root, text="Gestion des Locations", font=("Arial", 24), bg="#728FCE").pack(pady=20)

    form_frame = tk.Frame(root, bg="#728FCE")
    form_frame.pack(pady=10)

    tk.Label(form_frame, text="ID Voiture :", bg="#728FCE").grid(row=0, column=0, padx=5, pady=5)
    voiture_id_entry = tk.Entry(form_frame)
    voiture_id_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="ID Client :", bg="#728FCE").grid(row=1, column=0, padx=5, pady=5)
    client_id_entry = tk.Entry(form_frame)
    client_id_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Date Début (YYYY-MM-DD) :", bg="#728FCE").grid(row=2, column=0, padx=5, pady=5)
    date_debut_entry = tk.Entry(form_frame)
    date_debut_entry.grid(row=2, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Date Fin (YYYY-MM-DD) :", bg="#728FCE").grid(row=3, column=0, padx=5, pady=5)
    date_fin_entry = tk.Entry(form_frame)
    date_fin_entry.grid(row=3, column=1, padx=5, pady=5)

    def ajouter_location():
        voiture_id = voiture_id_entry.get()
        client_id = client_id_entry.get()
        date_debut = date_debut_entry.get()
        date_fin = date_fin_entry.get()

        if voiture_id.isdigit() and client_id.isdigit() and date_debut and date_fin:
            cursor.execute(
                "INSERT INTO locations (voiture_id, client_id, date_debut, date_fin) VALUES (?, ?, ?, ?)",
                (int(voiture_id), int(client_id), date_debut, date_fin)
            )
            conn.commit()
            afficher_locations()
            voiture_id_entry.delete(0, tk.END)
            client_id_entry.delete(0, tk.END)
            date_debut_entry.delete(0, tk.END)
            date_fin_entry.delete(0, tk.END)
            messagebox.showinfo("Succès", "Location ajoutée avec succès.")
        else:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs correctement.")

    tk.Button(form_frame, text="Ajouter", command=ajouter_location, bg="#48C9B0").grid(row=4, column=0, columnspan=2, pady=10)

    columns = ("voiture_id", "client_id", "date_debut", "date_fin")
    tree = ttk.Treeview(root, columns=columns, show="headings", height=8)
    tree.heading("voiture_id", text="ID Voiture")
    tree.heading("client_id", text="ID Client")
    tree.heading("date_debut", text="Date Début")
    tree.heading("date_fin", text="Date Fin")

    tree.pack(pady=20)

    def afficher_locations():
        for row in tree.get_children():
            tree.delete(row)
        cursor.execute("SELECT * FROM locations")
        for location in cursor.fetchall():
            tree.insert("", tk.END, values=location)

    afficher_locations()

    def supprimer_location():
        selected_item = tree.selection()
        if selected_item:
            location_id = tree.item(selected_item)["values"][0]
            cursor.execute("DELETE FROM locations WHERE voiture_id = ?", (location_id,))
            conn.commit()
            afficher_locations()
            messagebox.showinfo("Succès", "Location supprimée avec succès.")
        else:
            messagebox.showerror("Erreur", "Veuillez sélectionner une location à supprimer.")

    tk.Button(root, text="Supprimer", command=supprimer_location, bg="#E74C3C").pack(pady=10)
    tk.Button(root, text="Retour", command=lambda: go_to(menu_page), bg="#E74C3C").pack(pady=10)

def clients_page():
    root.title("Gestion des Clients")
    tk.Label(root, text="Gestion des Clients", font=("Arial", 24), bg="#728FCE").pack(pady=20)

    form_frame = tk.Frame(root, bg="#728FCE")
    form_frame.pack(pady=10)

    tk.Label(form_frame, text="Nom :", bg="#728FCE").grid(row=0, column=0, padx=5, pady=5)
    nom_entry = tk.Entry(form_frame)
    nom_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Prénom :", bg="#728FCE").grid(row=1, column=0, padx=5, pady=5)
    prenom_entry = tk.Entry(form_frame)
    prenom_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Âge :", bg="#728FCE").grid(row=2, column=0, padx=5, pady=5)
    age_entry = tk.Entry(form_frame)
    age_entry.grid(row=2, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Email :", bg="#728FCE").grid(row=3, column=0, padx=5, pady=5)
    email_entry = tk.Entry(form_frame)
    email_entry.grid(row=3, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Téléphone :", bg="#728FCE").grid(row=4, column=0, padx=5, pady=5)
    telephone_entry = tk.Entry(form_frame)
    telephone_entry.grid(row=4, column=1, padx=5, pady=5)

    def ajouter_client():
        nom = nom_entry.get()
        prenom = prenom_entry.get()
        age = age_entry.get()
        email = email_entry.get()
        telephone = telephone_entry.get()

        if nom and prenom and age.isdigit() and telephone:
            cursor.execute(
                "INSERT INTO clients (nom, prenom, age, email, telephone) VALUES (?, ?, ?, ?, ?)",
                (nom, prenom, int(age), email, telephone)
            )
            conn.commit()
            afficher_clients()
            nom_entry.delete(0, tk.END)
            prenom_entry.delete(0, tk.END)
            age_entry.delete(0, tk.END)
            email_entry.delete(0, tk.END)
            telephone_entry.delete(0, tk.END)
            messagebox.showinfo("Succès", "Client ajouté avec succès.")
        else:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs correctement.")

    tk.Button(form_frame, text="Ajouter", command=ajouter_client, bg="#48C9B0").grid(row=5, column=0, columnspan=2, pady=10)

    columns = ("id", "nom", "prenom", "age", "email", "telephone")
    tree = ttk.Treeview(root, columns=columns, show="headings", height=8)
    tree.heading("id", text="ID")
    tree.heading("nom", text="Nom")
    tree.heading("prenom", text="Prénom")
    tree.heading("age", text="Âge")
    tree.heading("email", text="Email")
    tree.heading("telephone", text="Téléphone")

    tree.pack(pady=20)

    def afficher_clients():
        for row in tree.get_children():
            tree.delete(row)
        cursor.execute("SELECT * FROM clients")
        for client in cursor.fetchall():
            tree.insert("", tk.END, values=client)

    afficher_clients()

    def supprimer_client():
        selected_item = tree.selection()
        if selected_item:
            client_id = tree.item(selected_item)["values"][0]
            cursor.execute("DELETE FROM clients WHERE id = ?", (client_id,))
            conn.commit()
            afficher_clients()
            messagebox.showinfo("Succès", "Client supprimé avec succès.")
        else:
            messagebox.showerror("Erreur", "Veuillez sélectionner un client à supprimer.")

    tk.Button(root, text="Supprimer", command=supprimer_client, bg="#E74C3C").pack(pady=10)
    tk.Button(root, text="Retour", command=lambda: go_to(menu_page), bg="#E74C3C").pack(pady=10)

def Paiement_page():
    root.title("Gestion des Paiements")
    tk.Label(root, text="Gestion des Paiements", font=("Arial", 24), bg="#728FCE").pack(pady=20)

    form_frame = tk.Frame(root, bg="#728FCE")
    form_frame.pack(pady=10)

    tk.Label(form_frame, text="ID Client :", bg="#728FCE").grid(row=0, column=0, padx=5, pady=5)
    client_id_entry = tk.Entry(form_frame)
    client_id_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Montant :", bg="#728FCE").grid(row=1, column=0, padx=5, pady=5)
    montant_entry = tk.Entry(form_frame)
    montant_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Date (YYYY-MM-DD) :", bg="#728FCE").grid(row=2, column=0, padx=5, pady=5)
    date_entry = tk.Entry(form_frame)
    date_entry.grid(row=2, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Statut :", bg="#728FCE").grid(row=3, column=0, padx=5, pady=5)
    statut_entry = tk.Entry(form_frame)
    statut_entry.grid(row=3, column=1, padx=5, pady=5)

    tk.Label(form_frame, text="Mode de Paiement :", bg="#728FCE").grid(row=4, column=0, padx=5, pady=5)
    mode_paiement_entry = tk.Entry(form_frame)
    mode_paiement_entry.grid(row=4, column=1, padx=5, pady=5)

    def ajouter_paiement():
        client_id = client_id_entry.get()
        montant = montant_entry.get()
        date = date_entry.get()
        statut = statut_entry.get()
        mode_paiement = mode_paiement_entry.get()

        if client_id.isdigit() and montant and date and statut and mode_paiement:
            cursor.execute(
                "INSERT INTO Paiements (client_ID, montant, date, statut, mode_paiement) VALUES (?, ?, ?, ?, ?)",
                (int(client_id), montant, date, statut, mode_paiement)
            )
            conn.commit()
            afficher_paiements()
            client_id_entry.delete(0, tk.END)
            montant_entry.delete(0, tk.END)
            date_entry.delete(0, tk.END)
            statut_entry.delete(0, tk.END)
            mode_paiement_entry.delete(0, tk.END)
            messagebox.showinfo("Succès", "Paiement ajouté avec succès.")
        else:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs correctement.")

    tk.Button(form_frame, text="Ajouter", command=ajouter_paiement, bg="#48C9B0").grid(row=5, column=0, columnspan=2, pady=10)

    columns = ("client_ID", "montant", "date", "statut", "mode_paiement")
    tree = ttk.Treeview(root, columns=columns, show="headings", height=8)
    tree.heading("client_ID", text="ID Client")
    tree.heading("montant", text="Montant")
    tree.heading("date", text="Date")
    tree.heading("statut", text="Statut")
    tree.heading("mode_paiement", text="Mode de Paiement")

    tree.pack(pady=20)

    def afficher_paiements():
        for row in tree.get_children():
            tree.delete(row)
        cursor.execute("SELECT * FROM Paiements")
        for paiement in cursor.fetchall():
            tree.insert("", tk.END, values=paiement)

    afficher_paiements()

    def supprimer_paiement():
        selected_item = tree.selection()
        if selected_item:
            paiement_id = tree.item(selected_item)["values"][0]
            cursor.execute("DELETE FROM Paiements WHERE client_ID = ?", (paiement_id,))
            conn.commit()
            afficher_paiements()
            messagebox.showinfo("Succès", "Paiement supprimé avec succès.")
        else:
            messagebox.showerror("Erreur", "Veuillez sélectionner un paiement à supprimer.")

    tk.Button(root, text="Supprimer", command=supprimer_paiement, bg="#E74C3C").pack(pady=10)
    tk.Button(root, text="Retour", command=lambda: go_to(menu_page), bg="#E74C3C").pack(pady=10)

def quitter_application():
    conn.close()  # Fermer la connexion à la base de données
    root.destroy()  # Fermer l'application

if __name__ == "__main__":
    root = tk.Tk()
    root.configure(bg="#728FCE")
    root.geometry("1920x1080")  # Vous pouvez ajuster la taille de la fenêtre selon vos besoins
    login_page()
    root.mainloop()

