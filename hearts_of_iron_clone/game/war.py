# hearts_of_iron_clone/game/war.py

class WarManager:
    """
    Gestisce gli aspetti militari e di guerra.
    """
    def __init__(self):
        """
        Inizializza il sistema di gestione della guerra.
        """
        self.in_guerra = False
        self.nemici = []
        self.unita_terrestri = 10  # Esempio: 10 divisioni

    def dichiara_guerra(self, nazione):
        """
        Dichiara guerra a un'altra nazione.
        """
        if not self.in_guerra:
            self.in_guerra = True
            self.nemici.append(nazione)
            print(f"GUERRA! Abbiamo dichiarato guerra a {nazione}.")
        else:
            print(f"Siamo già in guerra. Non possiamo dichiarare guerra a {nazione}.")

    def __str__(self):
        stato_guerra = "In Guerra" if self.in_guerra else "In Pace"
        return f"Guerra({stato_guerra}, Nemici: {self.nemici}, Unità: {self.unita_terrestri})"
