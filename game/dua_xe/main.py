import pygame
import config as cfg

pygame.init()

screen = pygame.display.set_mode((cfg.SCREEN_WIDTH, cfg.SCREEN_HEIGHT))
pygame.display.set_caption(cfg.NAME)

font = pygame.font.Font(None, 36)

org_road_1 = pygame.image.load("hinh_anh/road.png")
org_road_2 = pygame.image.load("hinh_anh/road.png")

rect_road_1 = org_road_1.get_rect()
rect_road_2 = org_road_2.get_rect()

rect_road_1.center = (cfg.SCREEN_WIDTH/2, cfg.SCREEN_HEIGHT/2)
rect_road_2.center = (cfg.SCREEN_WIDTH/2, -cfg.SCREEN_HEIGHT/2)

speed = 4

running = True
clock = pygame.time.Clock()

while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(cfg.BLACK)

    # road_1
    rect_road_1.y = rect_road_1.y + speed
    if rect_road_1.y > cfg.SCREEN_HEIGHT:
        rect_road_1.y = -cfg.SCREEN_HEIGHT + 4

    # road_2
    rect_road_2.y = rect_road_2.y + speed
    if rect_road_2.y > cfg.SCREEN_HEIGHT:
        rect_road_2.y = -cfg.SCREEN_HEIGHT + 4

    # show
    screen.blit(org_road_1, rect_road_1)
    screen.blit(org_road_2, rect_road_2)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

