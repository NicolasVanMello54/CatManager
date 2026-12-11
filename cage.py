class Cage:
    def __init__(self,num,piece):
        self.__num = num
        self.__piece = piece
        self.__chat =[]

    @property
    def num(self):
        return self.__num
    @property
    def piece(self):
        return self.__piece

    def ajouterUnChat(self,chat):
        
