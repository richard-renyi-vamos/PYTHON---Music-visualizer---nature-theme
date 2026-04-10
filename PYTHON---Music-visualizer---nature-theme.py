import pygame
import numpy as np
import math

# --- CONFIGURATION ---
FPS = 60
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
BG_COLOR = (15, 25, 15)  # Deep forest green
MUSIC_FILE = "your_audio_file.wav"  # MUST BE A .WAV FILE

# --- INITIALIZATION ---
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
pygame.mixer.music.load(MUSIC_FILE)
pygame.mixer.music.play()

def get_audio_data():
    """Extracts frequency data from the current audio frame."""
    # Simplified mock-up of FFT processing for demonstration
    # In a full implementation, you'd use 'scipy' or 'librosa' for real-time analysis
    s = pygame.mixer.music.get_pos() / 1000.0
    return np.random.rand(40) * (math.sin(s) + 1.5) * 100

def draw_nature_visualizer(data):
    """Draws organic 'reeds' that react to the music data."""
    num_bars = len(data)
    bar_width = SCREEN_WIDTH // num_bars
    
    for i, val in enumerate(data):
        # Calculate height with some smoothing
        height = int(val * 3)
        
        # Color gradient: Earthy browns to vibrant greens
        green_val = min(255, int(val * 2) + 50)
        color = (100, green_val, 50)
        
        # Draw the 'reed' (a rounded rectangle)
        rect_x = i * bar_width
        rect_y = SCREEN_HEIGHT - height
        
        # Adding a slight 'sway' based on frequency index
        sway = math.sin(pygame.time.get_ticks() * 0.002 + i) * 10
        
        pygame.draw.ellipse(screen, color, 
                            (rect_x + sway, rect_y, bar_width - 5, height + 100))

# --- MAIN LOOP ---
running = True
while running:
    screen.fill(BG_COLOR)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 1. Get raw frequency data
    # (Note: For high-fidelity, use the 'librosa' library to pre-analyze frequencies)
    audio_data = get_audio_data() 
    
    # 2. Render the visual elements
    draw_nature_visualizer(audio_data)
    
    # 3. Add a "canopy" glow
    glow = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    pygame.draw.circle(glow, (50, 100, 50, 30), (SCREEN_WIDTH//2, 0), 400)
    screen.blit(glow, (0,0))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
