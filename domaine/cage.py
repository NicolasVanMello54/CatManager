class Cage:
    def __init__(self,num,etat):
        if num <= 0:
            raise ValueError("Entrez une valeur strictement positive")
        self.__num = num
        self.__chat =None
        #etat de propreté de la cage
        self.__etat = etat

    @property
    def num(self):
        return self.__num
    @property
    def chat(self):
        return self.__chat
    @property
    def etat(self):
        return self.__etat

    def ajouterUnChat(self,chat):
        self.__chat = chat

    def changer_proprete(self,etat):
        self.__etat = etat
    @property
    def disponible(self):
        if self.__etat == "propre" and self.__chat is None:
            return True
        else:
            return False



        

        