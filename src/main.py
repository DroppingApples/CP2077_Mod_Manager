"""
Minimal Mod Manager (M3) app initalization module and main function.

This module contains the main function for the M3 app, along with
functionality to add a custom palette and font into the app instance.

Main also calls the Qt event loop and presents the main window.
"""

import sys

from PySide6.QtGui import QFont, QFontDatabase
from PySide6.QtWidgets import QApplication
from pathlib import Path
from constants import (
    API_BASE_URL,
    DB_DIR,
    DOWNLOADS_DIR,
    GAME_DOMAIN,
    REQUEST_TIMEOUT,
    MAIN_FONT_SIZE,
)
from controller import M3
from model import Model
from paths import Paths
from styles.dark_palette import dark_palette
from view import M3Window


def load_font(font_path: str) -> QFont:
    """Load a ttf and return a QFont object that can be used."""
    font_id = QFontDatabase.addApplicationFont(str(font_path))
    if font_id == -1:
        msg = f"Could not load font from {font_path}"
        raise RuntimeError(msg)
    families = QFontDatabase.applicationFontFamilies(font_id)
    if not families:
        msg = "No font families found in the loaded font"
        raise RuntimeError(msg)
    family = families[0]
    return QFont(family, pointSize=MAIN_FONT_SIZE)

def load_qss(stylesheet_path: str) -> str:
    """Read a .qss file and return its contents as a string."""
    return Path(stylesheet_path).read_text(encoding="utf-8")


def main() -> None:
    """M3's main function."""
    m3_app = QApplication([])
    font_path = Paths.font_file("Rajdhani-Bold.ttf")
    custom_font = load_font(font_path)
    m3_app.setFont(custom_font)
    m3_app.setPalette(dark_palette)
    qss_path = Paths.styles_file("style.qss")
    if qss_path:
        m3_app.setStyleSheet(load_qss(qss_path))
    m3_window = M3Window()
    m3_model = Model(
        str(Paths.downloads_dir),
        str(Paths.data_dir),
        GAME_DOMAIN,
        REQUEST_TIMEOUT,
        API_BASE_URL,
    )
    m3_window.show()
    _ = M3(m3_model, m3_window)
    sys.exit(m3_app.exec())


if __name__ == "__main__":
    main()
