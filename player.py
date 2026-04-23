from constants import *
from circleshape import CircleShape
import pygame
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        super().__init__(self.x, self.y, PLAYER_RADIUS)
        self.rotation = 0
        self.weapon_cooldworn = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

        self.weapon_cooldworn -= dt
    
    def move(self, dt):
        unit_vector = pygame.Vector2(0,1)-pygame.Vector2(0,0)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_speedy_vector = rotated_vector * (PLAYER_SPEED * dt)
        self.position += rotated_speedy_vector

    def shoot(self):
        if self.weapon_cooldworn <= 0:
            shot = Shot(self.position[0], self.position[1], SHOT_RADIUS)
            shot.velocity = pygame.Vector2(0, 1)
            shot.velocity = shot.velocity.rotate(self.rotation)
            shot.velocity = shot.velocity * PLAYER_SHOOT_SPEED
            self.weapon_cooldworn = PLAYER_SHOOT_COOLDOWN_SECONDS
