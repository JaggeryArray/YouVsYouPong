import pygame
import random

'''
controls: keypad 4 and keypad 1
to change, go to line 84 and 86
'''

pygame.init()

#INITIALS
WIDTH, HEIGHT = 1000, 600
wndw = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("You V/S You Pong")
RunCondition = True
NoOfHitsR = NoOfHitsL = 0
Player1 = Player2 = 0
direction = [0, 1]
angle = [0, 1, 2]

#Colours
LAVENDER_BALL = (182, 169, 214)
LAVENDER_PADDLE = (136, 113, 188)
LAVENDER_BOUNDARY = (59, 44, 94)
LAVENDER_BG = (24, 18, 38)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

#Ball Location and Attribute
radius = 8
ballX, ballY = WIDTH / 2 - radius, HEIGHT / 2 - radius
BallVelX, BallVelY = 1, 1.25

#Paddle Attribute and Location
PaddleWidth, PaddleHeight = 10, 60
LeftPaddleX, LeftPaddleY = 100 - PaddleWidth / 2, HEIGHT / 2 - PaddleHeight / 2
RightPaddleX, RightPaddleY = WIDTH - (100 - PaddleWidth / 2), HEIGHT / 2 - PaddleHeight / 2
RightPaddleVel, LeftPaddleVel = 0, 0

#Boundary Attributes and Location
BoundaryWidth, BoundaryHeight = WIDTH, 10
BoundaryX, BoundaryY = 0, 0
Boundary2X, Boundary2Y = 0, 590

#SFX
sfx1 = pygame.mixer.Sound("sfx1.mp3")
sfx2 = pygame.mixer.Sound("sfx2.mp3")

oldNoOfHitsR = oldPLayer1 = 0
decision = True
dir = ang = 1
#Main loop
while RunCondition:
    wndw.fill(LAVENDER_BG)

    if NoOfHitsR > 0 or Player1 > 0:
        if NoOfHitsR != oldNoOfHitsR or Player1 != oldPLayer1:
            HitDecider = random.randint(1, 10000000)
            if HitDecider > (NoOfHitsR / (NoOfHitsR + Player1)) * 10000000:
                decision = False
            else:
                decision = True
            print("HitDecider = " + str(HitDecider) + " p(hit) = " + str((NoOfHitsR / (NoOfHitsR + Player1))) + " decision = " + str(decision))
            print("oldNoOfHitsR=" + str(oldNoOfHitsR) + " oldPLayer1=" + str(oldPLayer1) + " NoOfHitsR=" + str(NoOfHitsR) + " Player1=" + str(Player1) + "\n")
            oldPLayer1 = Player1
            oldNoOfHitsR = NoOfHitsR
    
    #Opponent paddle movement logic
    if decision == True:
        if LeftPaddleY < ballY - 50:
            LeftPaddleVel = 2
        if LeftPaddleY - PaddleHeight > ballY - 70:
            LeftPaddleVel = -2
    elif decision == False:
        if LeftPaddleY < ballY + 200:
            LeftPaddleVel = 1
        if LeftPaddleY - PaddleHeight > ballY - 200:
            LeftPaddleVel = -1

    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            RunCondition = False
        elif i.type == pygame.KEYDOWN:
            if i.key == pygame.K_KP_4:
                RightPaddleVel = -2.5
            if i.key == pygame.K_KP_1:
                RightPaddleVel = 2.5

        if i.type == pygame.KEYUP:
            RightPaddleVel = 0

    #Paddle's Movement Controls
    if LeftPaddleY >= HEIGHT - PaddleHeight - BoundaryHeight:
        LeftPaddleY = HEIGHT - PaddleHeight - BoundaryHeight
    if LeftPaddleY <= 0 + BoundaryHeight:
        LeftPaddleY = 0 + BoundaryHeight
    if RightPaddleY >= HEIGHT - PaddleHeight - BoundaryHeight:
        RightPaddleY = HEIGHT - PaddleHeight - BoundaryHeight
    if RightPaddleY <= 0 + BoundaryHeight:
        RightPaddleY = 0 + BoundaryHeight

    #Ball's Movement Controls
    if ballY <= 0 + radius + BoundaryHeight or ballY >= HEIGHT - radius - BoundaryHeight:
        BallVelY *= -1
    if ballX >= WIDTH - radius:
        Player1 += 1
        ballX, ballY = WIDTH / 2 - radius, HEIGHT / 2 - radius
        dir = random.choice(direction)
        ang = random.choice(angle)
        if dir == 0:
            if ang == 0:
                BallVelY, BallVelX = -1.5, 1.25
            if ang == 1:
                BallVelY, BallVelX = -1, 1.25
            if ang == 2:
                BallVelY, BallVelX = -1.25, 1.25
        if dir == 1:
            if ang == 0:
                BallVelY, BallVelX = 1.5, 1.25
            if ang == 1:
                BallVelY, BallVelX = 1, 1.25
            if ang == 2:
                BallVelY, BallVelX = 1.25, 1.25
        BallVelX *= -1
    if ballX <= 0 + radius:
        Player2 += 1
        ballX, ballY = WIDTH / 2 - radius, HEIGHT / 2 - radius
        dir = random.choice(direction)
        ang = random.choice(angle)
        if dir == 0:
            if ang == 0:
                BallVelY, BallVelX = -1.5, 1.25
            if ang == 1:
                BallVelY, BallVelX = -1, 1.25
            if ang == 2:
                BallVelY, BallVelX = -1.25, 1.25
        if dir == 1:
            if ang == 0:
                BallVelY, BallVelX = 1.5, 1.25
            if ang == 1:
                BallVelY, BallVelX = 1, 1.25
            if ang == 2:
                BallVelY, BallVelX = 1.25, 1.25

    #Paddle Collisions
    #Left Paddle
    if LeftPaddleX <= ballX <= LeftPaddleX + PaddleWidth:
        if LeftPaddleY <= ballY <= LeftPaddleY + PaddleHeight:
            NoOfHitsL += 1
            ballX = LeftPaddleX + PaddleWidth
            BallVelX *= -1
            sfx2.play()
    #Right Paddle
    if RightPaddleX <= ballX <= RightPaddleX + PaddleWidth:
        if RightPaddleY <= ballY <= RightPaddleY + PaddleHeight:
            NoOfHitsR += 1
            ballX = RightPaddleX
            BallVelX *= -1
            sfx1.play()

    #Movements
    ballX += BallVelX
    ballY += BallVelY
    RightPaddleY += RightPaddleVel
    LeftPaddleY += LeftPaddleVel

    #Scoreboard
    font = pygame.font.SysFont('courier new', 32)
    font2 = pygame.font.SysFont('courier new', 16)
    score = font.render(str(Player1), True, WHITE)
    wndw.blit(score, (250, 25))
    score = font.render(str(Player2), True, WHITE)
    wndw.blit(score, (725, 25))
    if NoOfHitsR == 0 and Player1 == 0:
        score = font2.render("p(hit) = ", True, WHITE)
        wndw.blit(score, (650, 60))
        score = font2.render("theoretical p(hit) = ", True, WHITE)
        wndw.blit(score, (100, 60))
    else:
        prob = (NoOfHitsR / (NoOfHitsR + Player1)) * 100
        fprob = f"{prob:.5f}"
        score = font2.render("p(hit) = " + fprob + "%", True, WHITE)
        wndw.blit(score, (650, 60))
        score = font2.render("theoretical p(hit) = " + fprob + "%", True, WHITE)
        wndw.blit(score, (100, 60))
    if NoOfHitsL == 0 and Player2 == 0:
        score = font2.render("actual p(hit) = ", True, WHITE)
        wndw.blit(score, (120, 80))
    else:
        prob = (NoOfHitsL / (NoOfHitsL + Player2)) * 100
        fprob = f"{prob:.5f}"
        score = font2.render("actual p(hit) = " + fprob + "%", True, WHITE)
        wndw.blit(score, (120, 80))

    #Objects
    pygame.draw.circle(wndw, LAVENDER_BALL, (ballX, ballY), radius)
    pygame.draw.rect(wndw, LAVENDER_PADDLE, pygame.Rect(LeftPaddleX, LeftPaddleY, PaddleWidth, PaddleHeight))
    pygame.draw.rect(wndw, LAVENDER_PADDLE, pygame.Rect(RightPaddleX, RightPaddleY, PaddleWidth, PaddleHeight))
    pygame.draw.rect(wndw, LAVENDER_BOUNDARY, pygame.Rect(BoundaryX, BoundaryY, BoundaryWidth, BoundaryHeight))
    pygame.draw.rect(wndw, LAVENDER_BOUNDARY, pygame.Rect(Boundary2X, Boundary2Y, BoundaryWidth, BoundaryHeight))

    pygame.display.update()