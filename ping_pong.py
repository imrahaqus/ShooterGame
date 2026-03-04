from pygame import *
from random import randint


class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, scx, scy):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (scx, scy))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed, scx, scy):
        super().__init__(player_image, player_x, player_y, player_speed, scx, scy)

    def move_right(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[K_s] and self.rect.x < 595:
            self.rect.x += self.speed
    
    def move_left(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_UP] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[K_DOWN] and self.rect.x < 595:
            self.rect.x += self.speed
        


window = display.set_mode((700, 500))
display.set_caption('Ping-Pong')
background = transform.scale(image.load('background.png'), (700, 500))
clock = time.Clock()
FPS = 60

left_racket = Player('racket.png', 50, 250, 7, 100, 100)
right_racket = Player('racket1.png', 650, 250, 7, 100, 100)
ball = GameSprite('ball.png', 250, 250, 4, 100, 100)

b_x = 5
b_y = 5
game = True
finish = False

while game:

    for e in event.get():
        if e.type == QUIT:
            game = False
    
    if finish != True:
        window.blit(background, (0, 0))
        left_racket.move_left()
        right_racket.move_right()

        ball.rect.x += b_x
        ball.rect.y += b_y

        if ball.rect.y <= 0 or ball.rect.y >= 500:
            b_y *= -1
        
        if sprite.collide_rect(ball, left_racket) or (ball, right_racket):
            b_x *= -1

        if ball.rect.x < 0 or ball.rect.x > 700:
            ball.rect.x = 350
            ball.rect.y = 250
            b_x *= -1


        left_racket.reset()
        right_racket.reset()
        ball.reset()
    
    display.update()
    clock.tick(FPS)