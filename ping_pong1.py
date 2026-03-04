from pygame import *
from random import randint
from time import sleep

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
    def __init__(self, player_image, player_x, player_y, player_speed, scx, scy, hit_image):
        super().__init__(player_image, player_x, player_y, player_speed, scx, scy)
        self.original_image = self.image
        self.hit_image = transform.scale(image.load(hit_image), (scx, scy))
        self.stolk = False
        self.hit_time = 0
        self.hit_vremya = 650
    
    def hit(self):
        self.stolk = True
        self.image = self.hit_image
        self.hit_time = time.get_ticks()
        
    def check(self):
        if self.stolk and time.get_ticks() - self.hit_time >= self.hit_vremya:
            self.image = self.original_image
            self.hit_time = 0
            self.stolk = False
        
    def move_right(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.x > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_s] and self.rect.x < 595:
            self.rect.y += self.speed
    
    def move_left(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_UP] and self.rect.x > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_DOWN] and self.rect.x < 595:
            self.rect.y += self.speed
        


window = display.set_mode((700, 500))
display.set_caption('Ping-Pong')
background = transform.scale(image.load('background.png'), (700, 500))
clock = time.Clock()
FPS = 60

left_racket = Player('racket.png', 50, 250, 7, 100, 200, 'racket_1.png')
right_racket = Player('racket1.png', 560, 250, 7, 100, 200, 'racket1_1.png')
ball = GameSprite('ball.png', 250, 250, 4, 50, 50)

font.init()
font1 = font.Font(None, 120)
text1 = font1.render('БАРС', True, (0, 0, 255))
text2 = font1.render('СИИИ', True, (255, 255, 255))

b_x = 3
b_y = 3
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
        left_racket.check()
        right_racket.check()

        ball.rect.x += b_x
        ball.rect.y += b_y

        if ball.rect.y <= 0 or ball.rect.y >= 500:
            b_y *= -1
        
        if sprite.collide_rect(ball, left_racket):
            b_x *= -1
            left_racket.hit()
        
        if sprite.collide_rect(ball, right_racket):
            b_x *= -1
            right_racket.hit()

        if ball.rect.x < -50:
            window.blit(text1, (250, 230))
            finish = True

        if ball.rect.x > 750:
            window.blit(text2, (250, 230))
            finish = True


        left_racket.reset()
        right_racket.reset()
        ball.reset()
    
    display.update()
    clock.tick(FPS)