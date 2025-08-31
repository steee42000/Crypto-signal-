# hearts_of_iron_clone/game/laws.py

class LawsManager:
    """
    Gestisce le leggi e le politiche di una nazione.
    """
    def __init__(self):
        """
        Inizializza il sistema delle leggi con valori di default.
        """
        # Leggi sulla coscrizione
        self.opzioni_legge_coscrizione = [
            "Volontari",
            "Coscrizione Limitata",
            "Servizio Esteso",
            "Servizio Obbligatorio"
        ]
        self.indice_legge_coscrizione = 0
        self.legge_coscrizione = self.opzioni_legge_coscrizione[self.indice_legge_coscrizione]

        # Leggi economiche (per ora non interattive)
        self.legge_economica = "Economia Civile"

    def cycle_conscription_law(self):
        """
        Passa alla legge di coscrizione successiva.
        """
        self.indice_legge_coscrizione = (self.indice_legge_coscrizione + 1) % len(self.opzioni_legge_coscrizione)
        self.legge_coscrizione = self.opzioni_legge_coscrizione[self.indice_legge_coscrizione]
        print(f"Nuova legge di coscrizione: {self.legge_coscrizione}")

    def __str__(self):
        return (f"Leggi(Coscrizione: {self.legge_coscrizione}, "
                f"Economia: {self.legge_economica})")
