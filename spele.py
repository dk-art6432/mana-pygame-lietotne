import pygame
import random

pygame.init()

# --- 1. IESTATĪJUMI (DROŠI MAINI ŠĪS VĒRTĪBAS!) ---


PLATUMS = 600
AUGSTUMS = 400
FONA_KRASA = (25, 30, 45)        # Tumši zils fons (R, G, B)
SPELETAJA_KRASA = (50, 200, 120) # Zaļš spēlētājs
MONETAS_KRASA = (255, 215, 0)    # Zelta monēta
TEKSTA_KRASA = (255, 255, 255)   # Balts teksts
ZEMES_KRASA = (0, 0, 0)          # Melna krāsa
ATRUMS = 5                       # Spēlētāja kustības ātrums
ZEMES_AUGSTUMS = 1
ZEMES_PLATUMS = PLATUMS
GAME_OVER = False

# --- 2. LOGA UN OBJEKTU IZVEIDE ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Monētu vācējs v0.1")
pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("Arial", 24, bold=True)
moneta_attels = pygame.image.load("sprite.png")
moneta_attels = pygame.transform.scale(moneta_attels, (40, 40))


# Spēlētājs un monēta kā taisnstūri: (x, y, platums, augstums)
speletajs = pygame.Rect(280, 0, 40, 40)
moneta = pygame.Rect(random.randint(20, PLATUMS - 45), random.randint(50, AUGSTUMS - 45), 25, 25)
zeme = pygame.Rect(0, 399, 600, 50)
punkti = 0


# --- 3. GALVENAIS SPĒLES CIKLS ---
darbojas = True
while darbojas:
    # Notikumu pārbaude (loga aizvēršana)
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    # Spēlētāja kustība
    taustini = pygame.key.get_pressed()
    if taustini[pygame.K_a] and speletajs.left > 0:
        speletajs.x -= ATRUMS
    if taustini[pygame.K_d] and speletajs.right < PLATUMS:
        speletajs.x += ATRUMS

    # Iešana uz augšu ar SPACE pogu
    if taustini[pygame.K_SPACE] and speletajs.top > 0:
        speletajs.y -= ATRUMS
    else:
        speletajs.y += ATRUMS



    # Sadursmes pārbaude: vai spēlētājs pieskārās monētai?
    if speletajs.colliderect(moneta):
        punkti += 1
        moneta.x = random.randint(20, PLATUMS - 45)
        moneta.y = random.randint(150, AUGSTUMS - 45)

    # Zīmēšana uz ekrāna
    ekrans.fill(FONA_KRASA)
    pygame.draw.rect(ekrans, SPELETAJA_KRASA, speletajs)
    pygame.draw.rect(ekrans, ZEMES_KRASA, zeme)


    teksts = fonts.render(f"Punkti: {punkti}         move:a, d, space", True, TEKSTA_KRASA)
    teksts2 = fonts.render(f"Pieskatiries zemei = zaudē", True, TEKSTA_KRASA)
    ekrans.blit(teksts, (15, 12))
    ekrans.blit(teksts2, (15, 50))
    ekrans.blit(moneta_attels, (moneta.x, moneta.y))

    pygame.display.flip()
    pulkstenis.tick(60)  # 60 kadri sekundē (FPS)
    
    
    
    # Zaudēšanas kondīcija
    if speletajs.colliderect(zeme):
        pygame.quit()


pygame.quit()