import pygame
import sys
import time
from datetime import datetime, timedelta
import random

# Initialize pygame
pygame.init()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (34, 139, 34)
DARK_GREEN = (0, 100, 0)
RED = (220, 20, 60)
ORANGE = (255, 140, 0)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
BLUE = (30, 144, 255)
YELLOW = (255, 215, 0)

# Screen settings
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 700
FPS = 60

class DigitalPythonGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Digital Box Python 🐍")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 28)
        
        # Snake properties
        self.snake_happiness = 100  # 0-100
        self.snake_hunger = 0  # 0-100
        self.is_angry = False
        self.snake_color = GREEN
        self.eye_color = BLACK
        
        # Feeding system
        self.feed_start_time = None
        self.feed_end_time = None
        self.can_feed = False
        self.last_fed_time = None
        self.feeding_window_active = False
        
        # Animation
        self.snake_bounce = 0
        self.bounce_direction = 1
        self.angry_shake = 0
        
        # Button
        self.button_rect = pygame.Rect(200, 620, 200, 60)
        self.button_hover = False
        
        # Schedule input mode
        self.setting_schedule = True
        self.selected_hour = 0
        self.selected_minute = 0
        self.selecting_start = True  # True = start time, False = end time
        
        # Messages
        self.message = "Set feeding schedule!"
        self.message_timer = 0
        
    def set_feeding_schedule(self, start_hour, start_minute, end_hour, end_minute):
        """Set the daily feeding schedule"""
        now = datetime.now()
        self.feed_start_time = now.replace(hour=start_hour, minute=start_minute, second=0, microsecond=0)
        self.feed_end_time = now.replace(hour=end_hour, minute=end_minute, second=0, microsecond=0)
        
        # If end time is before start time, assume it's the next day
        if self.feed_end_time < self.feed_start_time:
            self.feed_end_time += timedelta(days=1)
            
    def check_feeding_window(self):
        """Check if current time is within feeding window"""
        if self.feed_start_time is None or self.feed_end_time is None:
            return False
            
        now = datetime.now()
        current_time = now.replace(year=2000, month=1, day=1)
        start = self.feed_start_time.replace(year=2000, month=1, day=1)
        end = self.feed_end_time.replace(year=2000, month=1, day=1)
        
        # Handle crossing midnight
        if end < start:
            end += timedelta(days=1)
        if current_time < start:
            current_time += timedelta(days=1)
            
        return start <= current_time <= end
        
    def feed_snake(self):
        """Feed the snake"""
        if not self.can_feed:
            self.message = "Not feeding time yet!"
            self.message_timer = 120
            return
            
        self.snake_hunger = max(0, self.snake_hunger - 50)
        self.snake_happiness = min(100, self.snake_happiness + 20)
        self.last_fed_time = datetime.now()
        self.is_angry = False
        self.snake_color = GREEN
        self.eye_color = BLACK
        self.message = "Yum! Python is happy! 🐍"
        self.message_timer = 120
        
    def update(self):
        """Update game state"""
        current_time = datetime.now()
        
        # Check feeding window
        self.feeding_window_active = self.check_feeding_window()
        self.can_feed = self.feeding_window_active
        
        # Increase hunger over time
        if self.last_fed_time:
            time_since_fed = (current_time - self.last_fed_time).total_seconds()
            self.snake_hunger = min(100, time_since_fed / 60)  # Hunger increases every minute
        else:
            self.snake_hunger = min(100, self.snake_hunger + 0.05)
        
        # Check if snake should be angry
        if self.snake_hunger > 80 or (self.feeding_window_active and self.snake_hunger > 50):
            if not self.is_angry:
                self.is_angry = True
                self.snake_color = RED
                self.eye_color = ORANGE
                self.message = "Python is ANGRY! Feed now!"
                self.message_timer = 180
        elif self.snake_hunger < 30:
            self.is_angry = False
            self.snake_color = GREEN
            self.eye_color = BLACK
            
        # Decrease happiness if hungry
        if self.snake_hunger > 60:
            self.snake_happiness = max(0, self.snake_happiness - 0.1)
            
        # Animation updates
        self.snake_bounce += 0.1 * self.bounce_direction
        if abs(self.snake_bounce) > 10:
            self.bounce_direction *= -1
            
        if self.is_angry:
            self.angry_shake = random.randint(-5, 5)
        else:
            self.angry_shake = 0
            
        # Message timer
        if self.message_timer > 0:
            self.message_timer -= 1
            
    def draw_box(self):
        """Draw the digital box"""
        # Box border
        box_rect = pygame.Rect(50, 50, 500, 450)
        pygame.draw.rect(self.screen, LIGHT_GRAY, box_rect)
        pygame.draw.rect(self.screen, BLACK, box_rect, 4)
        
        # Digital grid pattern
        for i in range(60, 490, 40):
            pygame.draw.line(self.screen, GRAY, (i, 60), (i, 490), 1)
        for i in range(60, 490, 40):
            pygame.draw.line(self.screen, GRAY, (60, i), (540, i), 1)
            
    def draw_snake(self):
        """Draw the python snake"""
        base_x = 300 + self.angry_shake
        base_y = 250 + self.snake_bounce
        
        # Snake body (coiled)
        body_positions = [
            (0, 0), (-30, 20), (30, 20), (-50, 50), 
            (50, 50), (-30, 80), (30, 80), (0, 100)
        ]
        
        # Draw body segments
        for i, (dx, dy) in enumerate(body_positions):
            size = 40 - i * 2
            pygame.draw.circle(self.screen, self.snake_color, 
                             (int(base_x + dx), int(base_y + dy + 50)), size)
            pygame.draw.circle(self.screen, DARK_GREEN, 
                             (int(base_x + dx), int(base_y + dy + 50)), size, 2)
        
        # Snake head
        head_y = base_y - 30
        pygame.draw.ellipse(self.screen, self.snake_color, 
                           (base_x - 45, head_y - 40, 90, 80))
        pygame.draw.ellipse(self.screen, DARK_GREEN, 
                           (base_x - 45, head_y - 40, 90, 80), 3)
        
        # Eyes
        eye_offset = 8 if self.is_angry else 0
        pygame.draw.circle(self.screen, self.eye_color, (int(base_x - 20 + eye_offset), int(head_y - 10)), 10)
        pygame.draw.circle(self.screen, self.eye_color, (int(base_x + 20 - eye_offset), int(head_y - 10)), 10)
        pygame.draw.circle(self.screen, WHITE, (int(base_x - 20 + eye_offset), int(head_y - 10)), 4)
        pygame.draw.circle(self.screen, WHITE, (int(base_x + 20 - eye_offset), int(head_y - 10)), 4)
        
        # Angry eyebrows
        if self.is_angry:
            pygame.draw.line(self.screen, BLACK, (base_x - 35, head_y - 30), (base_x - 10, head_y - 20), 4)
            pygame.draw.line(self.screen, BLACK, (base_x + 35, head_y - 30), (base_x + 10, head_y - 20), 4)
            
        # Tongue (when angry)
        if self.is_angry:
            tongue_points = [
                (base_x, head_y + 35),
                (base_x - 5, head_y + 50),
                (base_x, head_y + 55),
                (base_x + 5, head_y + 50)
            ]
            pygame.draw.polygon(self.screen, RED, tongue_points)
            
    def draw_ui(self):
        """Draw UI elements"""
        # Status bars background
        pygame.draw.rect(self.screen, LIGHT_GRAY, (50, 520, 500, 80))
        pygame.draw.rect(self.screen, BLACK, (50, 520, 500, 80), 2)
        
        # Hunger bar
        hunger_text = self.font_small.render("Hunger", True, BLACK)
        self.screen.blit(hunger_text, (60, 530))
        hunger_bar_width = 200
        hunger_fill = (self.snake_hunger / 100) * hunger_bar_width
        hunger_color = GREEN if self.snake_hunger < 50 else ORANGE if self.snake_hunger < 80 else RED
        pygame.draw.rect(self.screen, LIGHT_GRAY, (140, 530, hunger_bar_width, 20))
        pygame.draw.rect(self.screen, hunger_color, (140, 530, hunger_fill, 20))
        pygame.draw.rect(self.screen, BLACK, (140, 530, hunger_bar_width, 20), 2)
        
        # Happiness bar
        happy_text = self.font_small.render("Mood", True, BLACK)
        self.screen.blit(happy_text, (60, 565))
        happy_bar_width = 200
        happy_fill = (self.snake_happiness / 100) * happy_bar_width
        happy_color = RED if self.snake_happiness < 30 else ORANGE if self.snake_happiness < 60 else GREEN
        pygame.draw.rect(self.screen, LIGHT_GRAY, (140, 565, happy_bar_width, 20))
        pygame.draw.rect(self.screen, happy_color, (140, 565, happy_fill, 20))
        pygame.draw.rect(self.screen, BLACK, (140, 565, happy_bar_width, 20), 2)
        
        # Feeding schedule display
        if self.feed_start_time and self.feed_end_time:
            schedule_text = f"Feeding: {self.feed_start_time.strftime('%H:%M')} - {self.feed_end_time.strftime('%H:%M')}"
            schedule_surf = self.font_small.render(schedule_text, True, BLUE)
            self.screen.blit(schedule_surf, (360, 530))
            
        # Time remaining
        if self.feeding_window_active:
            now = datetime.now()
            time_left = self.feed_end_time - now
            minutes_left = max(0, int(time_left.total_seconds() / 60))
            time_text = f"Time left: {minutes_left}min"
            time_surf = self.font_small.render(time_text, True, RED)
            self.screen.blit(time_surf, (360, 565))
        else:
            now = datetime.now()
            if self.feed_start_time:
                today_start = now.replace(hour=self.feed_start_time.hour, 
                                         minute=self.feed_start_time.minute, 
                                         second=0)
                if today_start > now:
                    time_to_feed = today_start - now
                    minutes_to = int(time_to_feed.total_seconds() / 60)
                    wait_text = f"Next feed: {minutes_to}min"
                    wait_surf = self.font_small.render(wait_text, True, GRAY)
                    self.screen.blit(wait_surf, (360, 565))
        
    def draw_feed_button(self):
        """Draw the feed button"""
        # Button color
        if self.can_feed:
            button_color = GREEN if not self.button_hover else DARK_GREEN
        else:
            button_color = GRAY
            
        pygame.draw.rect(self.screen, button_color, self.button_rect, border_radius=10)
        pygame.draw.rect(self.screen, BLACK, self.button_rect, 3, border_radius=10)
        
        # Button text
        if self.can_feed:
            text = "FEED PYTHON"
            text_color = WHITE
        else:
            text = "NOT TIME"
            text_color = LIGHT_GRAY
            
        button_text = self.font_medium.render(text, True, text_color)
        text_rect = button_text.get_rect(center=self.button_rect.center)
        self.screen.blit(button_text, text_rect)
        
    def draw_schedule_setup(self):
        """Draw schedule setup screen"""
        self.screen.fill(WHITE)
        
        # Title
        title = self.font_large.render("Feeding Schedule Setup", True, BLACK)
        self.screen.blit(title, (150, 50))
        
        # Instructions
        inst = self.font_small.render("Use UP/DOWN arrows to adjust, ENTER to confirm", True, GRAY)
        self.screen.blit(inst, (120, 100))
        
        if self.selecting_start:
            start_color = GREEN
            end_color = GRAY
            label = "START TIME"
        else:
            start_color = GRAY
            end_color = GREEN
            label = "END TIME"
            
        # Start time box
        pygame.draw.rect(self.screen, LIGHT_GRAY if not self.selecting_start else GREEN, 
                        (100, 180, 180, 120), border_radius=10)
        pygame.draw.rect(self.screen, BLACK, (100, 180, 180, 120), 3, border_radius=10)
        start_label = self.font_small.render("START", True, BLACK)
        self.screen.blit(start_label, (150, 195))
        start_time = self.font_large.render(f"{self.selected_hour:02d}:{self.selected_minute:02d}", True, BLACK)
        self.screen.blit(start_time, (125, 235))
        
        # End time box
        end_hour = (self.selected_hour + 2) % 24
        end_minute = self.selected_minute
        pygame.draw.rect(self.screen, LIGHT_GRAY if self.selecting_start else GREEN, 
                        (320, 180, 180, 120), border_radius=10)
        pygame.draw.rect(self.screen, BLACK, (320, 180, 180, 120), 3, border_radius=10)
        end_label = self.font_small.render("END", True, BLACK)
        self.screen.blit(end_label, (385, 195))
        end_time_text = self.font_large.render(f"{end_hour:02d}:{end_minute:02d}", True, BLACK)
        self.screen.blit(end_time_text, (345, 235))
        
        # Current selection indicator
        indicator = self.font_medium.render(f"Setting: {label}", True, BLUE)
        self.screen.blit(indicator, (220, 330))
        
        # Tips
        tips = [
            "Set a 1-2 hour feeding window",
            "Python gets angry if not fed!",
            "Feed on time to keep him happy"
        ]
        for i, tip in enumerate(tips):
            tip_surf = self.font_small.render(tip, True, GRAY)
            self.screen.blit(tip_surf, (150, 400 + i * 35))
            
    def draw_message(self):
        """Draw floating message"""
        if self.message_timer > 0:
            msg_surf = self.font_medium.render(self.message, True, RED if self.is_angry else BLUE)
            msg_rect = msg_surf.get_rect(center=(SCREEN_WIDTH//2, 40))
            # Draw background for text
            bg_rect = msg_rect.inflate(20, 10)
            pygame.draw.rect(self.screen, WHITE, bg_rect)
            pygame.draw.rect(self.screen, BLACK, bg_rect, 2)
            self.screen.blit(msg_surf, msg_rect)
            
    def run(self):
        """Main game loop"""
        while True:
            if self.setting_schedule:
                self.run_schedule_setup()
            else:
                self.run_game()
                
    def run_schedule_setup(self):
        """Schedule setup loop"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    if self.selected_hour < 23:
                        self.selected_hour += 1
                elif event.key == pygame.K_DOWN:
                    if self.selected_hour > 0:
                        self.selected_hour -= 1
                elif event.key == pygame.K_LEFT:
                    if self.selected_minute >= 10:
                        self.selected_minute -= 10
                    elif self.selected_minute > 0:
                        self.selected_minute = 0
                elif event.key == pygame.K_RIGHT:
                    if self.selected_minute < 50:
                        self.selected_minute += 10
                elif event.key == pygame.K_RETURN:
                    if self.selecting_start:
                        # Set start time and move to end time
                        self.start_hour = self.selected_hour
                        self.start_minute = self.selected_minute
                        self.selecting_start = False
                        # Preset end time (2 hours later)
                        self.selected_hour = (self.start_hour + 2) % 24
                        self.selected_minute = self.start_minute
                    else:
                        # Set end time and start game
                        self.set_feeding_schedule(
                            self.start_hour, self.start_minute,
                            self.selected_hour, self.selected_minute
                        )
                        self.setting_schedule = False
                        self.last_fed_time = datetime.now()
                        
            if event.type == pygame.MOUSEBUTTONDOWN:
                # Click to proceed
                if self.selecting_start:
                    self.start_hour = self.selected_hour
                    self.start_minute = self.selected_minute
                    self.selecting_start = False
                    self.selected_hour = (self.start_hour + 2) % 24
                    self.selected_minute = self.start_minute
                else:
                    self.set_feeding_schedule(
                        self.start_hour, self.start_minute,
                        self.selected_hour, self.selected_minute
                    )
                    self.setting_schedule = False
                    self.last_fed_time = datetime.now()
                    
        self.draw_schedule_setup()
        pygame.display.flip()
        self.clock.tick(FPS)
        
    def run_game(self):
        """Main game loop"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            if event.type == pygame.MOUSEMOTION:
                self.button_hover = self.button_rect.collidepoint(event.pos)
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.button_rect.collidepoint(event.pos):
                    self.feed_snake()
                    
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.feed_snake()
                    
        # Update game state
        self.update()
        
        # Draw everything
        self.screen.fill(WHITE)
        self.draw_box()
        self.draw_snake()
        self.draw_ui()
        self.draw_feed_button()
        self.draw_message()
        
        pygame.display.flip()
        self.clock.tick(FPS)

if __name__ == "__main__":
    game = DigitalPythonGame()
    game.run()
