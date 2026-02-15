import pygame
import time
pygame.init()

Screen = pygame.display.set_mode((1000,500))
pygame.display.set_caption("1v1 Sim")
pygame.display.update()

R3 = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/R3.webp")

R3 = pygame.transform.scale(R3,(1000,500))
R4 = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/R6.png")
R4 = pygame.transform.scale(R4,(60,40))
R4 = pygame.transform.rotate(R4,90)
R6 = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/R6.png")
R6 = pygame.transform.scale(R6,(60,40))
R6 = pygame.transform.rotate(R6,270)


WS = 100
HS = 60


def img_add(R,O):
    Screen.blit(R3,(0,0))
    pygame.draw.rect(Screen,"black",(500,0,20,500))
    Screen.blit(R4,(R.x,R.y))
    Screen.blit(R6,(O.x,O.y))

R = pygame.Rect(750,250,WS,HS)


O = pygame.Rect(250,250,WS,HS)
























































































































































while(1):
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
    img_add(R,O)
    pygame.display.update()