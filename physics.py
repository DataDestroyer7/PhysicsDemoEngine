#Imports
import pygame
import random
from pygame.locals import *

def coin():
    if(random.random() > 0.5):
        return 1
    else:
        return -1

#Classes
class Physics():
    def __init__(self, scale):
        self.objects = []
        self.scale = scale
        self.kcoef = 0.6
        self.scoef = 0.8
        self.bounce = 1.5
        self.t = pygame.time.get_ticks()
        self.getTicksLastFrame = self.t
    def dt(self):
        self.t = pygame.time.get_ticks()
        self.deltaTime = (self.t - self.getTicksLastFrame) / 1000
        self.getTicksLastFrame = self.t
    def velocity(self):
        for each in self.objects:
            for force in each.forces:
                each.velx += (force.directionx * force.magnitude / each.mass) * self.deltaTime
                each.vely += (force.directiony * force.magnitude / each.mass) * self.deltaTime
            each.x += (each.velx * self.deltaTime) * self.scale
            each.kE = 0
            each.kE += (0.5 * each.mass * (each.velx * each.velx))
            each.y += (each.vely * self.deltaTime) * self.scale
            each.kE += (0.5 * each.mass * (each.vely * each.vely))
    def gravity(self, screenh):
        for each in self.objects:
            each.forces.append(Force(each, 0, 1, (9.81 * each.mass), (0, 255, 0)))
            each.pE = (each.mass * 9.81 * (screenh - each.y - each.height)/self.scale)
    def collision(self, screenw, screenh):
        for each in self.objects:
            if(each.x + each.width >= screenw):
                force = 0
                for entry in each.forces:
                    if(entry.directionx == 1):
                        force += entry.magnitude
                    if(entry.directionx == -1):
                        force -= entry.magnitude
                if(abs(each.mass * each.velx * (self.bounce - 1)) > 1):
                    each.forces.append(Force(each, -1, 0, abs(each.mass * each.velx * self.bounce)/self.deltaTime, (255, 50, 50)))
                elif(force > 0):
                    each.velx = 0
                    each.forces.append(Force(each, -1, 0, force, (255, 0, 255)))
                else:
                    each.velx = 0
                each.x = (screenw - each.width)
            if(each.y + each.height >= screenh):
                force = 0
                for entry in each.forces:
                    if(entry.directiony == 1):
                        force += entry.magnitude
                    if(entry.directiony == -1):
                        force -= entry.magnitude
                if(abs(each.mass * each.vely * (self.bounce - 1)) > 1):
                    each.forces.append(Force(each, 0, -1, abs(each.mass * each.vely * self.bounce)/self.deltaTime, (255, 50, 50)))
                elif(force > 0):
                    each.vely = 0
                    each.forces.append(Force(each, 0, -1, force, (255, 0, 255)))
                else:
                    each.vely = 0
                each.y = (screenh - each.height)
            if(each.x <= 0):
                force = 0
                for entry in each.forces:
                    if(entry.directionx == -1):
                        force += entry.magnitude
                    if(entry.directionx == 1):
                        force -= entry.magnitude
                if(abs(each.mass * each.velx * (self.bounce - 1)) > 1):
                    each.forces.append(Force(each, 1, 0, abs(each.mass * each.velx * self.bounce)/self.deltaTime, (255, 50, 50)))
                elif(force > 0):
                    each.velx = 0
                    each.forces.append(Force(each, 1, 0, force, (255, 0, 255)))
                else:
                    each.velx = 0
                each.x = 0
            if(each.y <= 0):
                force = 0
                for entry in each.forces:
                    if(entry.directiony == -1):
                        force += entry.magnitude
                    if(entry.directiony == 1):
                        force -= entry.magnitude
                if(abs(each.mass * each.vely * (self.bounce - 1)) > 1):
                    each.forces.append(Force(each, 0, 1, abs(each.mass * each.vely * self.bounce)/self.deltaTime, (255, 50, 50)))
                elif(force > 0):
                    each.vely = 0
                    each.forces.append(Force(each, 0, 1, force, (255, 0, 255)))
                else:
                    each.vely = 0
                each.y = 0
        self.normal(self.kcoef, self.scoef)
    def normal(self, kcoef, scoef):
        for each in self.objects:
            forceY = 0
            forceX = 0
            for entry in each.forces:
                if(entry.directiony == 0):
                    forceX += (entry.directionx * entry.magnitude)
                if(entry.directionx == 0):
                    forceY += (entry.directiony * entry.magnitude)
            for entry in each.forces:
                if(entry.color == (255, 0, 255) or entry.color == (255, 50, 50)):
                    directionx = 0
                    directiony = 0

                    chillValue = 1
                    if(entry.color == (255, 50, 50)):
                        temp = (self.bounce - 1)
                        chillValue = (temp/self.bounce)

                    if(entry.directiony == 0 and each.vely > 0.015):
                        directiony = -1
                        directionx = 0
                    elif(entry.directiony == 0 and each.vely < -0.015):
                        directiony = 1
                        directionx = 0
                    elif(entry.directiony == 0):
                        each.vely = 0
                    if(entry.directionx == 0 and each.velx > 0.015):
                        directiony = 0
                        directionx = -1
                    elif(entry.directionx == 0 and each.velx < -0.015):
                        directiony = 0
                        directionx = 1
                    elif(entry.directionx == 0):
                        each.velx = 0
                   
                    if(each.vely != 0 or each.velx != 0):
                        friction = Force(each, directionx, directiony, entry.magnitude * kcoef * chillValue, (0, 0, 255))
                        each.forces.append(friction)
                    elif(each.vely == 0 and abs(forceX) > 0 and abs(forceX) < abs(entry.magnitude * scoef)):
                        friction = Force(each, -forceX/abs(forceX), 0, abs(forceX), (0, 255, 255))
                        each.forces.append(friction)
                    elif(each.velx == 0 and abs(forceY) > 0 and abs(forceY) < abs(entry.magnitude * scoef)):
                        friction = Force(each, 0, -forceY/abs(forceY), abs(forceY), (0, 255, 255))
                        each.forces.append(friction)

class PhysicsRect(pygame.sprite.Sprite):
    def __init__(self, name, initX, initY, xdt, ydt, width, height, color, mass):
        super().__init__()
        self.name = name
        self.x = initX
        self.y = initY
        self.width = width
        self.height = height
        self.velx = xdt
        self.vely = ydt
        self.mass = mass
        self.kE = 0
        self.pE = 0
        self.lastFrame = 0
        self.surf = pygame.Surface((width, height))
        self.surf.fill(color)
        self.forces = []
    
    def render(self, window):
        window.blit(self.surf, (self.x, self.y))
        if(demoMode):
            offsetxpos = 0
            offsetypos = 0
            offsetxneg = 0
            offsetyneg = 0
            for each in self.forces:
                if(each.directionx == 1):
                    each.render(window, offsetxpos)
                    offsetxpos += each.magnitude
                if(each.directionx == -1):
                    each.render(window, offsetxneg)
                    offsetxneg -= each.magnitude
                if(each.directiony == 1):
                    each.render(window, offsetypos)
                    offsetypos += each.magnitude
                if(each.directiony == -1):
                    each.render(window, offsetyneg)
                    offsetyneg -= each.magnitude

class Force(pygame.sprite.Sprite):
    def __init__(self, parent, directionx, directiony, magnitude, color):
        self.parent = parent
        self.x = 0
        self.y = 0
        self.directionx = directionx
        self.directiony = directiony
        self.magnitude = magnitude
        self.color = color
        if(directionx == 0):
            self.width = 4
            self.height = self.magnitude
            if(directiony == -1):
                self.y -= (self.magnitude - self.parent.height)
        if(directiony == 0):
            self.height = 4
            self.width = self.magnitude
            if(directionx == -1):
                self.x -= (self.magnitude - self.parent.width)
        self.surf = pygame.Surface((self.width, self.height))
        self.surf.fill(color)

    def render(self, window, offset):
        if(self.directionx == 0):
            window.blit(self.surf, (self.x + self.parent.x + self.parent.width/2 - self.width/2, offset + self.y + self.parent.y + self.parent.height/2 * self.directiony - self.height/2 * self.directionx))
        if(self.directiony == 0):
            window.blit(self.surf, (offset + self.x + self.parent.x + self.parent.width/2 * self.directionx, + self.parent.y + self.parent.height/2 * self.directiony + self.parent.height/2 - self.height/2))

#Initialization
pygame.init()  # Init Pygame
pygame.display.set_caption('Physics')
phys = Physics(50)

screenwidth = 800
screenheight = 600
win = pygame.display.set_mode((screenwidth, screenheight)) # Game window 800x600

forceX = 50
forceY = 50

energyLastFrame = 0
applied = 0
radiated = 0

demoMode = True

phys.objects.append(PhysicsRect("player", 10, 10, 0, 0, 25, 25, (255, 0, 0), 3))

def party():
    for i in range(0, 9):
        phys.objects.append(PhysicsRect(i, round(random.random() * screenwidth), round(random.random() * screenheight), round(random.random() * 10) * coin(), round(random.random() * 10) * coin(), round(random.random() * 50), round(random.random() * 50), (round(random.random() * 254), round(random.random() * 254), round(random.random() * 254)), round(random.random() * 30 + 1)))

font = pygame.font.Font('freesansbold.ttf', 32)
text = font.render('', True, (255, 255, 255))
textRect = text.get_rect()
textRect.center = (30 // 2, 30 // 2)

run = True
while run:
    for e in pygame.event.get():
        if e.type == QUIT or (e.type == KEYDOWN and e.key == K_BACKSPACE):
            run = False
        elif(e.type == KEYDOWN and e.key == K_SPACE):
            party() 
        elif(e.type == KEYDOWN and e.key == K_LSHIFT):
            demoMode = not demoMode
        elif(e.type == KEYDOWN and e.key == K_c):
            phys.kcoef += 0.1
            phys.scoef += 0.1
        elif(e.type == KEYDOWN and e.key == K_f):
            phys.kcoef -= 0.1
            phys.scoef -= 0.1
        elif(e.type == KEYDOWN and e.key == K_m):
            phys.scale += 10
        elif(e.type == KEYDOWN and e.key == K_b):
            phys.scale -= 10
        elif(e.type == KEYDOWN and e.key == K_t):
            phys.bounce += 0.1
        elif(e.type == KEYDOWN and e.key == K_y):
            phys.bounce -= 0.1

    #Begin Loop

    winsurf = pygame.Surface((screenwidth, screenheight))
    winsurf.fill((0, 0, 0))
    win.blit(winsurf, (0, 0))

    phys.dt()
    
    phys.gravity(screenheight)

    applied = 0
    radiated = 0

    pressed = pygame.key.get_pressed()
    if(pressed[pygame.K_w]):
        forceY += 20 * phys.deltaTime
    if(pressed[pygame.K_s]):
        forceY -= 20 * phys.deltaTime
    if(pressed[pygame.K_d]):
        forceX += 20 * phys.deltaTime
    if(pressed[pygame.K_a]):
        forceX -= 20 * phys.deltaTime
    for each in phys.objects:
        if(each.name == "player"):
            if pressed[pygame.K_UP]:
                each.forces.append(Force(each, 0, -1, forceY, (255, 255, 0)))
            if pressed[pygame.K_DOWN]:         
                each.forces.append(Force(each, 0, 1, forceY, (255, 255, 0)))
            if pressed[pygame.K_RIGHT]:
                each.forces.append(Force(each, 1, 0, forceX, (255, 255, 0)))
            if pressed[pygame.K_LEFT]:         
                each.forces.append(Force(each, -1, 0, forceX, (255, 255, 0)))

    phys.collision(screenwidth, screenheight)
    
    phys.velocity()

    total = 0
    for each in phys.objects:
        each.render(win)
        each.forces = []
        if(((each.kE + each.pE) - each.lastFrame) / phys.deltaTime > 0):
            applied += abs(((each.kE + each.pE) - each.lastFrame) / phys.deltaTime)
        else:
            radiated += abs(((each.kE + each.pE) - each.lastFrame) / phys.deltaTime)
        each.lastFrame = (each.kE + each.pE)
        total += each.lastFrame

    text = font.render("Applied: " + str(round(applied)) + "W", True, (255, 255, 255))
    textRect = text.get_rect()
    textRect.midleft = (screenwidth // 4, 60 // 2)
    win.blit(text, textRect) 
    text = font.render("Radiated: " + str(round(radiated)) + "W", True, (255, 255, 255))
    textRect = text.get_rect()
    textRect.midleft = (screenwidth // 4, 200 // 2)
    win.blit(text, textRect)
    text = font.render("Energy: " + str(round(total)) + "J", True, (255, 255, 255))
    textRect = text.get_rect()
    textRect.midleft = (screenwidth // 4, 340 // 2)
    win.blit(text, textRect)

    pygame.display.flip()

    #End Loop
