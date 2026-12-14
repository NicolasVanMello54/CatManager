from domaine.Chat import Chat
from domaine.Cage import Cage
from domaine.Refuge import Refuge
from domaine.Piece import Piece
from gui import InterfaceRefuge



refuge = Refuge("chatoune","rue Albout le mioche")

quarantaine = Piece("quarantaine")

refuge.ajouter_piece(quarantaine)

cage1 = Cage(1,"propre")

print(refuge.piece)


app = InterfaceRefuge(refuge)
app.lancer()