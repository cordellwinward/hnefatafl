import pygame
from pathlib import Path
import re

PROJECT_BASE_DIR = Path(__file__).resolve().parent.parent


class InstructionsPopup:
    """Draw and manage the instructions popup."""

    POP_UP_HEIGHT = 850
    POP_UP_WIDTH = 650
    CLOSE_BUTTON_SIZE = 36

    def __init__(
        self,
        title_font: pygame.font.Font,
        canvas_size: tuple[int, int],
    ) -> None:
        """Initialize the popup state and its completed surfaces."""
        self.canvas_width, self.canvas_height = canvas_size
        self.is_open: bool = False
        self.surface: pygame.Surface = self._create_instructions_surface(title_font)
        self.close_button_surface: pygame.Surface = (
            self._create_close_button_surface(title_font)
        )
        self.view_rect = pygame.Rect(0, 0, self.POP_UP_WIDTH, self.POP_UP_HEIGHT)

        # TODO: Add scrolling for the full ruleset.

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
        # TODO: Add a scrollbar or mouse-wheel behavior once the rules are loaded.

        popup_rect = self.get_popup_rect()
        canvas.blit(self.surface, popup_rect.topleft, self.view_rect)
        canvas.blit(self.close_button_surface, self.get_close_rect().topleft)

    def _load_rules(self) -> list[tuple[str, list[tuple[str, bool]]]]:
        """Read the rules and label each line for later styling."""
        rules_path = PROJECT_BASE_DIR / "rules.md"
        with rules_path.open(encoding="utf-8") as rules_file:
            lines = rules_file.read().splitlines()

        cleaned_lines: list[tuple[str, list[tuple[str, bool]]]] = []
        for line in lines:
            text = line.strip()
            if not text:
                line_type = "blank"
            elif text.startswith("# "):
                line_type = "title"
                text = text[2:]
            elif text.startswith("### "):
                line_type = "heading"
                text = text[4:]
            elif text.startswith("* "):
                line_type = "bullet"
                text = text[2:]
            elif re.match(r"^\d+\. ", text):
                line_type = "rule"
            elif re.match(r"^[a-z]\. ", text):
                line_type = "subrule"
            else:
                line_type = "text"
            cleaned_lines.append((line_type, self._split_bold_text(text)))
        return cleaned_lines

    @staticmethod
    def _split_bold_text(text: str) -> list[tuple[str, bool]]:
        """Split a line into text sections and mark which are bold."""
        return [
            (part, index % 2 == 1)
            for index, part in enumerate(text.split("**"))
            if part
        ]

    def _create_instructions_surface(self, font: pygame.font.Font) -> pygame.Surface:
        """Create the instructions surface once."""
        rules = self._load_rules()
        text_surface = self._draw_rules(rules, font)
        surface = pygame.Surface(
            (self.POP_UP_WIDTH, max(self.POP_UP_HEIGHT, text_surface.get_height() + 100)),
            pygame.SRCALPHA,
        )
        pygame.draw.rect(
            surface, (235, 219, 181, 255), surface.get_rect(),
            border_radius=20,
        )
        pygame.draw.rect(
            surface, (117, 83, 47, 255), surface.get_rect(),
            width=2, border_radius=20,
        )
        title = font.render("INSTRUCTIONS", True, (74, 43, 27))
        surface.blit(
            title, title.get_rect(center=(self.POP_UP_WIDTH // 2, 38))
        )
        surface.blit(text_surface, (28, 82))
        return surface

    def _draw_rules(
        self,
        rules: list[tuple[str, list[tuple[str, bool]]]],
        font: pygame.font.Font,
    ) -> pygame.Surface:
        """Wrap and render the rules into a surface."""
        width = self.POP_UP_WIDTH - 56
        rendered: list[tuple[pygame.Surface, int, int]] = []
        y = 0
        original_bold = font.get_bold()
        try:
            for line_type, sections in rules:
                if line_type == "title":
                    continue  # The popup already has a title.
                if line_type == "blank":
                    y += 8
                    continue

                x = 18 if line_type == "subrule" else 0
                indent = x
                if line_type == "bullet":
                    sections = [("- ", False)] + sections
                color = (105, 55, 30) if line_type == "heading" else (55, 42, 31)

                for text, bold in sections:
                    font.set_bold(bold or line_type == "heading")
                    for token in re.findall(r"\s+|\S+", text):
                        token_width = font.size(token)[0]
                        if x + token_width > width and x > indent:
                            y += font.get_linesize()
                            x = indent
                            if token.isspace():
                                continue
                        part = font.render(token, False, color)
                        rendered.append((part, x, y))
                        x += token_width
                y += font.get_linesize() + 3
        finally:
            font.set_bold(original_bold)

        surface = pygame.Surface((width, max(y, 1)), pygame.SRCALPHA)
        for part, x, y in rendered:
            surface.blit(part, (x, y))
        return surface

    def _create_close_button_surface(self, font: pygame.font.Font) -> pygame.Surface:
        """Create the X button surface used to close the popup."""
        button_surface = pygame.Surface(
            (self.CLOSE_BUTTON_SIZE, self.CLOSE_BUTTON_SIZE), pygame.SRCALPHA
        )
        pygame.draw.rect(
            button_surface,
            (224, 199, 151, 255),
            button_surface.get_rect(),
            border_radius=8,
        )
        pygame.draw.rect(
            button_surface,
            (117, 83, 47, 255),
            button_surface.get_rect(),
            width=2,
            border_radius=8,
        )
        close_text = font.render("X", True, (74, 43, 27))
        button_surface.blit(
            close_text, close_text.get_rect(center=button_surface.get_rect().center)
        )
        return button_surface
