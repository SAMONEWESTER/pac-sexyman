from pygame import Surface, SRCALPHA

from .assets import ASSETS


def render_text(text: str) -> Surface:
    """Render a string of text into a single image.

    Parameters
    ----------
    text: str
        The text to render.

    Returns
    -------
    Surface
        A new surface with the text drawn on it.
    """
    width = sum(ASSETS.font.get(c, ASSETS.font[' ']).get_width() for c in text)
    result = Surface((width, 16), flags=SRCALPHA)
    x = 0
    for c in text:
        char_image = ASSETS.font.get(c, ASSETS.font[' '])
        result.blit(char_image, (x, 0))
        x += char_image.get_width()
    return result


def render_text_lines(text: str) -> Surface:
    """Render a string of text into a single image, accommodating line breaks.

    Parameters
    ----------
    text: str
        The text to render.

    Returns
    -------
    Surface
        A new surface with the text drawn on it.
    """
    lines = text.splitlines()
    if not lines:
        return Surface((0, 0), flags=SRCALPHA)
    images = [render_text(line) for line in lines]
    width = max(img.get_width() for img in images)
    height = len(lines) * 16
    result = Surface((width, height), flags=SRCALPHA)
    for i, image in enumerate(images):
        result.blit(image, (0, i * 16))
    return result
