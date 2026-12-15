"""Boot, restart, shut-down and reset animations."""
import pygame
from lang import T
from system import ui
from system.ui import W, H

BLUE = (0, 70, 150)


class BootScreen:
    def __init__(self, shell, mode):
        self.shell = shell
        self.mode = mode
        self.t = 0.0
        if mode == "boot":
            self.phases = [("black", 0.4), ("logo", 2.2)]
        elif mode == "restart":
            self.phases = [("msg", 2.2), ("black", 0.7), ("logo", 2.2)]
        elif mode == "shutdown":
            self.phases = [("msg", 2.2), ("black", 0.8)]
        else:  # reset
            self.phases = [("reset", 3.5), ("black", 0.6), ("logo", 1.8)]
        self.idx = 0
        self.ended = False
        if mode in ("restart", "shutdown") and shell.desktop:
            shell.desktop.close_menus()

    def handle(self, ev):
        pass

    def update(self, dt):
        self.t += dt
        kind, dur = self.phases[self.idx]
        if self.t >= dur:
            self.t = 0.0
            if kind == "msg" and self.mode in ("restart", "shutdown"):
                self.shell.end_session()
            self.idx += 1
            if self.idx >= len(self.phases):
                self.finish()
                self.idx = len(self.phases) - 1

    def finish(self):
        if self.ended:
            return
        self.ended = True
        if self.mode == "shutdown":
            self.shell.running = False
        else:
            self.shell.after_boot()

    def draw(self, surf):
        kind, dur = self.phases[self.idx]
        if kind == "black":
            surf.fill((0, 0, 0))
        elif kind == "logo":
            surf.fill((0, 0, 0))
            ui.logo(surf, (W // 2, H // 2 - 70), 110)
            ui.text(surf, "Mericigo 11", (W // 2, H // 2 + 20), 26, (240, 240, 240), anchor="center")
            ui.spinner(surf, (W // 2, H // 2 + 130), 20, (255, 255, 255))
        elif kind == "msg":
            surf.fill(BLUE)
            ui.spinner(surf, (W // 2, H // 2 - 30), 22, (255, 255, 255))
            msg = T("restarting") if self.mode == "restart" else T("shutting_down")
            ui.text(surf, msg, (W // 2, H // 2 + 40), 26, (255, 255, 255), anchor="center")
        elif kind == "reset":
            surf.fill(BLUE)
            ui.spinner(surf, (W // 2, H // 2 - 50), 22, (255, 255, 255))
            ui.text(surf, T("resetting"), (W // 2, H // 2 + 20), 26, (255, 255, 255), anchor="center")
            pct = int(min(1, self.t / dur) * 100)
            ui.text(surf, f"{pct}%", (W // 2, H // 2 + 60), 18, (220, 230, 255), anchor="center")
