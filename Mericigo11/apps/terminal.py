"""Terminal with a few simple commands."""
import time
import pygame
from apps.base import App
from lang import T
import lang
import apps as registry
from system import ui, storage

FS = 14
LH = 19
GREEN = (204, 204, 204)


class TerminalApp(App):
    app_id = "terminal"
    size = (760, 460)
    min_size = (420, 260)

    def __init__(self, shell, **kw):
        super().__init__(shell)
        self.cwd = "Desktop"
        self.lines = [("Mericigo 11 [" + T("term_version") + "]", None),
                      ("(c) Mericigo Corporation. " + T("term_rights"), None), ("", None),
                      (T("term_help_hint"), (120, 200, 255)), ("", None)]
        self.cur = ""
        self.cpos = 0
        self.hist = []
        self.hidx = 0
        self.scroll = 0
        self.pending = None

    def prompt(self):
        user = self.shell.user.get("name", "user")
        return f"C:\\Users\\{user}\\{self.cwd}>"

    def out(self, s="", col=None):
        for ln in str(s).split("\n"):
            self.lines.append((ln, col))
        self.lines = self.lines[-500:]

    def run(self, cmdline):
        self.out(self.prompt() + cmdline)
        if cmdline.strip():
            self.hist.append(cmdline)
        self.hidx = len(self.hist)
        parts = cmdline.strip().split(" ", 1)
        cmd = parts[0].lower()
        arg = parts[1].strip() if len(parts) > 1 else ""
        if not cmd:
            return
        if cmd == "help":
            for c in ("help", "dir", "cls", "echo", "cd", "type", "start", "date", "time", "ver", "whoami", "shutdown", "bluescreen", "exit"):
                self.out(f"  {c.upper():10s} {T('term_h_' + c)}")
        elif cmd == "dir":
            self.out(" " + T("term_dir_of", path=f"C:\\Users\\{self.shell.user.get('name')}\\{self.cwd}"))
            self.out()
            fl = storage.files(self.shell.data, self.cwd)
            total = 0
            for f in fl:
                sz = storage.file_size(f)
                total += sz
                self.out(f"{time.strftime('%d.%m.%Y  %H:%M')}    {sz:>12,}  {f['name']}")
            self.out(f"{len(fl):>16} {T('term_files')}  {total:,} bytes")
        elif cmd == "cls":
            self.lines = []
        elif cmd == "echo":
            self.out(arg if arg else T("term_echo_on"))
        elif cmd == "cd":
            names = {f.lower(): f for f in storage.FOLDERS}
            target = arg.strip("\\/ ").lower()
            if not arg:
                self.out(f"C:\\Users\\{self.shell.user.get('name')}\\{self.cwd}")
            elif target == "..":
                self.out(T("term_cd_root"))
            elif target in names:
                self.cwd = names[target]
            else:
                self.out(T("term_no_path"), (255, 120, 120))
        elif cmd == "type":
            f = storage.find(self.shell.data, self.cwd, arg) if arg else None
            if not f:
                self.out(T("term_no_file"), (255, 120, 120))
            elif f.get("type") == "exe":
                self.out(T("term_binary"))
            else:
                self.out(f.get("content", ""))
        elif cmd == "start":
            a = arg.lower()
            target = None
            for aid in registry.REGISTRY:
                if a in (aid, T("app_" + aid).lower(), T("app_" + aid).lower().replace(" ", "")):
                    target = aid
            if target and self.shell.is_installed(target):
                self.shell.open_app(target)
            elif target:
                self.out(T("term_not_installed", name=T("app_" + target)), (255, 200, 100))
            else:
                self.out(T("term_unknown_app"), (255, 120, 120))
        elif cmd == "date":
            self.out(lang.fmt_date_long(time.localtime()))
        elif cmd == "time":
            self.out(lang.fmt_time(time.localtime(), seconds=True))
        elif cmd == "ver":
            self.out("Mericigo 11 [" + T("term_version") + "]")
        elif cmd == "whoami":
            self.out("mericigo-pc\\" + self.shell.user.get("name", "user").lower())
        elif cmd == "bluescreen":
            self.bluescreen(arg)
        elif cmd == "shutdown":
            a = arg.lower()
            if "/r" in a:
                self.out(T("term_restarting"), (255, 200, 100))
                self.pending = ("restart", 1.2)
            elif "/l" in a:
                self.pending = ("lock", 0.6)
            elif "/s" in a or not a:
                self.out(T("term_shutting"), (255, 200, 100))
                self.pending = ("shutdown", 1.2)
            else:
                self.out(T("term_shutdown_usage"))
        elif cmd == "exit":
            self.close()
        else:
            self.out(T("term_unknown", cmd=parts[0]), (255, 120, 120))
        self.out()

    def bluescreen(self, arg):
        """bluescreen /r <how many> /t <seconds>   |   bluescreen /a (cancel)"""
        parts = arg.lower().replace("/r", " /r ").replace("/t", " /t ").replace("/a", " /a ").split()
        if "/a" in parts:
            if self.shell.bsod_plan:
                self.shell.cancel_bsod()
                self.out(T("term_bsod_cancel"), (120, 220, 120))
            else:
                self.out(T("term_bsod_none"))
            return
        count, secs = 1, 0
        try:
            i = 0
            while i < len(parts):
                if parts[i] == "/r":
                    count = int(parts[i + 1]); i += 2
                elif parts[i] == "/t":
                    secs = int(parts[i + 1]); i += 2
                else:
                    raise ValueError(parts[i])
            if not (1 <= count <= 20 and 0 <= secs <= 3600):
                raise ValueError("range")
        except (ValueError, IndexError):
            self.out(T("term_bsod_usage"), (255, 200, 100))
            return
        self.shell.schedule_bsod(count, secs)
        self.out(T("term_bsod_scheduled", n=count, t=secs), (255, 200, 100))

    def update(self, dt):
        if self.pending:
            what, t = self.pending
            t -= dt
            if t <= 0:
                self.pending = None
                getattr(self.shell, what)()
            else:
                self.pending = (what, t)

    def on_event(self, ev):
        if ev.type == pygame.TEXTINPUT:
            self.cur = self.cur[:self.cpos] + ev.text + self.cur[self.cpos:]
            self.cpos += len(ev.text)
            self.scroll = 0
        elif ev.type == pygame.KEYDOWN:
            k = ev.key
            mods = getattr(ev, "mod", 0) or pygame.key.get_mods()
            if k in (pygame.K_RETURN, pygame.K_KP_ENTER):
                c = self.cur
                self.cur, self.cpos = "", 0
                self.run(c)
                self.scroll = 0
            elif k == pygame.K_BACKSPACE and self.cpos > 0:
                self.cur = self.cur[:self.cpos - 1] + self.cur[self.cpos:]
                self.cpos -= 1
            elif k == pygame.K_DELETE:
                self.cur = self.cur[:self.cpos] + self.cur[self.cpos + 1:]
            elif k == pygame.K_LEFT:
                self.cpos = max(0, self.cpos - 1)
            elif k == pygame.K_RIGHT:
                self.cpos = min(len(self.cur), self.cpos + 1)
            elif k == pygame.K_UP and self.hist:
                self.hidx = max(0, self.hidx - 1)
                self.cur = self.hist[self.hidx]
                self.cpos = len(self.cur)
            elif k == pygame.K_DOWN and self.hist:
                self.hidx = min(len(self.hist), self.hidx + 1)
                self.cur = self.hist[self.hidx] if self.hidx < len(self.hist) else ""
                self.cpos = len(self.cur)
            elif k == pygame.K_ESCAPE:
                self.cur, self.cpos = "", 0
        elif ev.type == pygame.MOUSEWHEEL:
            self.scroll = max(0, self.scroll + ev.y * 3)

    def draw(self, s):
        w, h = self.w, self.h
        s.fill((12, 12, 12))
        rows = (h - 12) // LH
        all_lines = list(self.lines) + [(self.prompt() + self.cur, None)]
        max_scroll = max(0, len(all_lines) - rows)
        self.scroll = min(self.scroll, max_scroll)
        start = max(0, len(all_lines) - rows - self.scroll)
        vis = all_lines[start:start + rows]
        y = 6
        for i, (ln, col) in enumerate(vis):
            if ln:
                ui.text(s, ln, (8, y), FS, col or GREEN, mono=True, maxw=w - 16)
            if start + i == len(all_lines) - 1 and int(time.time() * 2) % 2 == 0:
                cx = 8 + ui.text_w(self.prompt() + self.cur[:self.cpos], FS, mono=True)
                pygame.draw.rect(s, GREEN, (cx, y + LH - 5, 9, 2))
            y += LH
