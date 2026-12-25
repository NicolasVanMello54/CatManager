from domaine.Piece import Piece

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
    @property
    def piece(self):
        for i in self.__piece:
            return i.nom
            

    def ajouter_piece(self,piece):
        self.__piece.append(piece)


    def selection_cage_existe(self,piece,cage):
        for i in self.__piece:
            if i.nom == piece:
                liste_cage = i.num_cage()
                for j in liste_cage:
                    if j == cage:
                        return True
        else:
            return False





    