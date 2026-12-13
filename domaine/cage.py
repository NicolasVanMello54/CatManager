class Cage:
    def __init__(self,num,piece):
        self.__num = num
        self.__chat =None

    @property
    def num(self):
        return self.__num
    @property
    def chat(self):
        return self.__chat

    def ajouterUnChat(self,chat):
        self.__chat = chat


        

        