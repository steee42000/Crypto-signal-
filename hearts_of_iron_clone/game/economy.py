# hearts_of_iron_clone/game/economy.py

class EconomyManager:
    """
    Gestisce lo stato economico di una nazione.
    """
    def __init__(self, pil_iniziale=1000, aliquota_tasse=0.2):
        """
        Inizializza il sistema economico.

        :param pil_iniziale: Prodotto Interno Lordo (PIL) di partenza.
        :param aliquota_tasse: L'aliquota fiscale (es. 0.2 per 20%).
        """
        self.pil = pil_iniziale
        self.aliquota_tasse = aliquota_tasse
        self.tesoro = 0

    def update_tick(self):
        """
        Simula l'aggiornamento per un singolo tick di gioco (es. un giorno).
        """
        # Calcola le entrate fiscali giornaliere (annuale / 365)
        entrate_fiscali_giornaliere = (self.pil * self.aliquota_tasse) / 365
        self.tesoro += entrate_fiscali_giornaliere

        # Semplice simulazione della crescita giornaliera del PIL (più precisa)
        crescita_pil_annua = 0.02  # 2% di crescita annua
        crescita_pil_giornaliera = (1 + crescita_pil_annua)**(1/365) - 1
        self.pil *= (1 + crescita_pil_giornaliera)

    def __str__(self):
        return f"Economia(PIL: {self.pil:.2f}, Tasse: {self.aliquota_tasse*100}%, Tesoro: {self.tesoro:.2f})"
