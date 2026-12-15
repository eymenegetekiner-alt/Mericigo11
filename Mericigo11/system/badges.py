"""Achievements (badges). Kept in the __badges__ folder next to data.dll, so they
survive "Reset this PC" (which only deletes data.dll). Rewards come with the badge."""
import os
import time
from lang import T
from system import storage

# id: (rarity, reward key)
BADGES = {
    "sysfiles": ("common", "sallewin"),     # delete Windows / System32
    "engineer": ("common", "commands"),     # install Terminal and run a command
    "allgames": ("common", "newgame"),      # download every game on download.app
    "bluescreen": ("rare", "appdelete"),    # see a blue screen (any way)
}
ORDER = list(BADGES)
GAMES = ["snake", "minesweeper", "tictactoe"]
RARITY_COLOR = {"common": (120, 140, 160), "rare": (40, 120, 230)}


def badge_dir():
    path = os.path.join(storage.DATA_DIR, "__badges__")
    os.makedirs(path, exist_ok=True)
    return path


def has(bid):
    return os.path.exists(os.path.join(badge_dir(), bid + ".badge"))


def unlocked():
    return [b for b in ORDER if has(b)]


def unlocked_at(bid):
    try:
        with open(os.path.join(badge_dir(), bid + ".badge"), encoding="utf-8") as f:
            for line in f:
                if line.startswith("time="):
                    return float(line[5:].strip())
    except OSError:
        pass
    return None


def unlock(shell, bid):
    """Give a badge once: write the file, play a chime, show a notification."""
    if bid not in BADGES or has(bid):
        return False
    try:
        with open(os.path.join(badge_dir(), bid + ".badge"), "w", encoding="utf-8") as f:
            f.write(f"Mericigo 11 badge\nid={bid}\nrarity={BADGES[bid][0]}\ntime={time.time()}\n")
    except OSError:
        return False
    from system import sound
    sound.chime()
    rarity = T("bd_rarity_" + BADGES[bid][0])
    shell.notify(T("bd_unlocked", rarity=rarity), T("bd_" + bid) + "  •  " + T("bd_reward_" + bid), "badges",
                 action=lambda: shell.open_app("badges"))
    if bid == "sysfiles":        # reward: a copy of sallewin.exe lands in Downloads
        shell.downloads.give("v:sallewin")
    return True
