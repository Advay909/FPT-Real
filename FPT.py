'''
-----------------------------------------------------------------------------
Program Name: (never put your personal name or information on the Internet)
Program Description:

-----------------------------------------------------------------------------
References:

(put a link to your reference here but also add a comment in the code below where you used the reference)

-----------------------------------------------------------------------------

Additional Libraries/Extensions:

(put a list of required extensions so that the user knows that they need to download extra features)

-----------------------------------------------------------------------------

Known bugs:

(put a list of known bugs here, if you have any)

----------------------------------------------------------------------------


Program Reflection:
I think this project deserves a level XXXXXX because ...

 Level 3 Requirements Met:
• 
•  
•  
•  
•  
• 

Features Added Beyond Level 3 Requirements:
• 
•  
•  
•  
•  
• 
-----------------------------------------------------------------------------
'''



# *********SETUP**********
import pygame
import random
pygame.init()
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
running = True
bg = pygame.image.load("images/nfbg.jpg").convert_alpha()
bg = pygame.transform.scale(bg,(600,400))
button1 = pygame.image.load("images/buttonstart.png").convert_alpha()
button1 = pygame.transform.scale(button1,(80,30))
saw = pygame.image.load("images/saw01.png").convert_alpha()
frog = pygame.image.load("images/idle01.png").convert_alpha()
gravity = 1
yvel = 0
y = 300
x1 = 0
x2 = 600
speed = 2
gamestate=0
mousepressed=False
sawx=600
sawin=False
jump = True
sawsize = random.randint(32,50)
# *********GAME LOOP**********
def sawspawn(size):
    global sawx, sawin, x1, sawsize
    sawx = 600
    sawin=True
    sawsize = size
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running = False
        if event.type==pygame.MOUSEBUTTONDOWN:
            mousepressed=True
        else:
            mousepressed=False
        mx,my = pygame.mouse.get_pos()
    clock.tick(60)
    if gamestate==0:
        screen.blit(bg,(0,0))
        screen.blit(button1,(250,70))
        if mx>=250 and mx<=330:
            if my<=100 and my>=70:
                if mousepressed:
                    gamestate=1
    if gamestate==1:
        screen.blit(bg, (x1,0)) #showing the background
        screen.blit(bg,(x2,0))
        yvel-=gravity #basic gravity logic
        y = y-yvel
        screen.blit(frog,(50,y)) #showing the frog
        if y>=300:
            yvel=0
            y=300
            jump = True
        x1-=speed
        x2-=speed
        sawx-=speed #changing all the objects' y positions
        if x1<=-600:
            x1 = 600
        if x2<=-600:
            x2 = 600
        speed+=0.001 #making the saws faster
        if sawin==False: #code to check if there is already a saw on the screen or not
            if random.randint(0,100) == 50:
                sawspawn(sawsize+5)
                saw2 = pygame.transform.scale(saw,(sawsize,sawsize)) #changing the saws size
        else:
            screen.blit(saw2,(sawx,290))
            if sawx<=0:
                sawin=False
    pygame.display.flip()
    #print(y,yvel)


    # *********EVENTS**********

   
    #PUT YOUR MOUSE/KEYBOARD EVENTS HERE
    if mousepressed and jump:
        yvel += 20
        jump = False
   
    # *********GAME LOGIC**********
   
    #PUT YOUR GAME LOGIN HERE FOR EACH GAMESTATE
   
    # *********DRAW THE FRAME**********

    #PUT YOUR DRAWING, IMAGE PLACEMENT, BLIT ETC.. COMMANDS HERE FOR EACH GAMESTATE'''

    # *********SHOW THE FRAME TO THE USER**********
