"""Blue crash screen shown after a fake virus "crashed" Mericigo.
It comes back on every start until the PC is reset from the boot screen (R)."""
import random
import pygame
from lang import T
from system import ui
from system.ui import W, H
from system.viruses import crash_code

BLUE = (16, 110, 190)
COLLECT_TIME = 9.0


def draw_qr(surf, rect, seed):
    """A QR-code-looking square (not a real QR code)."""
    n = 25
    rnd = random.Random(seed)
    cell = rect.w // n
    pygame.draw.rect(surf, (255, 255, 255), rect)
    ox, oy = rect.x + (rect.w - cell * n) // 2, rect.y + (rect.h - cell * n) // 2
    finder = [(0, 0), (n - 7, 0), (0, n - 7)]

    def in_finder(i, j):
        return any(fx - 1 <= i <= fx + 7 and fy - 1 <= j <= fy + 7 for fx, fy in finder)
    for j in range(n):
        for i in range(n):
            if not in_finder(i, j) and rnd.random() < 0.5:
                pygame.draw.rect(surf, BLUE, (ox + i * cell, oy + j * cell, cell, cell))
    for fx, fy in finder:
        pygame.draw.rect(surf, BLUE, (ox + fx * cell, oy + fy * cell, cell * 7, cell * 7))
        pygame.draw.rect(surf, (255, 255, 255), (ox + (fx + 1) * cell, oy + (fy + 1) * cell, cell * 5, cell * 5))
        pygame.draw.rect(surf, BLUE, (ox + (fx + 2) * cell, oy + (fy + 2) * cell, cell * 3, cell * 3))


class CrashScreen:
    def __init__(self, shell, vid):
        self.shell = shell
        self.vid = vid
        self.t = 0.0
        self.restarting = False

    def handle(self, ev):
        pass        # nothing to click: like a real crash screen, it restarts by itself

    def update(self, dt):
        self.t += dt
        if self.t >= COLLECT_TIME and not self.restarting:
            self.restarting = True
            from system.boot import BootScreen
            self.shell.goto(BootScreen(self.shell, "crashboot"))

    def percent(self):
        return min(100, int(self.t / COLLECT_TIME * 100))

    def draw(self, surf):
        surf.fill(BLUE)
        x = 150
        code = crash_code(self.vid)
        ui.text(surf, ":(", (x, 70), 120, (255, 255, 255))
        y = 230
        y = ui.text_block(surf, T("crash_title", code=code), (x, y), 30, W - 2 * x, (255, 255, 255), False, 38) + 14
        y = ui.text_block(surf, T("crash_body"), (x, y), 18, W - 2 * x, (255, 255, 255)) + 10
        ui.text(surf, T("crash_percent", pct=self.percent()), (x, y), 18, (255, 255, 255))
        qy = y + 56
        draw_qr(surf, pygame.Rect(x, qy, 120, 120), "mericigo-" + code)
        tx = x + 146
        ui.text_block(surf, T("crash_more"), (tx, qy), 14, W - tx - x, (230, 240, 255))
        ui.text_block(surf, T("crash_fix"), (tx, qy + 46), 14, W - tx - x, (230, 240, 255))
        ui.text(surf, T("crash_stop_code", code=code), (tx, qy + 100), 14, (255, 255, 255), True)
