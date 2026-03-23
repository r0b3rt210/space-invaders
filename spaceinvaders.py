import pygame
import time
HEIGHT = 800
WIDTH = 1200
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("space invaders")
ship1 = pygame.image.load(r"space invaders\images\ship1.png")
ship2 = pygame.image.load(r"space invaders\images\ship2.png")
backg = pygame.image.load(r"space invaders\images\bg.png")
run = True
rtimer = 0
ytimer = 0

class Ship(pygame.sprite.Sprite):
    def __init__(self,x ,y, image,angle):
        super().__init__()
        self.image = image
        self.image = pygame.transform.scale(self.image,(100,100))
        self.image = pygame.transform.rotate(self.image , angle)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

redship = Ship(WIDTH//5 , HEIGHT//2 , ship1 , 90 )
yelship = Ship(3*WIDTH/4 , HEIGHT//2 , ship2 , -90)
shipgroup = pygame.sprite.Group()
shipgroup.add(redship)
shipgroup.add(yelship)
ybul = []
rbul = []
def update():
    for bullet in ybul:
        pygame.draw.rect(screen , "yellow", bullet , 0)
        bullet.x = bullet.x - 4
while run == True: 
    ytimer = ytimer+1
    rtimer = rtimer+1
    key_press = pygame.key.get_pressed()
    screen.blit(backg, (0,0))
    shipgroup.draw(screen)
    pygame.draw.line(screen,"white",(WIDTH/2 , HEIGHT),(WIDTH/2,0),5)
    update()
    for event in pygame.event.get():
         #shoot
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RCTRL and ytimer > 60:
                ybullet = pygame.Rect(yelship.rect.x ,yelship.rect.y + 50 , 10 , 4 )
                ybul.append(ybullet)
                ytimer = 0
                
            if event.key == pygame.K_e and rtimer > 60:
                rbullet = pygame.Rect(redship.rect.x ,redship.rect.y , 10 , 4 )
                rbul.append(rbullet)
                rtimer = 0

        if event.type == pygame.QUIT:
            run = False
    #movement for red ship
    if key_press[pygame.K_DOWN]:
       yelship.rect.y =  yelship.rect.y + 3
    if key_press[pygame.K_LEFT]:
       yelship.rect.x =  yelship.rect.x - 3
    if key_press[pygame.K_RIGHT]:
        yelship.rect.x =  yelship.rect.x + 3
    if key_press[pygame.K_UP]:
        yelship.rect.y =   yelship.rect.y - 3

    #movement for yellow ship
    if key_press[pygame.K_s]:
       redship.rect.y =  redship.rect.y + 3
    if key_press[pygame.K_w]:
        redship.rect.y = redship.rect.y - 3
    if key_press[pygame.K_d]:
        redship.rect.x = redship.rect.x + 3
    if key_press[pygame.K_a]:
       redship.rect.x =  redship.rect.x - 3
   


    #boundry
    if yelship.rect.y <= 0:
        yelship.rect.y  = 1
    if yelship.rect.y >= 700:
        yelship.rect.y  = 700
    if yelship.rect.x <= WIDTH/2:
        yelship.rect.x = WIDTH/2
    if yelship.rect.x >=1100:
        yelship.rect.x = 1100

    if redship.rect.x <= 0:
        redship.rect.x  = 0
    if redship.rect.y <= 0:
        redship.rect.y  = 0
    if redship.rect.y >= 700:
        redship.rect.y = 700
    if redship.rect.x >= 495:
        redship.rect.x  = 494

    pygame.display.update()
    
