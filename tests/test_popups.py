import os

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

    def blit(self, image, position):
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


def test_instructions_popup_draws_to_canvas(popup_fonts):
    """Verify the instructions popup draws its surface at the popup position."""
    _, body_font = popup_fonts
    popup = InstructionsPopup(body_font, (725, 895))
    canvas = RecordingCanvas()

    popup.draw(canvas)

    assert canvas.blit_calls == [(popup.surface, popup.get_popup_rect().topleft)]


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
