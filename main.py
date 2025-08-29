import pygame
import random
import math

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gravity Sim")
icon = pygame.image.load("planet.png")
pygame.display.set_icon(icon)

# Planet
num_of_planets = 3
planet_img = []
planetX = []
planetY = []
planetVX = []
planetVY = []
planet_mass = []

for i in range(num_of_planets):
    planet_img.append(icon)
    planetX.append(random.randint(0, 500))
    planetY.append(random.randint(0, 500))
    planetVX.append(random.randint(-10, 10))
    planetVY.append(random.randint(-10, 10))
    planet_mass.append(random.randint((10**10),(10**14)))
trails = [[] for _ in range(num_of_planets)]


camX, camY = 0, 0
zoom = 1.0
def planet(x, y, i):
    drawX = (x- camX) * zoom + WIDTH // 2
    drawY = (y- camY) * zoom + HEIGHT // 2

    img = pygame.transform.scale(planet_img[i], (int(64 * zoom), int(64 * zoom)))
    screen.blit(img, (drawX, drawY))

G = 6.67 * (10 ** -11)

clock = pygame.time.Clock()
dragging = False
last_mouse_pos = (0, 0)
running = True
while running:
    dt = (clock.tick(60) / 1000.0)*100
    screen.fill((255,255,255))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEWHEEL:
            if event.y > 0:
                zoom *= 1.1
            elif event.y < 0:
                zoom /= 1.1

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            dragging = True
            last_mouse_pos = event.pos

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            dragging = False

        if event.type == pygame.MOUSEMOTION and dragging:
            new_x, new_y = event.pos

            dx = new_x - last_mouse_pos[0]
            dy = new_y - last_mouse_pos[1]

            camX -= dx / zoom
            camY -= dy / zoom

            last_mouse_pos = (new_x, new_y)

    for i in range(num_of_planets):
        planetX[i] += planetVX[i] * dt
        planetY[i] += planetVY[i] * dt

        
        trails[i].append((planetX[i]+32, planetY[i]+32))
        if len(trails[i]) > 10000:
            trails[i].pop(0)

        for tx, ty in trails[i]:
            sx = (tx - camX) * zoom + WIDTH // 2
            sy = (ty - camY) * zoom + HEIGHT // 2
            pygame.draw.circle(screen, (0, 0, 0), (int(sx), int(sy)), 1)

        planet(planetX[i], planetY[i], i)

        for j in range(i + 1, num_of_planets):
            dx = planetX[j] - planetX[i]
            dy = planetY[j] - planetY[i]
            distance = math.sqrt(dx**2 + dy**2)

            Force = (G * planet_mass[i] * planet_mass[j]) / (distance**2 + 10)
            angle = math.atan2(dy, dx)
            
            planetVX[i] += math.cos(angle) * Force / planet_mass[i] * dt
            planetVY[i] += math.sin(angle) * Force / planet_mass[i] * dt
            planetVX[j] -= math.cos(angle) * Force / planet_mass[j] * dt
            planetVY[j] -= math.sin(angle) * Force / planet_mass[j] * dt


    pygame.display.update()