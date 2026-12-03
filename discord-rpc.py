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
mins = input("Time (minutes, blank = none): ").strip()
for k, (n, _) in IMAGES.items():
    print(f"  {k}) {n}")
choice = input("Image (number, blank = 1): ").strip() or "1"
image = IMAGES.get(choice, IMAGES["1"])[1]

end = time.time() + float(mins) * 60 if mins else None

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
                end=end,
                large_image=image,
            )
            while not end or time.time() < end:
                time.sleep(min(60, max(1, (end - time.time()) if end else 60)))
            rpc.clear()
            os._exit(0)
        except Exception:
            time.sleep(10)
else:
    # Foreground: wait for the timer, then exit so Konsole closes
    if end:
        time.sleep(max(0, end - time.time()))
    sys.exit(0)
