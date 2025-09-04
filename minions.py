import pygame,time,pyautogui
pygame.init()
W,H=pyautogui.size()
canvas=pygame.display.set_mode((W,H))
pygame.display.set_caption("minions")
bg=pygame.transform.scale(pygame.image.load("space.png"),(W,H))
minion=pygame.transform.scale(pygame.image.load("minion.png"),(70,70))
print(minion)
mx,my=W/2,H/2
while my>0 and my<H-70:
    my+=1
    canvas.blit(bg,(0,0))
    canvas.blit(minion,(mx,my))
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            pygame.quit
    if e.type==pygame.KEYDOWN:
        if e.key==pygame.K_LEFT:
            mx-=5
        if e.key==pygame.K_RIGHT:
            mx+=5
        if e.key==pygame.K_UP:
            my-=5
        if e.key==pygame.K_DOWN:
            my+=5
    pygame.display.update()
    time.sleep(0.5)
print("hello")
