import os
import sys

from dotenv import load_dotenv
from logger_config import setup_logging as _setup_logging  # type: ignore

try:
    load_dotenv()
except Exception as e:
    print(e)

user_script_paths = [
    "I:/MD_TOOLS/mdwiki.toolforge.org/PYTHON_REPOS/pybot/src",
    "I:/MD_TOOLS/mdwiki.toolforge.org/PYTHON_REPOS/pybot/src/newpybot",
]

if os.getenv("APP_ENV") == "production":
    user_script_paths = [
        # "/data/project/mdwiki/pybot",
        "/data/project/mdwiki/NEW_PYBOT_REPO",
        "/data/project/mdwiki/NEW_PYBOT_REPO/newpybot",
    ]

_ver = sys.version_info[:3]
_python_v = str(_ver[0]) + str(_ver[1]) + str(_ver[2])

_red_ = "\033[91m%s\033[00m"
_blue_ = "\033[94m%s\033[00m"

print(_blue_ % "PYTHON VERSION" + ": " + _red_ % _python_v)

for _u_path in user_script_paths.copy():
    if os.path.exists(_u_path):
        sys.path.append(os.path.abspath(_u_path))
    else:
        print(f"user-config.py, path not exists:{_red_ % _u_path}")

_bots = [
    "__main__",
    "pybot",
    "newpybot",
    "python_entries",
]

for _bot in _bots:
    level = "DEBUG" if "debug" in sys.argv else "INFO"
    _setup_logging(name=_bot, level=level)
