import os
import sys
import time
from pypresence import Presence, ActivityType

CLIENT_ID = "1575913000840331468"

main = input("Main name: ").strip()
sub = input("Sub name: ").strip()
mins = input("Time (minutes, blank = none): ").strip()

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
                activity_type=ActivityType.COMPETING,
                details=main or None,
                state=sub or None,
                end=end,
                large_image="https://i.pinimg.com/736x/7e/dc/36/7edc365a8efc9f63c0444cfb7c5654ce.jpg",
                buttons=[{"label": "check this out :3", "url": "https://achxearon.github.io/portfolio-achxearon/"}],
            )
            while True:
                time.sleep(60)
        except Exception:
            time.sleep(10)
else:
    # Foreground: wait for the timer, then exit so Konsole closes
    if end:
        time.sleep(max(0, end - time.time()))
    sys.exit(0)
