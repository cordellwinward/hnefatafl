import os
import sys
from pathlib import Path

# Allow project imports when this file is run directly.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# Prevent tests from opening a real window.
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame
import pytest

from gui.game_over_popup import GameOverPopup
from gui.gui_error import GUIError
from gui.instructions_popup import InstructionsPopup


@pytest.fixture
def popup_fonts():
    """Create fonts for popup tests and close pygame afterward."""
    pygame.init()
    fonts = (pygame.font.Font(None, 48), pygame.font.Font(None, 20))
    yield fonts
    pygame.quit()


class RecordingCanvas:
    """Record surfaces drawn by popup classes."""

    def __init__(self):
        self.blit_calls = []

    def blit(self, image, position, area=None):
        self.blit_calls.append((image, position))


def test_instructions_popup_initializes_and_positions(popup_fonts):
    """Verify the instructions popup creates its surfaces and rectangles."""
    _, body_font = popup_fonts
    popup = InstructionsPopup(body_font, (725, 895))

    assert isinstance(popup.surface, pygame.Surface)
    assert popup.is_open is False
    assert popup.get_popup_rect() == pygame.Rect(37, 22, 650, 850)
    assert popup.get_close_rect() == pygame.Rect(633, 40, 36, 36)


def test_instructions_popup_show_and_handle_click(popup_fonts):
    """Verify showing the popup and closing it through its X button."""
    _, body_font = popup_fonts
    popup = InstructionsPopup(body_font, (725, 895))
    popup.show()
    assert popup.is_open is True

    popup.handle_click((0, 0))
    assert popup.is_open is True

    popup.handle_click(popup.get_close_rect().center)
    assert popup.is_open is False


def test_instructions_scroll_is_limited(popup_fonts):
    """Scroll cannot go beyond either end, including for short content."""
    _, font = popup_fonts
    popup = InstructionsPopup(font, (725, 895))
    popup.surface = pygame.Surface((650, 1200))
    popup.scroll(10000)
    assert popup.view_rect.y == 350
    popup.scroll(-10000)
    assert popup.view_rect.y == 0
    popup.surface = pygame.Surface((650, 500))
    popup.scroll(100)
    assert popup.view_rect.y == 0


def test_instructions_popup_draws_to_canvas(popup_fonts, monkeypatch):
    """Verify the instructions popup draws its surface at the popup position."""
    _, body_font = popup_fonts
    popup = InstructionsPopup(body_font, (725, 895))
    canvas = RecordingCanvas()
    monkeypatch.setattr(pygame.draw, "rect", lambda *args, **kwargs: None)

    popup.draw(canvas)

    assert canvas.blit_calls == [
        (popup.surface, popup.get_popup_rect().topleft),
        (popup.close_button_surface, popup.get_close_rect().topleft),
    ]


def test_instructions_cutout_and_close_button(popup_fonts, monkeypatch):
    """Verify the selected portion is drawn with the close button on top."""
    _, font = popup_fonts
    popup = InstructionsPopup(font, (725, 895))
    popup.view_rect.y = 50
    calls = []
    monkeypatch.setattr(pygame.draw, "rect", lambda *args, **kwargs: None)

    class RecordingCanvas:
        def blit(self, image, position, area=None):
            calls.append((image, position, area))

    popup.draw(RecordingCanvas())

    assert calls == [
        (popup.surface, popup.get_popup_rect().topleft, popup.view_rect),
        (popup.close_button_surface, popup.get_close_rect().topleft, None),
    ]


def test_scrollbar_drag_and_short_content(popup_fonts):
    """Dragging the handle reaches both limits; short content hides the bar."""
    _, font = popup_fonts
    popup = InstructionsPopup(font, (725, 895))
    popup.surface = pygame.Surface((650, 1500))
    track, handle = popup.get_scrollbar_rects()
    assert popup.start_scrollbar_drag(handle.center, "mouse")
    popup.drag_scrollbar(track.bottom + 100, "mouse")
    assert popup.view_rect.y == 650
    popup.drag_scrollbar(track.top - 100, "mouse")
    assert popup.view_rect.y == 0
    popup.end_scrollbar_drag("mouse")
    popup.surface = pygame.Surface((650, 850))
    assert popup.get_scrollbar_rects() is None


def test_rules_loading_preserves_line_types_and_bold(popup_fonts):
    """Verify headings and bold sections remain available for styling."""
    _, font = popup_fonts
    popup = InstructionsPopup(font, (725, 895))
    rules = popup._load_rules()

    assert ("heading", [("Objective:", False)]) in rules
    assert (
        "bullet", [("Red wins", True), (" by capturing the king.", False)]
    ) in rules
    assert any(kind == "subrule" for kind, _ in rules)


def test_instructions_surface_is_opaque_with_rounded_corners(popup_fonts):
    """Verify the parchment is solid inside and transparent at its corners."""
    _, font = popup_fonts
    popup = InstructionsPopup(font, (725, 895))

    assert popup.surface.get_at((100, 60)).a == 255
    assert popup.surface.get_at((0, 0)).a == 0


def test_game_over_popup_initializes_and_positions(popup_fonts):
    """Verify the game-over popup creates its controls and position."""
    title_font, body_font = popup_fonts
    popup = GameOverPopup(title_font, body_font, (725, 895), 10, 140, 705)

    assert isinstance(popup.surface, pygame.Surface)
    assert popup.get_popup_rect() == pygame.Rect(152, 322, 420, 360)
    assert popup.play_again_button_surface.get_size() == (180, 50)


def test_game_over_popup_handle_click(popup_fonts):
    """Verify only the Play Again button is treated as a popup click."""
    title_font, body_font = popup_fonts
    popup = GameOverPopup(title_font, body_font, (725, 895), 10, 140, 705)
    popup_rect = popup.get_popup_rect()
    button_position = popup.play_again_button_rect.move(popup_rect.topleft).center

    assert popup.handle_click((0, 0)) is False
    assert popup.handle_click(button_position) is True


@pytest.mark.parametrize("victor", ["defense", "offense", "draw", ""])
def test_game_over_popup_draws_for_each_result(popup_fonts, victor):
    """Verify the popup draws without error for every game result."""
    title_font, body_font = popup_fonts
    popup = GameOverPopup(title_font, body_font, (725, 895), 10, 140, 705)
    canvas = RecordingCanvas()

    popup.draw(canvas, victor)

    assert canvas.blit_calls == [(popup.surface, popup.get_popup_rect().topleft)]


def test_gui_error_state_and_surface(popup_fonts):
    """Verify GUIError stores its message surface and active state."""
    _, body_font = popup_fonts
    error = GUIError("Test error", body_font)

    assert isinstance(error.get_error_surface(), pygame.Surface)
    assert error.get_active() is False

    error.set_active(True)
    assert error.get_active() is True

    error.set_active(False)
    assert error.get_active() is False


if __name__ == "__main__":
    pytest.main(["-v", "--tb=line", "-rN", __file__])
