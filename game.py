
import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

# SCREEN SETTINGS
screen_width = 1280
screen_height = 800

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Dynamic Multiplayer Pong Game")

clock = pygame.time.Clock()

# GAME OBJECTS
ball = pygame.Rect(0, 0, 30, 30)
ball.center = (screen_width / 2, screen_height / 2)

cpu = pygame.Rect(0, 0, 20, 100)
cpu.midleft = (20, screen_height / 2)

player = pygame.Rect(0, 0, 20, 100)
player.midright = (screen_width - 20, screen_height / 2)

# SPEEDS
ball_speed_x = 6 * random.choice((1, -1))
ball_speed_y = 6 * random.choice((1, -1))

player_speed = 0
cpu_speed = 0

# SCORE
cpu_points = 0
player_points = 0

# GAME STATE
game_active = False

# FONT
score_font = pygame.font.Font(None, 100)

# SOUNDS
hit_sound = pygame.mixer.Sound("soundshit.wav")
score_sound = pygame.mixer.Sound("soundsscore.wav")


# RESET BALL
def reset_ball():
    global ball_speed_x, ball_speed_y

    ball.center = (screen_width / 2, screen_height / 2)

    ball_speed_x = 6 * random.choice((1, -1))
    ball_speed_y = 6 * random.choice((1, -1))


# POINT SYSTEM
def point_won(winner):
    global cpu_points, player_points

    if winner == "cpu":
        cpu_points += 1

    if winner == "player":
        player_points += 1

    score_sound.play()
    reset_ball()


# RESET GAME
def reset_game():
    global cpu_points, player_points
    global player_speed, cpu_speed
    global game_active

    cpu_points = 0
    player_points = 0

    player_speed = 0
    cpu_speed = 0

    game_active = False

    reset_ball()


# BALL MOVEMENT
def animate_ball():
    global ball_speed_x, ball_speed_y

    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # WALL COLLISION
    if ball.top <= 0 or ball.bottom >= screen_height:
        ball_speed_y *= -1

    # SCORING
    if ball.left <= 0:
        point_won("player")

    if ball.right >= screen_width:
        point_won("cpu")

    # PADDLE COLLISION
    if ball.colliderect(player) or ball.colliderect(cpu):

        hit_sound.play()

        ball_speed_x *= -1

        # PREVENT STICKING
        if ball.colliderect(player):
            ball.right = player.left

        if ball.colliderect(cpu):
            ball.left = cpu.right

        # SAFE SPEED INCREASE
        if abs(ball_speed_x) < 10:

            if ball_speed_x > 0:
                ball_speed_x += 0.2
            else:
                ball_speed_x -= 0.2


# PLAYER MOVEMENT
def animate_player():

    player.y += player_speed

    if player.top <= 0:
        player.top = 0

    if player.bottom >= screen_height:
        player.bottom = screen_height


# LEFT PLAYER MOVEMENT
def animate_cpu():

    cpu.y += cpu_speed

    if cpu.top <= 0:
        cpu.top = 0

    if cpu.bottom >= screen_height:
        cpu.bottom = screen_height


# MAIN GAME LOOP
while True:

    # EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # KEY PRESS
        if event.type == pygame.KEYDOWN:

            # START GAME
            if event.key == pygame.K_SPACE:
                game_active = True

            # RIGHT PLAYER
            if event.key == pygame.K_UP:
                player_speed = -8

            if event.key == pygame.K_DOWN:
                player_speed = 8

            # LEFT PLAYER
            if event.key == pygame.K_w:
                cpu_speed = -8

            if event.key == pygame.K_s:
                cpu_speed = 8

        # KEY RELEASE
        if event.type == pygame.KEYUP:

            # RIGHT PLAYER
            if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                player_speed = 0

            # LEFT PLAYER
            if event.key == pygame.K_w or event.key == pygame.K_s:
                cpu_speed = 0

    # GAME LOGIC
    if game_active:

        animate_ball()
        animate_player()
        animate_cpu()

    # BACKGROUND
    screen.fill("black")

    # START SCREEN
    if not game_active:

        start_surface = score_font.render(
            "PRESS SPACE TO START",
            True,
            "white"
        )

        screen.blit(start_surface, (180, 350))

    # SCORE DISPLAY
    cpu_score_surface = score_font.render(str(cpu_points), True, "white")
    player_score_surface = score_font.render(str(player_points), True, "white")

    screen.blit(cpu_score_surface, (screen_width / 4, 20))
    screen.blit(player_score_surface, (3 * screen_width / 4, 20))

    # WIN CONDITION
    if cpu_points == 5:

        win_surface = score_font.render(
            "LEFT PLAYER WINS!",
            True,
            "white"
        )

        screen.blit(win_surface, (250, 350))

        pygame.display.update()
        pygame.time.delay(3000)

        reset_game()

    if player_points == 5:

        win_surface = score_font.render(
            "RIGHT PLAYER WINS!",
            True,
            "white"
        )

        screen.blit(win_surface, (220, 350))

        pygame.display.update()
        pygame.time.delay(3000)

        reset_game()

    # DRAW OBJECTS
    pygame.draw.aaline(
        screen,
        "white",
        (screen_width / 2, 0),
        (screen_width / 2, screen_height)
    )

    pygame.draw.ellipse(screen, "white", ball)

    pygame.draw.rect(screen, "cyan", cpu)

    pygame.draw.rect(screen, "magenta", player)

    # UPDATE DISPLAY
    pygame.display.update()

    # FPS
    clock.tick(120)
