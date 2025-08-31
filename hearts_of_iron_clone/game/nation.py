# hearts_of_iron_clone/game/nation.py

from game.economy import EconomyManager
from game.laws import LawsManager
from game.war import WarManager
from game.infrastructure import InfrastructureManager

class Nazione:
    """
    Rappresenta una singola nazione e aggrega tutti i sistemi di gioco.
    """
    def __init__(self, nome):
        """
        Inizializza la nazione con tutti i suoi sistemi di gestione.
        """
        self.nome = nome
        self.economy = EconomyManager()
        self.laws = LawsManager()
        self.war = WarManager()
        self.infrastructure = InfrastructureManager()

    def update(self):
        """
        Aggiorna lo stato di tutti i sistemi della nazione per un tick di gioco.
        """
        # Per ora, chiameremo un metodo di update sull'economia.
        # Dovremo creare questo metodo `update_tick` in EconomyManager.
        self.economy.update_tick()

    def __str__(self):
        return f"Nazione: {self.nome}"
