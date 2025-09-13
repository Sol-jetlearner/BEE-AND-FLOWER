import pgzrun
import random
WIDTH=500
HEIGHT=500
TITLE="Bumblebee and the flower."
gameover=False

bee=Actor("bee")
bee.pos=250,250
flower=Actor("flower")
flower.pos=300,300
score=0
def draw():
    screen.blit("background",(0,0))
    bee.draw()
    flower.draw()
    screen.draw.text("Score:"+str(score),color="light blue",topleft=(10,10))
    if gameover:
        screen.fill("black")
        screen.draw.text("Time is up!!!  Your final score is "+str(score),midtop=(WIDTH/2,10),fontsize=35,color="red")
def update ():
    global score
    if keyboard.a:
        bee.x-=10
    if keyboard.d:
        bee.x+=10
    if keyboard.w:
        bee.y-=10
    if keyboard.s:
        bee.y+=10
    flowercollecter=bee.colliderect(flower)
    if flowercollecter:
        score+=10
        flower.x=random.randint(50,450)
        flower.y=random.randint(50,450)

def timesup():
    global gameover
    gameover=True
clock.schedule(timesup,60.0)
pgzrun.go()