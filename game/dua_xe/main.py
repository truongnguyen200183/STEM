import pygame
import config as cfg

pygame.init()

screen = pygame.display.set_mode((cfg.SCREEN_WIDTH, cfg.SCREEN_HEIGHT))
pygame.display.set_caption(cfg.NAME)

font = pygame.font.Font(None, 36)

