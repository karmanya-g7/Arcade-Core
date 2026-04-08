import pygame
import math

def draw_scanlines(screen):
    W, H = screen.get_size()
    overlay = pygame.Surface((W, H), pygame.SRCALPHA)
    for y in range(0, H, 4):
        pygame.draw.line(overlay, (0, 0, 0, 40), (0, y), (W, y))
    screen.blit(overlay, (0, 0))

def draw_vignette(screen):
    W, H = screen.get_size()
    vignette = pygame.Surface((W, H), pygame.SRCALPHA)
    for i in range(80):
        alpha = int((i / 80) ** 2 * 180)
        pygame.draw.rect(vignette, (0, 0, 0, alpha),
                         (i, i, W - 2*i, H - 2*i), 1)
    screen.blit(vignette, (0, 0))

def draw_particles(screen, particles):
    for p in particles:
        p[1] += p[2]
        if p[1] > screen.get_height():
            p[1] = 0
        pygame.draw.circle(screen, (0, 180, 120), (int(p[0]), int(p[1])), 1)