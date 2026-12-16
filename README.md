<!-- markdownlint-disable -->
# Colorer: Python Image Mood Transformer
<small><i>Projek Aljabar Linear</i></small><br>
Colorer is a small program that recolors one image to take another image's "mood" by implementing eigenvalues, eigenvectors, and matrix transformation.<br>

## Installation
<small><i>I'll add something more proper later.</i></small><br>
Clone this repo locally, then:
```bash
python -m venv .venv
.venv\Scripts\activate             # for Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt    # installs requirements (you can read that in the .txt)

```
This project uses python virtual environment. The only library that it uses is PIL and numpy.<br>
To activate the virtual environment (so the program is actually runnable): `.venv\Scripts\activate`.<br>
To deactivate the environment: `deactivate`.<br>

## Usage
To use the program:
```bash
python main.py <source_image> <mood_image> <output> # where output is optional
```
This program supports all kinds of image file types, including all the standard ones! (.png, .jpg, ...)<br>
