import pygame
import sys

# Importa i sistemi di gioco
from game.nation import Nazione

# Initialize Pygame
pygame.init()

# Inizializza la nazione del giocatore
player_nation = Nazione("Italia")

# --- Timer per il Game Tick ---
# Crea un evento personalizzato per l'aggiornamento dei sistemi
UPDATE_SYSTEMS = pygame.USEREVENT + 1
# Imposta il timer per attivare l'evento ogni 1000ms (1 secondo)
pygame.time.set_timer(UPDATE_SYSTEMS, 1000)

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Hearts of Iron Clone")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# --- Font e UI ---
UI_FONT = pygame.font.Font(None, 28) # Usa il font di default, dimensione 28

def draw_text(surface, text, position, font, color=WHITE):
    """Funzione di supporto per disegnare testo sullo schermo."""
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, position)

def draw_ui(surface, nation):
    """Disegna l'intera interfaccia utente."""
    # Posizione di partenza per la UI in alto a sinistra
    x, y = 10, 10

    # Nome della nazione
    draw_text(surface, f"Nazione: {nation.nome}", (x, y), UI_FONT)
    y += 30 # Spazio per la riga successiva

    # Dati economici
    economy = nation.economy
    draw_text(surface, f"Tesoro: {economy.tesoro:,.2f}", (x, y), UI_FONT)
    y += 30
    draw_text(surface, f"PIL: {economy.pil:,.2f}", (x, y), UI_FONT)
    y += 30

    # Dati leggi
    laws = nation.laws
    draw_text(surface, f"Legge Coscrizione: {laws.legge_coscrizione}", (x, y), UI_FONT)


# Main game loop
running = True
while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Gestisce il tick di aggiornamento dei sistemi
        if event.type == UPDATE_SYSTEMS:
            player_nation.update()

        # Gestisce l'input del giocatore
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_l:
                player_nation.laws.cycle_conscription_law()

    # Fill the background
    screen.fill(BLACK)

    # --- Drawing code starts here ---

    # Draw the map placeholder (a simple green rectangle)
    map_color = (34, 139, 34)  # Forest Green
    # The map will be a rectangle in the middle of the screen
    map_rect = pygame.Rect(50, 50, SCREEN_WIDTH - 100, SCREEN_HEIGHT - 100)
    pygame.draw.rect(screen, map_color, map_rect)

    # Disegna l'interfaccia utente sopra tutto il resto
    draw_ui(screen, player_nation)

    # --- Drawing code ends here ---

    # Update the display
    pygame.display.flip()

# Stampa lo stato dei sistemi una volta prima di uscire (per debug)
print(f"--- STATO FINALE DI {player_nation.nome} ---")
print(player_nation.economy)
print(player_nation.laws)
print(player_nation.war)
print(player_nation.infrastructure)
print("------------------------------------")

# Quit Pygame
pygame.quit()
sys.exit()
