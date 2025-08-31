# hearts_of_iron_clone/game/laws.py

class LawsManager:
    """
    Gestisce le leggi e le politiche di una nazione.
    """
    def __init__(self):
        """
        Inizializza il sistema delle leggi con valori di default.
        """
        self.leggi_servizio_militare = "volontari"  # es. 'volontari', 'coscrizione limitata'
        self.leggi_economiche = "economia_civile" # es. 'economia_civile', 'mobilitazione parziale'

    def imposta_legge(self, tipo_legge, valore):
        """
        Imposta una nuova legge.
        """
        if hasattr(self, tipo_legge):
            setattr(self, tipo_legge, valore)
            print(f"Nuova legge in vigore: {tipo_legge.replace('_', ' ').title()} = {valore}")
        else:
            print(f"Errore: tipo di legge '{tipo_legge}' non riconosciuto.")

    def __str__(self):
        return (f"Leggi(Servizio Militare: {self.leggi_servizio_militare}, "
                f"Economiche: {self.leggi_economiche})")
