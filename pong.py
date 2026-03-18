import pygame, sys, random , os

pygame.init()
clock = pygame.time.Clock()

screen_width = 600
screen_height = 500
screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Pong")

def ball_animation():
    global ball_speed_x, ball_speed_y,score_time, player_score, opponent_score
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    if ball.top <= 0 or ball.bottom >= screen_height:
        ball_speed_y *= -1

    if ball.left <= 0: 
        player_score += 1
        score_time = pygame.time.get_ticks()

    if ball.right >= screen_width:
        opponent_score += 1
        score_time = pygame.time.get_ticks()

    if ball.colliderect(player) and ball_speed_x > 0:
        if abs(ball.right - player.left) < 10:
            ball_speed_x *= -1
        elif abs(ball.bottom - player.top) < 10:
            ball_speed_y *= -1
        elif abs(ball.top - player.bottom) < 10:
            ball_speed_y *= -1
    if ball.colliderect(opponent) and ball_speed_x < 0:
        if abs(ball.right - opponent.left) < 10:
            ball_speed_x *= -1
        elif abs(ball.top - opponent.bottom) < 10:
            ball_speed_y *= -1

def player_animation():
    player.y += player_speed
    if player.top <= 0:
        player.top = 0
    if player.bottom >= screen_height:
        player.bottom = screen_height
def opponent_animation():
    if ball.x < screen_width/2:
        if opponent.top < ball.y:
            opponent.top += opponent_speed
        if opponent.bottom > ball.y:
            opponent.bottom -= opponent_speed
        if opponent.top <= 0:
            opponent.top = 0
        if opponent.bottom >= screen_height:
            opponent.bottom = screen_height
def ball_restart():
    global ball_speed_x, ball_speed_y, score_time

    current_time = pygame.time.get_ticks()
    ball.center = (screen_width/2,screen_height/2)

    if current_time - score_time < 700:
        number_three = game_font.render("3",False, light_grey)
        screen.blit(number_three,(screen_width/2 - 10, screen_height/2 + 50))
    if 700 < current_time - score_time < 1400:
        number_two = game_font.render("2",False, light_grey)
        screen.blit(number_two,(screen_width/2 - 10, screen_height/2 + 50))
    if 1400 < current_time - score_time < 2100:
        number_one = game_font.render("1", False, light_grey)
        screen.blit(number_one,(screen_width/2 - 10, screen_height/2 + 50))
    
    if current_time - score_time < 2100:
        ball_speed_x, ball_speed_y = 0,0
    else :
        ball_speed_y = 7 * random.choice((1,-1))
        ball_speed_x = 7 * random.choice((1,-1))
        score_time = None

#Games Rectangles
ball = pygame.Rect(screen_width/2 - 10,screen_height/2 - 10,10,10)
player = pygame.Rect(screen_width - 10,screen_height/2 - 70, 5, 70)
opponent = pygame.Rect(4, screen_height/2 - 70, 5, 70)
border_up = pygame.Rect(0,0,screen_width,5)
border_down = pygame.Rect(0,screen_height-5,screen_width,5)

bg_color = pygame.Color('grey12')
light_grey = (200,200,200)
justcolor = (60,53,87)

ball_speed_x = 1*random.choice((1,-1))
ball_speed_y = 1*random.choice((1,-1))
player_speed = 0
opponent_speed = 7

#Text variables
player_score = 0
opponent_score = 0
game_font = pygame.font.Font("freesansbold.ttf",20)

#Score Timer
score_time = True

#Sound


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                player_speed += 7
            if event.key == pygame.K_UP:
                player_speed -= 7
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_DOWN:
                player_speed -= 7
            if event.key == pygame.K_UP:
                player_speed += 7
        
    ball_animation()
    player_animation()
    opponent_animation()

    #Visuals
    screen.fill(bg_color)
    pygame.draw.rect(screen,light_grey,player)
    pygame.draw.rect(screen,light_grey,opponent)
    pygame.draw.ellipse(screen,light_grey,ball)
    pygame.draw.aaline(screen , light_grey, (screen_width/2,0), (screen_width/2,screen_height))
    pygame.draw.rect(screen,justcolor,border_up)
    pygame.draw.rect(screen,justcolor,border_down)

    if score_time:
        ball_restart()


    player_text = game_font.render(f"{player_score}",False,light_grey)
    screen.blit(player_text,(screen_width/2 +10,screen_height/2))

    
    player_text = game_font.render(f"{opponent_score}",False,light_grey)
    screen.blit(player_text,(screen_width/2 -20,screen_height/2))

    pygame.display.flip()
    clock.tick(60)
