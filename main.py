"""
Asteroids Game Main Module

This module contains the main game loop and initialization for the Asteroids game.
It handles Pygame setup, sprite management, and the core game update/render cycle.
"""

import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT  # Game screen dimensions
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    """
    Main game function that initializes and runs the Asteroids game.
    
    Sets up the game window, sprite groups, player, and enters the main game loop
    which handles events, updates game state, and renders graphics.
    """
    # Initialize display surface with specified dimensions
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # Create clock object to control frame rate
    clock = pygame.time.Clock()
    
    # Delta time (time elapsed since last frame) - initialized to 0
    dt = 0
    
    # Starting position for player (center of screen)
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    
    # Sprite groups for game objects that need updating and drawing
    updatable = pygame.sprite.Group()  # Objects that change over time
    drawable = pygame.sprite.Group()   # Objects that need to be rendered
    asteroids = pygame.sprite.Group()  # Group for asteroid objects
    shots = pygame.sprite.Group()     # Group for shot objects
    
    # Set Player class to automatically add instances to these groups
    Player.containers = (updatable, drawable)

    # Set Asteroid class to automatically add instances to these groups
    Asteroid.containers = (asteroids, updatable, drawable)

    AsteroidField.containers = (updatable)  # AsteroidField only needs updating, not drawing

    Shot.containers = (shots, updatable, drawable)  # Shots need updating and drawing

    # Create AsteroidField object
    asteroid_field = AsteroidField()
    
    # Create player object at center position
    player = Player(x, y)

    # Print game initialization info
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}\nScreen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    
    # Initialize all Pygame modules
    pygame.init()
    
    # Main game loop - runs until user quits
    while True:
        # Event handling loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        
        # Calculate delta time (time since last frame) and limit to 60 FPS
        dt = clock.tick(60) / 1000.0  # Convert milliseconds to seconds
        
        # Update all game objects that need time-based changes
        updatable.update(dt)
        # player.update(dt)  # Individual player update (currently handled by group)

        # Check for collisions between player and asteroids
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            # Check for collisions between shots and asteroids
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()  # Split asteroid into smaller pieces or destroy it

        # Clear screen with black background
        screen.fill("black")

        # Draw all drawable sprites to the screen
        for sprite in drawable:
            sprite.draw(screen)
        # player.draw(screen)  # Individual player draw (currently handled by group)
        
        # Update the display to show the new frame
        pygame.display.flip()
        
        # Log current game state and print frame time for debugging
        log_state()
        print(f"Frame time (dt): {dt:.4f} seconds")

# Entry point - only run main() if this script is executed directly
if __name__ == "__main__":
    main()
