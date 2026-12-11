class Chat:
    def __init__(self, nom, age, couleur,sexe,steri):
        self.__nom = nom
        self.__age = age
        self.__couleur = couleur
        self.__sexe = sexe
        self.__sterilisation = steri


    @property
    def nom (self):
        return self.__nom
    @property
    def age (self):
        return self.__age
    @property
    def couleur (self):
        return self.__couleur
    @property
    def sexe (self):
        return self.__sexe
    @property
    def sterilisation (self):
        if self.__sterilisation == True:
            return "est stérilisé"
        else:
            return "n'est pas stérilisé"
        


    def __str__(self):
        return f"Nom: {self.nom}, Age:{self.age}, couleur: {self.couleur}, sexe: {self.sexe}, {self.sterilisation}"



chat = Chat("Tom",5,"Gris","male",True)
print(chat)
    
    

        



