from pygame import *


win = display.set_mode((720,480))
clock = time.Clock()
class Player():
    def __init__(self, x, y, speed,):
        self.hitbox = Rect(x,y,30,110)
        self.speed = speed

    def move(self):
        key_list = key.get_pressed()
        if key_list[K_w]:
            self.hitbox.y -= self.speed
        if key_list[K_s]:
            self.hitbox.y += self.speed
        if self.hitbox.bottom > 480:
            self.hitbox.bottom = 480
        if self.hitbox.top < 0:
            self.hitbox.top = 0
        if self.hitbox.colliderect(ball.hitbox):
            ball.speed_x = ball.speed
    def autopilot(self):
        self.hitbox.y = ball.hitbox.y
        if self.hitbox.colliderect(ball.hitbox):
            ball.speed_x = -ball.speed




class Ball():
    def __init__(self, x, y, speed):
        self.hitbox = Rect(x,y,35,35)
        self.speed = speed
        self.speed_x = speed
        self.speed_y = speed
    def move(self):
        self.hitbox.x += self.speed_x
        self.hitbox.y += self.speed_y
        if self.hitbox.top < 0:
            self.speed_y = self.speed
        if self.hitbox.bottom > 480:
            self.speed_y = -self.speed
        if self.hitbox.left < 0:
            self.speed_x = self.speed
        if self.hitbox.right > 720:
            self.speed_x = -self.speed
        
        




player1 = Player(50, 240, 3)
player2 = Player(620, 240, 3)
ball = Ball(540,360,3)
while True:
    win.fill((255, 255, 255))
    event_list = event.get()
    for e in event_list:
        if e.type == QUIT:
            exit()
    player1.move()
    draw.rect(win, (3, 28, 252), player1.hitbox)
    ball.move()
    draw.rect(win, (157, 3, 252), ball.hitbox)
    draw.rect(win, (252, 3, 3), player2.hitbox)
    player2.autopilot()
    display.update()
    clock.tick(60)