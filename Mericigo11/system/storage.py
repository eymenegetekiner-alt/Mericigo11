"""Saving and loading everything as JSON (mericigo_data.json)."""
import hashlib
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(ROOT, "mericigo_data.json")

FOLDERS = ["Desktop", "Documents", "Downloads"]


def default_data():
    return {
        "setup_done": False,
        "user": {"name": "", "pw": "", "avatar": 0},
        "lang": "tr",
        "region": "TR",
        "theme": "light",
        "wallpaper": 0,
        "installed": [],
        "fs": {
            "Desktop": [],
            "Documents": [
                {"name": "readme.txt", "type": "txt", "content": ""},
            ],
            "Downloads": [],
        },
        "icon_pos": {},
        "calendar": {},
        "highscores": {},
    }


def hash_pw(pw):
    return hashlib.sha256(("mericigo11:" + pw).encode("utf-8")).hexdigest()


def load():
    d = default_data()
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                saved = json.load(f)
            for k, v in saved.items():
                d[k] = v
            for folder in FOLDERS:
                d["fs"].setdefault(folder, [])
        except Exception:
            # Corrupt file: keep a backup and start fresh
            try:
                os.replace(DATA_FILE, DATA_FILE + ".bak")
            except Exception:
                pass
    return d


def save(d):
    tmp = DATA_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    os.replace(tmp, DATA_FILE)


def wipe():
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)


# ---------------- virtual file system helpers
def files(d, folder):
    return d["fs"].setdefault(folder, [])


def find(d, folder, name):
    for f in files(d, folder):
        if f["name"].lower() == name.lower():
            return f
    return None


def unique_name(d, folder, name):
    if not find(d, folder, name):
        return name
    base, dot, ext = name.rpartition(".")
    if not dot:
        base, ext = name, ""
    i = 2
    while True:
        cand = f"{base} ({i})" + (("." + ext) if ext else "")
        if not find(d, folder, cand):
            return cand
        i += 1


def add_file(d, folder, entry, replace=False):
    existing = find(d, folder, entry["name"])
    if existing and replace:
        existing.update(entry)
        return existing
    if existing:
        entry["name"] = unique_name(d, folder, entry["name"])
    files(d, folder).append(entry)
    return entry


def delete_file(d, folder, name):
    lst = files(d, folder)
    for i, f in enumerate(lst):
        if f["name"] == name:
            del lst[i]
            return True
    return False


def file_size(f):
    if f.get("type") == "exe":
        return f.get("size", 2_400_000)
    return len(f.get("content", "").encode("utf-8"))


def fmt_size(n):
    if n < 1024:
        return f"{n} B"
    if n < 1024 * 1024:
        return f"{n / 1024:.1f} KB"
    return f"{n / 1024 / 1024:.1f} MB"
