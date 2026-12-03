<p align="center">
  <img src="banner.svg" alt="Custom Discord Presence Script" width="100%">
</p>

A small Unix/Linux Python script that sets a custom Discord Rich Presence. Enter a main line, a sub line, an optional countdown, and one of the included image choices. The script then continues running in the background after the terminal closes.

## Features

- Custom main and sub text
- Optional countdown timer
- Eight built-in Rich Presence image choices
- Detaches from the terminal and runs in the background
- Reconnects automatically if Discord restarts

## Requirements

- Python 3.8+
- Discord desktop app running
- [`pypresence`](https://github.com/qwertyquerty/pypresence)
- Unix/Linux with `fork` support

## Setup

```bash
git clone https://github.com/achxearon/Custom-Discord-Presence-Script.git
cd Custom-Discord-Presence-Script
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python discord-rpc.py
```

You will be prompted for:

| Prompt | Description |
| --- | --- |
| Main name | First line of the status |
| Sub name | Second line of the status |
| Time (minutes) | Countdown length, leave blank for none |
| Image (number) | Image to display, leave blank for `sideeye` |

Available images:

| Number | Name | Asset |
| --- | --- | --- |
| 1 | Side eye | `sideeye` |
| 2 | Happy | `happy` |
| 3 | Disbelief | `disbelief` |
| 4 | I'm so done | `imsodone` |
| 5 | Anger | `anger` |
| 6 | Approve | `approve` |
| 7 | Evil | `evil` |
| 8 | Oops | `oops` |

## Customization

Edit `CLIENT_ID` in `discord-rpc.py` to use your own application ID from the [Discord Developer Portal](https://discord.com/developers/applications).

The image asset names must be uploaded to the Discord application under **Rich Presence > Art Assets**. Update the `IMAGES` dictionary to add or rename choices.

## Notes

- With no countdown, the presence keeps running until Discord or the process is stopped.
- When a countdown is set, it clears the presence when the timer expires.
