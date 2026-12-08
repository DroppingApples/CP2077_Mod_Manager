"""The M3 "path module" for organisation using custom Paths class."""

from pathlib import Path


class Paths:
    """
    Helper class for storing and fetching of path strings central to M3.

    Class Attributes
    ----------------
    base_dir : Path
        The base path, i.e. the path to the app root directory.
    assets_dir : Path
        The base path to the GUI assets sub-directory.
    images_dir : Path
        The path to the images sub-directory.
    icons_dir : Path
        The path to the icons sub-directory.
    fonts_dir : Path
        The path to the fonts sub-directory.
    data_dir : Path
        The path to the datafiles for storing mod list state and
        the game install path.
    game_dir : Path
        The user-provided path to the game install directory.
    downloads_dir : Path
        The path to the downloads directory.
    src_dir : Path
        The path to the source code base directory.
    styles_dir : Path
        The path to the qss styles  directory.

    Class Methods
    -------------
    image_file(filename)
        Returns new absolute file path w/ file placed in images subdir.
    icon_file(filename)
        Returns new absolute file path w/ file placed in icons subdir.
    font_file(filename)
        Returns new absolute file path w/ file placed in fonts subdir.
    data_file(filename)
        Returns new absolute file path w/ file placed in data subdir.
    downloads_file(filename)
        Returns new absolute file path w/ file placed in dl subdir.

    Notes
    -----
    The intended usage is not to instansiate objects from this class,
    but rather use the class methods to return valid file path strings,
    or for the creation of said directories of some don't exist.

    """

    base_dir = Path(__file__).parent.parent
    assets_dir = base_dir / "assets"
    image_dir = assets_dir / "images"
    icon_dir = assets_dir / "icons"
    font_dir = assets_dir / "fonts"
    data_dir = base_dir / "data"
    downloads_dir = base_dir / "downloads"
    src_dir = base_dir / "src"
    styles_dir = src_dir / "styles"

    @classmethod
    def image_file(cls, filename: str) -> str:
        """
        Provide absolute Posix string path for image file.

        Parameters
        ----------
        filename : str
            Name of the image file.

        Returns
        -------
        str
            Posix-compliant string for image file path.

        """
        return (cls.image_dir / filename).as_posix()

    @classmethod
    def icon_file(cls, filename):
        """
        Provide absolute Posix string path for icon file.

        Parameters
        ----------
        filename : str
            Name of the icon file.

        Returns
        -------
        str
            Posix-compliant string for icon file path.

        """
        return (cls.icon_dir / filename).as_posix()

    @classmethod
    def font_file(cls, filename):
        """
        Provide absolute Posix string path for font file.

        Parameters
        ----------
        filename : str
            Name of the font file.

        Returns
        -------
        str
            Posix-compliant string for font file path.

        """
        return (cls.font_dir / filename).as_posix()

    @classmethod
    def data_file(cls, filename):
        """
        Provide absolute Posix string path for datafile.

        Parameters
        ----------
        filename : str
            Name of the datafile file.

        Returns
        -------
        str
            Posix-compliant string for datafile path.

        """
        return (cls.data_dir / filename).as_posix()

    @classmethod
    def downloads_file(cls, filename: str) -> str:
        """
        Provide absolute Posix string path for downloaded mod archive.

        Parameters
        ----------
        filename : str
            Name of the downloaded mod archive file.

        Returns
        -------
        str
            Posix-compliant string for downloaded archive file.

        """
        return (cls.downloads_dir / filename).as_posix()

    @classmethod
    def styles_file(cls, filename: str) -> str:
        """
        Provide absolute Posix string path for style file.

        Parameters
        ----------
        filename : str
            Name of the style file.

        Returns
        -------
        str
            Posix-compliant string for style file.

        """
        return (cls.styles_dir / filename).as_posix()
