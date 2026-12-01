<p align="center">
  <img src="banner.svg" alt="Custom Discord Presence Script" width="100%">
</p>

A small Python script that sets a custom Discord Rich Presence. Enter a main line, a sub line, and an optional countdown, and it keeps running in the background after the terminal closes.

## Features

- Custom main and sub text
- Optional countdown timer
- "Competing" activity type
- Custom image and button
- Detaches from the terminal and reconnects automatically if Discord restarts

## Requirements

- Python 3.8+
- Discord desktop app running
- [`pypresence`](https://github.com/qwertyquerty/pypresence)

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

## Customization

Edit these values in `discord-rpc.py`:

- `CLIENT_ID`: your own application ID from the [Discord Developer Portal](https://discord.com/developers/applications)
- `large_image`: image URL or uploaded asset name
- `buttons`: label and link (max 2)
- `activity_type`: e.g. `ActivityType.PLAYING`, `LISTENING`, `WATCHING`, `COMPETING`

## Notes

Buttons are not visible on your own profile, only to other users.
