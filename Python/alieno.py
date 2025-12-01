from pgzero.actor import Actor
from pgzero.clock import clock
from random import randint
import pgzrun
Score = 0
TITLE = "Colpisci l'alieno"
WIDTH = 1000
HEIGHT = 1000
messaggio = ""
alieno = Actor("alieno")
meteorite = Actor("meteorite")
def draw():
    screen.clear()
    screen.blit("galassia_sfondo", (0, 0))
    alieno.draw()
    meteorite.draw()
    screen.draw.text(messaggio, center=(500, 40), fontsize=60)
    score_text = "PUNTEGGIO: " + str(Score)
    screen.draw.text(score_text, topleft=(10, 10), fontsize=40, color="white")
def piazza_alieno():
    alieno.x = randint(50, WIDTH-50)
    alieno.y = randint(50, HEIGHT-50)
    alieno.image = "alieno"
    

def piazza_meteorite():
    meteorite.x = randint(50, WIDTH-50)
    meteorite.y = randint(50, HEIGHT-50)
    meteorite.image = "meteorite"
    
def on_mouse_down(pos):
    global messaggio
    global Score
    if alieno.collidepoint(pos):
        messaggio = "Bel colpo!"
        alieno.image = "esplosione"
        Score+=1
        
    elif meteorite.collidepoint(pos):
         Score-=1
         messaggio = "Attenzione!"
    else:
        messaggio = "Mancato..."
piazza_meteorite()
piazza_alieno()
clock.schedule_interval(piazza_meteorite, 0.8)
clock.schedule_interval(piazza_alieno, 1.0)
pgzrun.go() 