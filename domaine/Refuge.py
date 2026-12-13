class Refuge:
    def __init__(self,nom,localisation):
        self.__nom = nom
        self.__localisation = localisation
        self.__piece =[]


    @property
    def nom(self):
        return self.__nom
    @property
    def localisation(self):
        return self.__localisation

    def piece(self,piece):
        self.__piece.append(piece)

    