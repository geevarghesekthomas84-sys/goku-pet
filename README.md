# Goku Pet

An animated Goku companion for ChatGPT Pets. Drag him to fly in either direction with a white aura and a speed trail. During active work he powers up with golden hair and lightning. The review animation finishes with a Kamehameha.

![Goku flying in both directions](previews/flight.gif) ![All animations and gaze directions](previews/all-states.gif)

[Full sprite sheet](spritesheet.png) · [Video preview](previews/all-states.mp4) · [Editable frames](frames/)

## Install Goku

You only need the PNG and access to the **Pets** plugin in ChatGPT Work mode. You can skip Python and the rebuild steps below.

1. [Download the original spritesheet.png](https://raw.githubusercontent.com/geevarghesekthomas84-sys/goku-pet/main/spritesheet.png). If your browser opens the image, right-click it and choose **Save image as**. Keep it as a PNG.
2. Open a new chat in **Work mode** in the ChatGPT desktop app. Select **Pets** and attach the downloaded PNG as a file.
3. Send this message with the attachment.

   > Use Pets to validate the attached PNG as a finished v2 sprite sheet. Create a custom pet named Goku from this exact file, keep the existing artwork and animations, and select Goku as my active pet. Confirm when he’s active.

4. Once Goku appears, drag him left and right. He should fly in the direction you drag, with a white trail behind him.

## Use Goku

| What you do | What Goku does |
| --- | --- |
| Leave him idle | Stands in his orange gi, blinks and looks around |
| Drag him across your desktop | Flies with a white aura and speed trail |
| Start a task in Work mode | Turns Super Saiyan with a golden aura and blue lightning |
| Review a completed task | Charges and fires a Kamehameha |

Pets controls when the task animations play. [Watch the full animation preview](previews/all-states.mp4) to see every pose.

To switch back to Goku later, ask Pets to **select my existing pet Goku**. To hide him, ask Pets to **turn off my pet**. You can keep your saved copy.

### Troubleshooting

- **Pets is missing** — Check **Settings → Pets** in the desktop app and whether your workspace allows Pets.
- **The upload fails** — Use the original transparent **1536 × 2288** PNG. A screenshot, a GIF preview or a single frame won't work. You can also open [spritesheet.png](spritesheet.png) on GitHub and choose **Download raw file**.
- **Goku was created but isn't visible** — Ask Pets to list your saved pets and select Goku. If you see multiple copies, choose the one in the orange gi.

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
