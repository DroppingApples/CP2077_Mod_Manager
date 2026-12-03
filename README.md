# Minimal Mod Manager (M3) for Cyberpunk 2077

![version](https://img.shields.io/badge/version-0.1.0-blue) [![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](https://choosealicense.com/licenses/mit/)


A personal learning project that implements a PyQT6 GUI app, allowing for basic download and install functionality for Cyberpunk 2077 mods as found on [Nexus Mods](https://www.nexusmods.com/games/cyberpunk2077).

**Table of Contents**

- [Minimal Mod Manager (M3) for Cyberpunk 2077](#minimal-mod-manager-m3-for-cyberpunk-2077)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Execution / Usage](#execution--usage)
  - [Technologies](#technologies)
  - [Features](#features)
  - [Author](#author)
  - [Change log](#change-log)
  - [License](#license)


## Prerequisites
 - A copy of Cyberpunk 2077
## Installation

1. Using [uv](https://docs.astral.sh/uv/getting-started/installation/) is highly recommended. Follow the specific instructions for your OS.
2. In a CLI and directory of your choosing, run `git clone https://github.com/DroppingApples/CP2077_Mod_Manager`. 
3. `cd CP2077_Mod_Manager` to change directory to the project root.
4. Get your [Personal Nexus mods API key](https://www.nexusmods.com/settings/api-keys) if you haven't already done so.
5. Place your API KEY in the correct file using `echo "NEXUS_API_KEY = YOUR-PERSONAL-API-KEY" > .env` 

NOTE! All mods are placed in the Downloads/ directory, upon  
## Execution / Usage

1. To run the main script, fire up a terminal window and run the following command
in the _root_ project folder.

```sh
$ uv run src/main.py
```

2. The first thing you should do upon starting M3 is to select your game folder.
3. Search for mods using the search functionality.
4. Select a mod to download the associated file (you can inspect downloaded mods archives in the `Downloads/` subdirectory that gets created.)

## Technologies

M3 uses the following technologies and tools:

- [Python](https://www.python.org/): ![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
- [Requests]

## Features

Minimal Mod Manager (M3) for Cyberpunk 2077 currently implements the following:

- A search box for finding the *primary* mod file using the Nexus API. This *typically* means the *latest* version of the mod.
- A folder dialog letting the user point M3 to the game installation folder.
- Synchronous downloading of a selected mod using the `requests` package.
- A basic "mod install state" mechanism based on a `.csv` file.
- A mod table showing all downloaded and installed mods.
- Mod install and uninstall functionality. 

## Author

Jakob Nilsson

## Change log

- 0.1.0 - First version containing a README and License.md
- 0.1.1 - Corrected typos in license and switched to Pyside6 to allow MIT.
- 
## License

M3 is distributed under the MIT license. See [`LICENSE`](LICENSE.md) for more details.