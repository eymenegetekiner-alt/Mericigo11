"""App registry for Mericigo 11."""
import importlib

# app_id -> (module, class)
REGISTRY = {
    "explorer": ("apps.explorer", "ExplorerApp"),
    "browser": ("apps.browser", "BrowserApp"),
    "settings": ("apps.settings", "SettingsApp"),
    "installer": ("apps.installer", "InstallerApp"),
    "calculator": ("apps.calculator", "CalculatorApp"),
    "notepad": ("apps.notepad", "NotepadApp"),
    "paint": ("apps.paint", "PaintApp"),
    "clock": ("apps.clock", "ClockApp"),
    "calendar": ("apps.calendar_app", "CalendarApp"),
    "music": ("apps.music", "MusicApp"),
    "snake": ("apps.snake", "SnakeApp"),
    "minesweeper": ("apps.minesweeper", "MinesweeperApp"),
    "tictactoe": ("apps.tictactoe", "TicTacToeApp"),
    "taskmgr": ("apps.taskmgr", "TaskManagerApp"),
    "terminal": ("apps.terminal", "TerminalApp"),
    "weather": ("apps.weather", "WeatherApp"),
    "errorbox": ("apps.errorbox", "ErrorBoxApp"),     # used by the fake Popup.exe virus
    "joke": ("apps.joke", "JokeApp"),                 # used by the fake Prank.exe virus
}
SYSTEM_ONLY = ["installer", "errorbox", "joke"]

PREINSTALLED = ["explorer", "browser", "settings"]
DOWNLOADABLE = ["calculator", "notepad", "paint", "clock", "calendar", "music",
                "snake", "minesweeper", "tictactoe", "taskmgr", "terminal", "weather"]


def create(aid, shell, **kw):
    mod_name, cls_name = REGISTRY[aid]
    mod = importlib.import_module(mod_name)
    return getattr(mod, cls_name)(shell, **kw)
