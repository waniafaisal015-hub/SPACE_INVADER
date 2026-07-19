import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
BLUE = (0, 100, 255)


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 30))
        self.image.fill(BLACK)
        # Draw spaceship
        pygame.draw.polygon(self.image, GREEN, [(20, 0), (0, 30), (40, 30)])
        pygame.draw.rect(self.image, CYAN, (15, 20, 10, 10))
        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20
        self.speed = 5
        self.shoot_delay = 500
        self.last_shot = pygame.time.get_ticks()

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed

        # Keep player on screen
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH

    def shoot(self):
        now = pygame.time.get_ticks()
        if now - self.last_shot > self.shoot_delay:
            self.last_shot = now
            return Bullet(self.rect.centerx, self.rect.top)
        return None


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, shielded=False):
        super().__init__()
        self.shielded = shielded
        self.image = pygame.Surface((35, 30))
        self.image.fill(BLACK)

        # Draw monster
        if shielded:
            # Shielded enemy - octopus-like
            pygame.draw.circle(self.image, YELLOW, (17, 15), 15)
            pygame.draw.circle(self.image, RED, (10, 12), 3)
            pygame.draw.circle(self.image, RED, (24, 12), 3)
            # Tentacles
            for i in range(5):
                pygame.draw.line(self.image, YELLOW, (5 + i * 7, 25), (5 + i * 7, 30), 2)
        else:
            # Normal enemy - alien-like
            pygame.draw.ellipse(self.image, RED, (5, 10, 25, 15))
            pygame.draw.circle(self.image, WHITE, (12, 15), 3)
            pygame.draw.circle(self.image, WHITE, (23, 15), 3)
            pygame.draw.circle(self.image, BLACK, (12, 15), 1)
            pygame.draw.circle(self.image, BLACK, (23, 15), 1)
            # Antenna
            pygame.draw.line(self.image, RED, (17, 10), (17, 5), 2)
            pygame.draw.circle(self.image, GREEN, (17, 5), 3)

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.direction = 1
        self.drop_distance = 20

    def update(self, direction_change, drop):
        if drop:
            self.rect.y += self.drop_distance
        else:
            self.rect.x += 2 * direction_change


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, enemy_bullet=False):
        super().__init__()
        self.enemy_bullet = enemy_bullet
        self.image = pygame.Surface((4, 15))
        if enemy_bullet:
            self.image.fill(RED)
        else:
            self.image.fill(CYAN)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed = -8 if not enemy_bullet else 6

    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT:
            self.kill()


class Explosion(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill(BLACK)
        pygame.draw.circle(self.image, YELLOW, (20, 20), 20)
        pygame.draw.circle(self.image, RED, (20, 20), 15)
        pygame.draw.circle(self.image, YELLOW, (20, 20), 10)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.lifetime = 10

    def update(self):
        self.lifetime -= 1
        if self.lifetime <= 0:
            self.kill()


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Space Invaders")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        self.reset_game()

    def reset_game(self):
        self.all_sprites = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.player_bullets = pygame.sprite.Group()
        self.enemy_bullets = pygame.sprite.Group()
        self.explosions = pygame.sprite.Group()

        self.player = Player()
        self.all_sprites.add(self.player)

        self.score = 0
        self.game_over = False
        self.victory = False
        self.direction = 1
        self.enemy_move_counter = 0
        self.enemy_shoot_timer = 0

        # Create enemies
        for row in range(4):
            for col in range(10):
                x = 100 + col * 60
                y = 50 + row * 50
                shielded = row >= 3
                enemy = Enemy(x, y, shielded)
                self.enemies.add(enemy)
                self.all_sprites.add(enemy)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE or event.key == pygame.K_m:
                    bullet = self.player.shoot()
                    if bullet:
                        self.player_bullets.add(bullet)
                        self.all_sprites.add(bullet)

                if self.game_over or self.victory:
                    if event.key == pygame.K_r:
                        self.reset_game()
                    elif event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                        return False
        return True

    def update(self):
        if self.game_over or self.victory:
            return

        # Update sprites
        self.player.update()
        self.player_bullets.update()
        self.enemy_bullets.update()
        self.explosions.update()

        # Enemy movement
        self.enemy_move_counter += 1
        enemy_speed = max(15, 60 - len(self.enemies) * 2)

        if self.enemy_move_counter >= enemy_speed:
            self.enemy_move_counter = 0
            direction_change = 0
            drop = False

            # Check if enemies hit edge
            for enemy in self.enemies:
                if enemy.rect.right >= SCREEN_WIDTH - 10 and self.direction == 1:
                    self.direction = -1
                    drop = True
                    break
                elif enemy.rect.left <= 10 and self.direction == -1:
                    self.direction = 1
                    drop = True
                    break

            # Update enemies
            for enemy in self.enemies:
                enemy.update(self.direction, drop)

                # Check if enemy reached bottom
                if enemy.rect.bottom >= SCREEN_HEIGHT - 50:
                    self.game_over = True

        # Enemy shooting
        self.enemy_shoot_timer += 1
        if self.enemy_shoot_timer >= 60 and len(self.enemies) > 0:
            self.enemy_shoot_timer = 0
            if random.random() < 0.3:
                shooter = random.choice(list(self.enemies))
                bullet = Bullet(shooter.rect.centerx, shooter.rect.bottom, enemy_bullet=True)
                self.enemy_bullets.add(bullet)
                self.all_sprites.add(bullet)

        # Collision detection - player bullets hit enemies
        for bullet in self.player_bullets:
            hit_enemies = pygame.sprite.spritecollide(bullet, self.enemies, False)
            if hit_enemies:
                bullet.kill()
                for enemy in hit_enemies:
                    explosion = Explosion(enemy.rect.centerx, enemy.rect.centery)
                    self.explosions.add(explosion)
                    self.all_sprites.add(explosion)

                    if enemy.shielded:
                        enemy.shielded = False
                        # Recreate enemy as unshielded
                        new_enemy = Enemy(enemy.rect.x, enemy.rect.y, False)
                        enemy.kill()
                        self.enemies.add(new_enemy)
                        self.all_sprites.add(new_enemy)
                        self.score += 50
                    else:
                        enemy.kill()
                        self.score += 100

        # Collision detection - enemy bullets hit player
        if pygame.sprite.spritecollide(self.player, self.enemy_bullets, True):
            explosion = Explosion(self.player.rect.centerx, self.player.rect.centery)
            self.explosions.add(explosion)
            self.all_sprites.add(explosion)
            self.game_over = True

        # Check victory
        if len(self.enemies) == 0:
            self.victory = True

    def draw(self):
        self.screen.fill(BLACK)

        # Draw stars background
        for _ in range(50):
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            pygame.draw.circle(self.screen, WHITE, (x, y), 1)

        # Draw sprites
        self.all_sprites.draw(self.screen)

        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))

        # Draw controls
        controls = self.small_font.render("Controls: A/← Left | D/→ Right | SPACE/M Shoot", True, WHITE)
        self.screen.blit(controls, (10, SCREEN_HEIGHT - 30))

        # Draw game over or victory screen
        if self.game_over:
            game_over_text = self.font.render("GAME OVER!", True, RED)
            restart_text = self.small_font.render("Press R to Restart or Q to Quit", True, WHITE)
            self.screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 50))
            self.screen.blit(restart_text, (SCREEN_WIDTH // 2 - 180, SCREEN_HEIGHT // 2))

        if self.victory:
            victory_text = self.font.render("VICTORY!", True, GREEN)
            score_text = self.font.render(f"Final Score: {self.score}", True, YELLOW)
            restart_text = self.small_font.render("Press R to Restart or Q to Quit", True, WHITE)
            self.screen.blit(victory_text, (SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2 - 80))
            self.screen.blit(score_text, (SCREEN_WIDTH // 2 - 130, SCREEN_HEIGHT // 2 - 30))
            self.screen.blit(restart_text, (SCREEN_WIDTH // 2 - 180, SCREEN_HEIGHT // 2 + 20))

        pygame.display.flip()

    def run(self):
        # Welcome screen
        self.screen.fill(BLACK)
        welcome1 = self.font.render("SPACE INVADERS", True, GREEN)
        welcome2 = self.small_font.render("Press any key to start", True, WHITE)
        self.screen.blit(welcome1, (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(welcome2, (SCREEN_WIDTH // 2 - 130, SCREEN_HEIGHT // 2 + 20))
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                if event.type == pygame.KEYDOWN:
                    waiting = False

        # Main game loop
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()