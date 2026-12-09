import asyncio
import pygame
from gui.game_gui import GameGUI


# Application entry point.

async def main() -> None:
    gameGUI = GameGUI()
    clock = pygame.time.Clock()
    program_is_running = True
    while program_is_running:
        gameGUI.process_events(pygame.event.get())
        gameGUI.draw_window()
        clock.tick(60)
        await asyncio.sleep(0)
        program_is_running = gameGUI.get_program_active()
    
    pygame.quit()

if __name__ == "__main__":
    asyncio.run(main())
