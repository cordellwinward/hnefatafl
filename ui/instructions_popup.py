import pygame


class InstructionsPopup:
    """Draw and manage the instructions popup without loading its rules yet."""

    POP_UP_HEIGHT = 850
    POP_UP_WIDTH = 650
    CLOSE_BUTTON_SIZE = 36

    def __init__(
        self,
        title_font: pygame.font.Font,
        canvas_size: tuple[int, int],
    ) -> None:
        """Initialize the popup surface and its reusable text surfaces."""
        self.canvas_width, self.canvas_height = canvas_size
        self.is_open: bool = False
        self.surface: pygame.Surface = pygame.Surface(
            (self.POP_UP_WIDTH, self.POP_UP_HEIGHT), pygame.SRCALPHA
        )
        self.title_surface: pygame.Surface = title_font.render(
            "INSTRUCTIONS", True, (238, 226, 194)
        )
        self.close_text_surface: pygame.Surface = title_font.render(
            "X", True, (238, 226, 194)
        )
        self.close_button_surface: pygame.Surface = (
            self._create_close_button_surface()
        )

        # TODO: Load and format rules.md for this surface.
        # TODO: Add wrapped text rendering and scrolling for the full ruleset.

    def show(self) -> None:
        """Open the instructions popup."""
        self.is_open = True

    def get_popup_rect(self) -> pygame.Rect:
        """Return the popup's position on the canvas."""
        return pygame.Rect(
            (self.canvas_width - self.POP_UP_WIDTH) // 2,
            (self.canvas_height - self.POP_UP_HEIGHT) // 2,
            self.POP_UP_WIDTH,
            self.POP_UP_HEIGHT,
        )

    def get_close_rect(self) -> pygame.Rect:
        """Return the X button's position on the canvas."""
        popup_rect = self.get_popup_rect()
        return pygame.Rect(
            popup_rect.right - self.CLOSE_BUTTON_SIZE - 18,
            popup_rect.top + 18,
            self.CLOSE_BUTTON_SIZE,
            self.CLOSE_BUTTON_SIZE,
        )

    def handle_click(self, click_position: tuple[int, int]) -> None:
        """Close the popup when its X button is clicked."""
        if self.get_close_rect().collidepoint(click_position):
            self.is_open = False

    def draw(self, canvas: pygame.Surface) -> None:
        """Draw the popup shell and its close button onto the canvas."""
        self.surface.fill((30, 18, 20, 245))
        pygame.draw.rect(
            self.surface,
            (212, 168, 68, 255),
            self.surface.get_rect(),
            width=2,
            border_radius=20,
        )

        self.surface.blit(
            self.title_surface,
            self.title_surface.get_rect(
                center=(self.POP_UP_WIDTH // 2, 38)
            ),
        )

        # TODO: Draw the formatted rules inside the popup content area.
        # TODO: Add a scrollbar or mouse-wheel behavior once the rules are loaded.

        popup_rect = self.get_popup_rect()
        close_rect = self.get_close_rect().move(
            -popup_rect.left,
            -popup_rect.top,
        )
        self.surface.blit(self.close_button_surface, close_rect.topleft)
        canvas.blit(self.surface, popup_rect.topleft)

    def _create_close_button_surface(self) -> pygame.Surface:
        """Create the X button surface used to close the popup."""
        button_surface = pygame.Surface(
            (self.CLOSE_BUTTON_SIZE, self.CLOSE_BUTTON_SIZE), pygame.SRCALPHA
        )
        pygame.draw.rect(
            button_surface,
            (65, 25, 30, 255),
            button_surface.get_rect(),
            border_radius=8,
        )
        pygame.draw.rect(
            button_surface,
            (212, 168, 68, 255),
            button_surface.get_rect(),
            width=2,
            border_radius=8,
        )
        button_surface.blit(
            self.close_text_surface,
            self.close_text_surface.get_rect(
                center=button_surface.get_rect().center
            ),
        )
        return button_surface
