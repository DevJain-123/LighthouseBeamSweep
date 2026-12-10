import pygame
import math
import sys

pygame.init()
WIDTH, HEIGHT = 600, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Lighthouse Beam Sweep [Pygame]")
clock = pygame.time.Clock()

angle = 0
beam_width = 30  # degrees

font = pygame.font.SysFont("Segoe UI", 16)

running = True
while running:
    screen.fill((15, 23, 42))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP: beam_width = min(60, beam_width + 5)
            elif event.key == pygame.K_DOWN: beam_width = max(10, beam_width - 5)

    angle = (angle + 2) % 360

    # Draw Lighthouse Tower at Center
    lx, ly = WIDTH // 2, HEIGHT // 2
    pygame.draw.rect(screen, (241, 245, 249), (lx - 15, ly - 30, 30, 60))

    # Draw Sweeping Beam
    rad = math.radians(angle)
    bx = lx + int(200 * math.cos(rad))
    by = ly + int(200 * math.sin(rad))
    pygame.draw.line(screen, (254, 240, 138), (lx, ly), (bx, by), 4)

    txt = font.render(f"Beam Width: {beam_width} deg (Use Up/Down keys to adjust beam width)", True, (241, 245, 249))
    screen.blit(txt, (16, 16))

    pygame.display.flip()
    clock.tick(60)
