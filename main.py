from domaine.chat import Chat
from domaine.cage import Cage




b = Cage(1,"Salon")
c = Chat("felix",5,"Roux","Male",True)

b.ajouterUnChat(c)

print(b.chat.nom)