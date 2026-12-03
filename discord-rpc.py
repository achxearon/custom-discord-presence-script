import os
import sys
import time
from pypresence import Presence

CLIENT_ID = "1575913000840331468"

IMAGES = {
    "1": ("😒 Side eye", "sideeye"),
    "2": ("😁 Happy", "happy"),
    "3": ("😳 Disbelief", "disbelief"),
    "4": ("😑 Im so done", "imsodone"),
    "5": ("😡 Anger", "anger"),
    "6": ("👍 Approve", "approve"),
    "7": ("😈 Evil", "evil"),
    "8": ("💨 Oops", "oops"),
}

main = input("Main name: ").strip()
sub = input("Sub name: ").strip()
for k, (n, _) in IMAGES.items():
    print(f"  {k}) {n}")
choice = input("Image (number, blank = 1): ").strip() or "1"
image = IMAGES.get(choice, IMAGES["1"])[1]

if os.fork() == 0:
    # Background child: detach from the terminal and run the status
    os.setsid()
    devnull = os.open(os.devnull, os.O_RDWR)
    for fd in (0, 1, 2):
        os.dup2(devnull, fd)
    while True:
        try:
            rpc = Presence(CLIENT_ID)
            rpc.connect()
            rpc.update(
                name=(main.ljust(2) if main else None),
                state=(sub.ljust(2) if sub else None),
                large_image=image,
            )
            while True:
                time.sleep(60)
        except Exception:
            time.sleep(10)
else:
    # Foreground: exit so the terminal/Konsole can close
    sys.exit(0)
