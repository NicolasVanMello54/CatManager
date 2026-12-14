import tkinter as tk
from domaine.Chat import Chat


class InterfaceRefuge:
    def __init__(self, refuge):
        self.__refuge = refuge

        # 1. Fenêtre principale
        self.__fenetre = tk.Tk()
        self.__fenetre.title(f"Gestion - {self.__refuge.nom}")
        self.__fenetre.geometry("450x420")

        # 2. Champs texte (Nom, Âge, Couleur)
        tk.Label(self.__fenetre, text="Nom :").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.__champ_nom = tk.Entry(self.__fenetre)
        self.__champ_nom.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(self.__fenetre, text="Âge :").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.__champ_age = tk.Entry(self.__fenetre)
        self.__champ_age.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(self.__fenetre, text="Couleur :").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.__champ_couleur = tk.Entry(self.__fenetre)
        self.__champ_couleur.grid(row=2, column=1, padx=10, pady=5)

        # 3. Choix du sexe (2 boutons radio reliés à la même variable)
        tk.Label(self.__fenetre, text="Sexe :").grid(row=3, column=0, padx=10, pady=5, sticky="w")
        self.__var_sexe = tk.StringVar(value="Mâle")
        tk.Radiobutton(self.__fenetre, text="Mâle", variable=self.__var_sexe, value="Mâle").grid(row=3, column=1, sticky="w")
        tk.Radiobutton(self.__fenetre, text="Femelle", variable=self.__var_sexe, value="Femelle").grid(row=3, column=1, sticky="e")

        # 4. Stérilisation (case à cocher)
        tk.Label(self.__fenetre, text="Stérilisé :").grid(row=4, column=0, padx=10, pady=5, sticky="w")
        self.__var_steri = tk.BooleanVar(value=False)
        tk.Checkbutton(self.__fenetre, variable=self.__var_steri).grid(row=4, column=1, sticky="w")

        # 5. Bouton de validation et label d'état
        bouton = tk.Button(self.__fenetre, text="Ajouter le chat", command=self.__ajouter_chat)
        bouton.grid(row=5, column=0, columnspan=2, pady=10)

        self.__label_statut = tk.Label(self.__fenetre, text="")
        self.__label_statut.grid(row=6, column=0, columnspan=2)

        # 6. Liste pour afficher les chats ajoutés
        self.__liste_chats = tk.Listbox(self.__fenetre, width=60)
        self.__liste_chats.grid(row=7, column=0, columnspan=2, padx=10, pady=10)

    def __ajouter_chat(self):
        nom = self.__champ_nom.get().strip()
        age_str = self.__champ_age.get().strip()
        couleur = self.__champ_couleur.get().strip()
        sexe = self.__var_sexe.get()
        steri = self.__var_steri.get()

        if not nom or not couleur:
            self.__label_statut.config(text="veuillez remplir le nom et la couleur", fg="red")
            return
        
        try:
            age = int(age_str)
        except ValueError:
            self.__label_statut.config(text="Entrez un âge valide", fg="red")
            return
        
        chat = Chat(nom,age,couleur,sexe,steri)

        self.__liste_chats.insert(tk.END, chat)
        self.__label_statut.config(text=f"le chat {nom} a été ajouté", fg="green")

        self.__champ_nom.delete(0, tk.END)
        self.__champ_age.delete(0, tk.END)
        self.__champ_couleur.delete(0,tk.END)
        self.__var_steri.set(False)





    def lancer(self):
        self.__fenetre.mainloop()