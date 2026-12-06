import pygame


class GameOverPopup:
    """Draw and manage the game-over popup."""

    POP_UP_HEIGHT = 360
    POP_UP_WIDTH = 420
    PLAY_AGAIN_BUTTON_WIDTH = 180
    PLAY_AGAIN_BUTTON_HEIGHT = 50

    def __init__(
        self,
        title_font: pygame.font.Font,
        body_font: pygame.font.Font,
        canvas_size: tuple[int, int],
        margin: int,
        top_panel_height: int,
        board_image_size: int,
    ) -> None:
        """Initialize the popup surface and its reusable text surfaces."""
        self.canvas_width, self.canvas_height = canvas_size
        self.margin = margin
        self.top_panel_height = top_panel_height
        self.board_image_size = board_image_size
        self.surface: pygame.Surface = pygame.Surface(
            (self.POP_UP_WIDTH, self.POP_UP_HEIGHT), pygame.SRCALPHA
        )

        self.game_over_text: pygame.Surface = title_font.render(
            "Game Over", True, (238, 226, 194)
        )
        self.defense_wins_text: pygame.Surface = title_font.render(
            "Blue Wins", True, (112, 140, 205)
        )
        self.offense_wins_text: pygame.Surface = title_font.render(
            "Red Wins", True, (225, 45, 75)
        )
        self.draw_text: pygame.Surface = title_font.render(
            "It's a draw", True, (215, 220, 218)
        )
        self.play_again_button_text: pygame.Surface = body_font.render(
            "PLAY AGAIN", True, (238, 226, 194)
        )
        self.divider: pygame.Surface = pygame.Surface((150, 2))
        self.divider.fill((212, 168, 68))
        self.play_again_button_rect = pygame.Rect(
            (self.POP_UP_WIDTH - self.PLAY_AGAIN_BUTTON_WIDTH) // 2,
            245,
            self.PLAY_AGAIN_BUTTON_WIDTH,
            self.PLAY_AGAIN_BUTTON_HEIGHT,
        )
        self.play_again_button_surface: pygame.Surface = (
            self._create_play_again_button_surface()
        )

    def get_popup_rect(self) -> pygame.Rect:
        """Return the popup's position on the canvas."""
        return pygame.Rect(
            (self.canvas_width - self.POP_UP_WIDTH) // 2,
            self.margin
            + self.top_panel_height
            + (self.board_image_size - self.POP_UP_HEIGHT) // 2,
            self.POP_UP_WIDTH,
            self.POP_UP_HEIGHT,
        )

    def handle_click(self, click_position: tuple[int, int]) -> bool:
        """Return whether the Play Again button was clicked."""
        popup_rect = self.get_popup_rect()
        button_rect = self.play_again_button_rect.move(popup_rect.topleft)
        return button_rect.collidepoint(click_position)

    def draw(self, canvas: pygame.Surface, victor: str) -> None:
        """Draw the game-over popup and the appropriate winner text."""
        self.surface.fill((30, 18, 20, 0))
        pygame.draw.rect(
            self.surface,
            (30, 18, 20, 245),
            self.surface.get_rect(),
            border_radius=20,
        )
        pygame.draw.rect(
            self.surface,
            (212, 168, 68, 255),
            self.surface.get_rect(),
            width=2,
            border_radius=20,
        )
        self.surface.blit(
            self.game_over_text,
            (
                (self.surface.get_width() - self.game_over_text.get_width()) // 2,
                35,
            ),
        )
        self.surface.blit(
            self.divider,
            self.divider.get_rect(
                centerx=self.surface.get_rect().centerx,
                y=105,
            ),
        )
        self._draw_winner_text(victor)
        self.surface.blit(
            self.play_again_button_surface,
            self.play_again_button_rect,
        )
        canvas.blit(self.surface, self.get_popup_rect().topleft)

    def _draw_winner_text(self, victor: str) -> None:
        """Draw the winner text for the completed game."""
        winner_text = {
            "defense": self.defense_wins_text,
            "offense": self.offense_wins_text,
            "draw": self.draw_text,
        }.get(victor)
        if winner_text is not None:
            self.surface.blit(
                winner_text,
                (
                    (self.surface.get_width() - winner_text.get_width()) // 2,
                    135,
                ),
            )

    def _create_play_again_button_surface(self) -> pygame.Surface:
        """Create the Play Again button surface."""
        button_surface = pygame.Surface(
            (self.PLAY_AGAIN_BUTTON_WIDTH, self.PLAY_AGAIN_BUTTON_HEIGHT),
            pygame.SRCALPHA,
        )
        pygame.draw.rect(
            button_surface,
            (65, 25, 30, 255),
            button_surface.get_rect(),
            border_radius=10,
        )
        pygame.draw.rect(
            button_surface,
            (212, 168, 68, 255),
            button_surface.get_rect(),
            width=2,
            border_radius=10,
        )
        button_surface.blit(
            self.play_again_button_text,
            self.play_again_button_text.get_rect(
                center=button_surface.get_rect().center
            ),
        )
        return button_surface
