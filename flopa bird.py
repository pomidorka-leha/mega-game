import pygame 
import random 
pygame.init()
win= pygame.display.set_mode((400, 600))
clock= pygame.time.Clock() 

bird_x= 50
bird_y= 300
bird_radius= 15
velocity=0
gravity=00.2 
jump = -5  

pipes =[] 
gap= 250 
score =0 
font = pygame.font.SysFont( None, 36)
run = True 
while run: 
    clock.tick(60)
    win.fill((135,206,235)) 
#с обытиЯ (нажатия кнопок) 
    for e in pygame.event.get(): 
        if e.type == pygame. QUIT: 
            run = False 
        if e.type== pygame. KEYDOWN and e.key == pygame.K_SPACE: 
            velocity= jump 
 #ПТичка 
    velocity += gravity
    bird_y += velocity 
    pygame.draw.circle(win, (255,255, 255), (bird_x, int(bird_y)), bird_radius) 
 #трубы 
    if not pipes or pipes [-1][0]< 200:
         h= random.randint (100,400)
         pipes.append([400, h]) 
    new_pipes=[] 
    for x, h in pipes:
        x-= 3
        if x+ 70>0: 
            new_pipes.append( [x,h]) 
        pygame.draw.rect(win, (0,200,0), (x,0, 70, h))
        pygame. draw.rect(win, (0,200,0), (x, h + gap, 70, 600))
        if x+ 70 == bird_x: 
            score +=1
    pipes= new_pipes 
    # СТОЛкновениe
    for x, h in pipes: 
        if bird_x + bird_radius > x and bird_x- bird_radius < x + 70:
            if bird_y- bird_radius <h or bird_y+ bird_radius > h + gap: 
                run = False
                 #выход за экран 
    if bird_y> 600 or bird_y <0: 
        run = False 
# Счет 
    text = font.render(f"score: {score}", True, (255,255,255))
    win.blit(text, (10, 10)) 
    pygame.display.update()
pygame. quit()