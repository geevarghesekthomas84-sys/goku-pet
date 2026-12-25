# Goku Pet

An animated Goku companion for ChatGPT Pets. Drag him to fly in either direction with a white aura and a speed trail. During active work he powers up with golden hair and lightning. The review animation finishes with a Kamehameha.

![Goku flying in both directions](previews/flight.gif) ![All animations and gaze directions](previews/all-states.gif)

[Full sprite sheet](spritesheet.png) · [Video preview](previews/all-states.mp4) · [Editable frames](frames/)

## Layout

The transparent PNG measures 1536 × 2288 pixels. Each of its 8 columns and 11 rows holds 192 × 208 pixel cells. There are 73 animation frames and one desktop neutral pose. Unused cells are transparent.

| Row | Frames | Animation |
| --- | ---: | --- |
| 0 | 6 + 1 | Idle loop and neutral pose |
| 1–2 | 8 each | Fly right and left |
| 3 | 4 | Wave |
| 4 | 5 | Jump |
| 5 | 8 | Disappointment |
| 6 | 6 | Waiting for input |
| 7 | 6 | Super Saiyan power-up |
| 8 | 6 | Kamehameha |
| 9–10 | 8 each | Look clockwise from straight up in 22.5° steps |

## Edit and rebuild

Use Python 3.10 or later. Install Pillow and verify the original frames from the repository root.

```sh
python -m pip install -r requirements.txt
python build.py --check
```

Edit a PNG under `frames/`, keeping the RGBA format, canvas dimensions and transparent margins. Run `python build.py` to write `rebuilt.png` alongside the original. The check compares every pixel with the reference sheet, so it will report differences after intentional edits.

The previews show the original animation. Editing files here does not update the active pet automatically.

## Credits

Unofficial Dragon Ball fan project based on a supplied Goku illustration. Goku and Dragon Ball belong to their respective rights holders.
