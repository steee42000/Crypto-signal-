# hearts_of_iron_clone/game/infrastructure.py

class InfrastructureManager:
    """
    Gestisce le infrastrutture di una nazione.
    """
    def __init__(self, livello_infrastrutture=5):
        """
        Inizializza il sistema delle infrastrutture.

        :param livello_infrastrutture: Livello di infrastrutture (da 1 a 10).
        """
        self.livello_infrastrutture = livello_infrastrutture
        self.fabbriche_civili = 10
        self.fabbriche_militari = 2

    def costruisci_fabbrica(self, tipo="civile"):
        """
        Aggiunge una nuova fabbrica.
        """
        if tipo == "civile":
            self.fabbriche_civili += 1
            print("Nuova fabbrica civile costruita!")
        elif tipo == "militare":
            self.fabbriche_militari += 1
            print("Nuova fabbrica militare costruita!")
        else:
            print(f"Tipo di fabbrica '{tipo}' non riconosciuto.")

    def __str__(self):
        return (f"Infrastrutture(Livello: {self.livello_infrastrutture}/10, "
                f"Fabbriche Civili: {self.fabbriche_civili}, "
                f"Fabbriche Militari: {self.fabbriche_militari})")
