import pygame
import random
import cau_hinh as ch

pygame.init()
pygame.font.init()

font = pygame.font.SysFont("Arial", 30)
font2 = pygame.font.SysFont("Bradley Hand ITC", 60)

# Create the screen
screen = pygame.display.set_mode((ch.SCREEN_WIDTH, ch.SCREEN_HEIGHT))
pygame.display.set_caption(ch.NAME)

thanh_truot = pygame.Rect(ch.SCREEN_WIDTH / 2 - (ch.TT_WIDTH / 2), ch.SCREEN_HEIGHT - 40, ch.TT_WIDTH, ch.TT_HEIGHT)
ball = pygame.Rect(ch.SCREEN_WIDTH / 2 - (ch.B_WIDTH / 2), 50, ch.B_WIDTH, ch.B_HEIGHT)

ball_speed_x = 4 * random.choice((1, -1))
ball_speed_y = 4 * random.choice((1, -1))

running = True
clock = pygame.time.Clock()

diem_so = 0
mau = 2

screen.fill(ch.BLACK)

while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if mau > 0:
        mouse_x = pygame.mouse.get_pos()[0]
        thanh_truot.centerx = mouse_x

        if thanh_truot.left <= 0:
            thanh_truot.left = 0
        if thanh_truot.right >= ch.SCREEN_WIDTH:
            thanh_truot.right = ch.SCREEN_WIDTH

        ball.x = ball.x + ball_speed_x
        ball.y = ball.y + ball_speed_y

        if ball.left <= 0 or ball.right >= ch.SCREEN_WIDTH:
            ball_speed_x = -ball_speed_x

        if ball.colliderect(thanh_truot):
            ball_speed_y = -ball_speed_y
            diem_so = diem_so + 1

            if diem_so % 5 == 0:
                if ball_speed_x > 0:
                    ball_speed_x = ball_speed_x + ch.DO_KHO
                else:
                    ball_speed_x = ball_speed_x - ch.DO_KHO

                if ball_speed_y > 0:
                    ball_speed_y = ball_speed_y + ch.DO_KHO
                else:
                    ball_speed_y = ball_speed_y - ch.DO_KHO

        if ball.top <= 0 or ball.bottom >= ch.SCREEN_HEIGHT:
            ball_speed_y = -ball_speed_y

        if ball.bottom >= ch.SCREEN_HEIGHT:
            mau = mau - 1

    # Hien thi
    screen.fill(ch.BLACK)

    if mau <= 0:
        text_xy = font2.render("You are died", True, ch.RED)  # White text
        text_rect = text_xy.get_rect(center=(ch.SCREEN_WIDTH / 2, ch.SCREEN_HEIGHT / 2))
        screen.blit(text_xy, text_rect)

    text_xy = font.render("Mau: " + str(mau), True, ch.RED)  # White text
    text_rect = text_xy.get_rect(left = 20, top = 20)
    screen.blit(text_xy, text_rect)

    text_xy = font.render("Diem: " + str(diem_so), True, ch.WHITE)  # White text
    text_rect = text_xy.get_rect(left = 20, top = 50)
    screen.blit(text_xy, text_rect)

    pygame.draw.ellipse(screen, ch.RED, ball)
    pygame.draw.rect(screen, ch.WHITE, thanh_truot)

    # Update the display
    pygame.display.flip()
    clock.tick(60)

# Quit Pygame
pygame.quit()