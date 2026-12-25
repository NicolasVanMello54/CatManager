from domaine.Cage import Cage

class Piece:

      def __init__(self, nom):
            self.__nom = nom
            self.__cage = []
      
    
      @property
      def nom(self):
            return self.__nom

      def ajouter_cage(self,cage):
            self.__cage.append(cage)


      def num_cage(self):
            liste_num = []
            for i in self.__cage:
                  liste_num.append(i.num)

            return liste_num

          









    

