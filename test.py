import pygame, sys, random

def reset_ball():
    global ball_speed_x, ball_speed_y
    ball.x = screen_width/2 - 10
    ball.y = random.randint(10,100)
    ball_speed_x *= random.choice([-1,1])
    ball_speed_y *= random.choice([-1,1])

def point_won(winner):
    global cpu_points, player_points

    if winner == "cpu":
        cpu_points += 1
    if winner == "player":
        player_points += 1

    score_sound.play()
    reset_ball()

def reset_game():
    global cpu_points, player_points
    global player_speed, cpu_speed
    global ball_speed_x, ball_speed_y

    cpu_points = 0
    player_points = 0

    player_speed = 0
    cpu_speed = 0

    ball.center = (screen_width/2, screen_height/2)

    ball_speed_x = 6 * random.choice((-1,1))
    ball_speed_y = 6 * random.choice((-1,1))


def animate_ball():
    global ball_speed_x, ball_speed_y
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    if ball.bottom >= screen_height or ball.top <= 0:
        ball_speed_y *= -1

    if ball.right >= screen_width:
        point_won("cpu")

    if ball.left <= 0:
        point_won("player")

    if ball.colliderect(player) or ball.colliderect(cpu):

        hit_sound.play()

        # REVERSE DIRECTION
        ball_speed_x *= -1

        # PREVENT BALL FROM STICKING
        if ball.colliderect(player):
            ball.right = player.left

        if ball.colliderect(cpu):
            ball.left = cpu.right

        # GRADUAL SPEED INCREASE
        if abs(ball_speed_x) < 10:

            if ball_speed_x > 0:
                ball_speed_x += 0.2
            else:
                ball_speed_x -= 0.2
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    
    



def animate_player():
    player.y += player_speed

    if player.top <= 0:
        player.top = 0

    if player.bottom >= screen_height:
        player.bottom = screen_height


def animate_cpu():

    global cpu_speed

    # VS CPU MODE
    if game_mode == "cpu":

        if ball.centery < cpu.centery:
            cpu.y -= 6

        if ball.centery > cpu.centery:
            cpu.y += 6

    # 2 PLAYER MODE
    elif game_mode == "multiplayer":

        cpu.y += cpu_speed

    # KEEP INSIDE SCREEN
    if cpu.top <= 0:
        cpu.top = 0

    if cpu.bottom >= screen_height:
        cpu.bottom = screen_height


pygame.init()
pygame.mixer.init()

screen_width = 1280
screen_height = 800

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("My Pong Game!")

clock = pygame.time.Clock()

ball = pygame.Rect(0,0,30,30)
ball.center = (screen_width/2, screen_height/2)

cpu = pygame.Rect(0,0,20,100)
cpu.centery = screen_height/2

player = pygame.Rect(0,0,20,100)
player.midright = (screen_width, screen_height/2)

ball_speed_x = 6
ball_speed_y = 6
player_speed = 0
cpu_speed = 0

cpu_points, player_points = 0, 0
game_active = False

game_mode = None
show_intro = True


score_font = pygame.font.Font(None, 100)
hit_sound = pygame.mixer.Sound("soundshit.wav")
score_sound = pygame.mixer.Sound("soundsscore.wav")

while True:

    # Check for events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            # INTRO SCREEN OPTIONS

            if show_intro:

                if event.key == pygame.K_1:
                    game_mode = "cpu"
                    show_intro = False

                if event.key == pygame.K_2:
                    game_mode = "multiplayer"
                    show_intro = False

            # START GAME
            elif event.key == pygame.K_RETURN:
                game_active = True


            # RIGHT PLAYER
            if event.key == pygame.K_UP:
                player_speed = -6

            if event.key == pygame.K_DOWN:
                player_speed = 6

            
            # LEFT PLAYER ONLY IN MULTIPLAYER

            if game_mode == "multiplayer":

                if event.key == pygame.K_w:
                    cpu_speed = -6

                if event.key == pygame.K_s:
                    cpu_speed = 6


        if event.type == pygame.KEYUP:

            # RIGHT PLAYER
            if event.key == pygame.K_UP:
                player_speed = 0

            if event.key == pygame.K_DOWN:
                player_speed = 0

            
            # LEFT PLAYER ONLY IN MULTIPLAYER

            if game_mode == "multiplayer":

                if event.key == pygame.K_w:
                    cpu_speed = 0

                if event.key == pygame.K_s:
                    cpu_speed = 0


    if game_active:
        # CHANGE POSITIONS
        animate_ball()
        animate_player()
        animate_cpu()

    # CLEAR SCREEN
    screen.fill((10, 10, 35))



    # INTRO SCREEN
    if show_intro:

        title_surface = score_font.render(
            "CYBERPUNK PONG",
            True,
            (0, 255, 255)
        )

        mode_surface = pygame.font.Font(None, 60).render(
            "Press 1 : VS CPU",
            True,
            "white"
        )

        multiplayer_surface = pygame.font.Font(None, 60).render(
            "Press 2 : 2 PLAYER",
            True,
            "white"
        )

        screen.blit(title_surface, (280, 200))
        screen.blit(mode_surface, (420, 350))
        screen.blit(multiplayer_surface, (390, 450))

    # START SCREEN
    elif not game_active:

        start_surface = pygame.font.Font(None, 70).render(
            "PRESS ENTER TO START",
            True,
            "white"
        )

        screen.blit(start_surface, (250, 350))



    # DRAW SCORE
    cpu_score_surface = score_font.render(str(cpu_points), True, "white")
    player_score_surface = score_font.render(str(player_points), True, "white")

    screen.blit(cpu_score_surface,(screen_width/4,20))
    screen.blit(player_score_surface,(3*screen_width/4,20))


    # WIN CONDITION
    if cpu_points == 5:

        win_surface = score_font.render("Left Player Wins!", True, "white")
        screen.blit(win_surface, (350, 350))

        pygame.display.update()
        pygame.time.delay(3000)

        pygame.quit()
        sys.exit()

    if player_points == 5:

        win_surface = score_font.render("Right Player Wins!", True, "white")
        screen.blit(win_surface, (350, 350))

        pygame.display.update()
        pygame.time.delay(3000)

        pygame.quit()
        sys.exit()


    # DRAW OBJECTS
    pygame.draw.aaline(screen,'white',(screen_width/2, 0), (screen_width/2, screen_height))

    # NEON GLOW
    glow_surface = pygame.Surface((80, 80), pygame.SRCALPHA)

    pygame.draw.circle(glow_surface, (0, 255, 255, 70), (40, 40), 40)

    screen.blit(glow_surface, (ball.x - 25, ball.y - 25))

    # MAIN BALL
    pygame.draw.ellipse(screen, (0, 255, 255), ball)
    pygame.draw.rect(screen,(180, 0, 255),cpu)
    pygame.draw.rect(screen,(255, 0, 255),player)

    # UPDATE DISPLAY
    pygame.display.update()

    clock.tick(60)
