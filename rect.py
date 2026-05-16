import pygame,random


pygame.init()
screen=pygame.display.set_mode((600,500))
pygame.display.set_caption("oops ")
#r=pygame.Rect(100,100,150,150)

class Rect:
    def __init__(self,x,y,w,h,c):
        self.x=x
        self.y=y
        self.w=w
        self.h=h
        self.c=c
    def draw(self):
        pygame.draw.rect(screen,self.c,(self.x,self.y,self.w,self.h))
while True:
    #pygame.draw.rect(screen,"red",r)
    pygame.draw.rect(screen,"white",(200,200,250,250))

    r1=Rect(50,50,100,100,"white")
    r1.draw()
    print(r1)
    pygame.display.update()