"""Mericigo 11 - a fake Windows-like operating system simulation.

Run with:  python main.py
Everything is virtual: nothing is downloaded from the internet and no real
.exe files are created.
"""
import os
import sys
import traceback

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")

import pygame  # noqa: E402

import lang  # noqa: E402
from lang import T  # noqa: E402
from system import ui, storage, wallpaper, icons  # noqa: E402
from system.ui import W, H  # noqa: E402
from system.downloads import DownloadManager  # noqa: E402
import apps  # noqa: E402


class Shell:
    def __init__(self, headless=False):
        pygame.init()
        try:
            self.screen = pygame.display.set_mode((W, H), pygame.SCALED)
        except pygame.error:
            self.screen = pygame.display.set_mode((W, H))
        pygame.display.set_caption("Mericigo 11")
        try:
            ic = pygame.Surface((32, 32), pygame.SRCALPHA)
            ui.logo(ic, (16, 16), 28)
            pygame.display.set_icon(ic)
        except Exception:
            pass
        try:
            pygame.key.start_text_input()
            pygame.key.set_repeat(400, 35)
        except Exception:
            pass
        self.clock = pygame.time.Clock()
        self.running = True
        self.data = storage.load()
        lang.set_lang(self.data.get("lang", "tr"))
        ui.set_theme(self.data.get("theme", "light"))
        self.downloads = DownloadManager(self)
        self.desktop = None
        self.notifications = []
        self.screen_obj = None
        self.fullscreen = False
        from system.boot import BootScreen
        self.goto(BootScreen(self, "boot"))

    # ------------------------------------------------------------ state
    def goto(self, scr):
        self.screen_obj = scr

    def after_boot(self):
        if self.data.get("setup_done"):
            from system.lock import LockScreen
            self.goto(LockScreen(self))
        else:
            from system.setup import SetupScreen
            self.goto(SetupScreen(self))

    def save(self):
        try:
            storage.save(self.data)
        except Exception as e:
            print("Save failed:", e)

    @property
    def user(self):
        return self.data["user"]

    def avatar_color(self):
        return ui.AVATAR_COLORS[self.user.get("avatar", 0) % len(ui.AVATAR_COLORS)]

    def wallpaper(self):
        return wallpaper.make(self.data.get("wallpaper", 0))

    # ------------------------------------------------------------ setup / session
    def finish_setup(self, info):
        d = self.data
        d["setup_done"] = True
        d["lang"] = info["lang"]
        d["region"] = info["region"]
        d["user"] = {"name": info["name"], "pw": storage.hash_pw(info["pw"]), "avatar": info["avatar"]}
        storage.files(d, "Documents")[:] = [
            {"name": T("readme_name"), "type": "txt", "content": T("readme_body", name=info["name"])}
        ]
        self.save()
        self.start_session()

    def check_password(self, pw):
        return storage.hash_pw(pw) == self.user.get("pw")

    def start_session(self):
        from system.desktop import Desktop
        if self.desktop is None:
            self.desktop = Desktop(self)
        self.goto(self.desktop)

    def lock(self):
        if not self.data.get("setup_done"):
            return
        if self.desktop:
            self.desktop.close_menus()
        from system.lock import LockScreen
        self.goto(LockScreen(self))

    def restart(self):
        from system.boot import BootScreen
        self.goto(BootScreen(self, "restart"))

    def shutdown(self):
        from system.boot import BootScreen
        self.goto(BootScreen(self, "shutdown"))

    def end_session(self):
        """Called by restart/shutdown animations: close every window."""
        self.desktop = None
        self.downloads = DownloadManager(self)
        self.notifications = []

    def reset_pc(self):
        storage.wipe()
        self.data = storage.default_data()
        lang.set_lang("tr")
        ui.set_theme("light")
        self.end_session()
        from system.boot import BootScreen
        self.goto(BootScreen(self, "reset"))

    # ------------------------------------------------------------ preferences
    def set_language(self, code):
        lang.set_lang(code)
        self.data["lang"] = code
        self.save()

    def set_theme(self, name):
        ui.set_theme(name)
        self.data["theme"] = name
        self.save()

    def set_wallpaper(self, idx):
        self.data["wallpaper"] = idx
        self.save()

    # ------------------------------------------------------------ apps
    def installed_apps(self):
        inst = [a for a in apps.DOWNLOADABLE if a in self.data.get("installed", [])]
        return apps.PREINSTALLED + inst

    def is_installed(self, app_id):
        return app_id in apps.PREINSTALLED or app_id in self.data.get("installed", [])

    def install(self, app_id):
        inst = self.data.setdefault("installed", [])
        if app_id not in inst:
            inst.append(app_id)
        self.save()
        self.notify(T("installed_title"), T("installed_body", name=T("app_" + app_id)), app_id)

    def uninstall(self, app_id):
        if app_id in apps.PREINSTALLED:
            return
        inst = self.data.setdefault("installed", [])
        if app_id in inst:
            inst.remove(app_id)
        if self.desktop:
            for w in self.desktop.wm.find_app(app_id):
                self.desktop.wm.close(w)
        self.data.get("icon_pos", {}).pop("app:" + app_id, None)
        self.save()
        self.notify(T("uninstalled_title"), T("uninstalled_body", name=T("app_" + app_id)), "settings")

    def open_app(self, aid, **kw):
        if not self.desktop:
            return None
        if aid not in ("installer",) and not self.is_installed(aid):
            self.notify(T("not_installed_title"), T("not_installed_body", name=T("app_" + aid)), "browser")
            return None
        existing = self.desktop.wm.find_app(aid)
        app = apps.create(aid, self, **kw)
        if app.single_instance and existing:
            win = existing[0]
            self.desktop.wm.focus(win)
            if hasattr(win.app, "reopen"):
                win.app.reopen(**kw)
            return win
        self.desktop.close_menus()
        return self.desktop.wm.open(app)

    def open_file(self, folder, f):
        ftype = f.get("type")
        if ftype == "exe":
            return self.open_app("installer", app_id=f.get("app"))
        if ftype == "txt":
            if self.is_installed("notepad"):
                return self.open_app("notepad", folder=folder, name=f["name"])
            self.notify(T("no_app_title"), T("no_app_txt"), "notepad")
        return None

    def notify(self, title, body, icon="settings"):
        import time
        self.notifications.insert(0, {"title": title, "body": body, "icon": icon, "time": time.time()})
        del self.notifications[30:]
        if self.desktop:
            self.desktop.toast(title, body, icon)

    def app_crashed(self, win, e):
        traceback.print_exc()
        if self.desktop and win in self.desktop.wm.windows:
            self.desktop.wm.close(win)
            self.notify(T("crash_title"), T("crash_body", name=win.title), "settings")

    # ------------------------------------------------------------ loop
    def toggle_fullscreen(self):
        try:
            pygame.display.toggle_fullscreen()
            self.fullscreen = not self.fullscreen
        except Exception as e:
            print("Fullscreen not available:", e)

    def step(self, events, dt):
        for ev in events:
            if ev.type == pygame.QUIT:
                self.running = False
                continue
            if ev.type == pygame.KEYDOWN and ev.key == pygame.K_F11:
                self.toggle_fullscreen()
                continue
            self.screen_obj.handle(ev)
        self.downloads.update(dt)
        if self.desktop and self.screen_obj is not self.desktop:
            self.desktop.update(dt, background=True)
        self.screen_obj.update(dt)
        self.screen_obj.draw(self.screen)

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000.0
            dt = min(dt, 0.1)
            self.step(pygame.event.get(), dt)
            pygame.display.flip()
        self.save()
        pygame.quit()


def main():
    try:
        shell = Shell()
        shell.run()
    except Exception:
        # Write a log next to main.py so problems can be reported even when
        # started without a console (START.bat uses pythonw).
        with open("mericigo_error.log", "w", encoding="utf-8") as f:
            traceback.print_exc(file=f)
        raise


if __name__ == "__main__":
    main()
