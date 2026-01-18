import pgzrun
import random
WIDTH = 600
HEIGHT = 600

spaceship = Actor("spaceship")
bombs=[]
centerx=WIDTH/2
centery=HEIGHT/2

def create_bomb():
    bomb = Actor("bomb")
    bomb.x=random.randint(70,WIDTH-70)
    bomb.y=0
    bombs.append(bomb)

def display_message(ht,st):
    screen.draw.text(ht,fontsize=60,center=(centerx,centery),color="red")
    screen.draw.text(st,fontsize=30,center=(centerx,centery+30),color="red")
score = 0

game_over=False
spaceship.pos=(450,450)

def draw():
    screen.fill("black")
    
    if game_over:
        display_message("GAME OVER!"," Try again")
        screen.draw.text("score="+str(score),fontsize=60,center=(centerx,20),color="red")
        
    else:
        spaceship.draw()
        for i in bombs:
            i.draw()
        
        screen.draw.text("score="+str(score),fontsize=60,center=(centerx,20),color="red")
def update():
        global game_over, score
        if game_over:
            return
        if keyboard.left:
            spaceship.x -= 10
            if spaceship.x<=0:
                spaceship.x=0
            
        if keyboard.right:
            spaceship.x += 10
            if spaceship.x>=WIDTH:
                spaceship.x=WIDTH
        
        for i in bombs:
            i.y+=10
            if i.colliderect(spaceship):
                game_over=True
                return
            if i.top>HEIGHT:
                bombs.remove(i)
                score+=1
clock.schedule_interval(create_bomb,1.0)
pgzrun.go()