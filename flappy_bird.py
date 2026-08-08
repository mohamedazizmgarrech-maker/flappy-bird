import pygame
from sys import exit
#game vars
game_width=360
game_hight=640

#bird vars
bird_x=game_width/8
bird_y=game_hight/2
bird_width=34
bird_hight=24
class Bird(pygame.Rect) :
    def __init__(self,img):
        pygame.Rect.__init__(self,bird_x,bird_y,bird_width,bird_hight)
        self.img=img

#pipes vars
pipe_x=game_width
pipe_y=0
pipe_hight=512
pipe_width=64
class pipe(pygame.Rect):
    def __init__(self,img):
        pygame.Rect.__init__(self,pipe_x,pipe_y,pipe_hight,pipe_width)
        self.img=img
        self.passed=False
#images
backgroundImg=pygame.image.load("flappybirdbg.png")
bird_img=pygame.image.load("flappybird.png")
bird_img=pygame.transform.scale(bird_img,(bird_width,bird_hight))
toppipe_img=pygame.image.load("toppipe.png")
toppipe_img=pygame.transform.scale(toppipe_img,(pipe_width,pipe_hight))
bottompipe_img=pygame.image.load("bottompipe.png")
bottompipe_img=pygame.transform.scale(bottompipe_img,(pipe_width,pipe_hight))

#game logic
bird=Bird(bird_img)
pipes=[]

def create_pipes():
    toppipe=pipe(toppipe_img)
    pipes.append(toppipe)
    
def draw():
    window.blit(backgroundImg,(0,0))
    window.blit(bird.img,bird)

pygame.init()
window=pygame.display.set_mode((game_width,game_hight))
pygame.display.set_caption("FLAPPY BIRD")
clock=pygame.time.Clock()


while True :

    for event in pygame.event.get():
        if event.type==pygame.QUIT :
            pygame.quit()
            exit()
    draw()
    pygame.display.update()
    clock.tick(60)