import os
import subprocess
import sys
from importlib.util import find_spec
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent


def main() -> int:
    if sys.version_info < (3, 10):
        sys.exit("shape-finder requires Python 3.10 or later")

    if sys.prefix == sys.base_prefix:
        environment = PROJECT_DIR / ".venv"
        python = environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        if not python.is_file() or not (environment / "pyvenv.cfg").is_file():
            print("creating .venv for shape-finder", flush=True)
            subprocess.run(
                [sys.executable, "-m", "venv", "--system-site-packages", environment],
                check=True,
            )
        return subprocess.call([python, PROJECT_DIR / "run.py"])

    try:
        import tkinter
    except ImportError:
        sys.exit("install Tk support for this Python, then check it with python -m tkinter")

    if find_spec("pip") is None:
        subprocess.run([sys.executable, "-m", "ensurepip"], check=True)
    print("preparing PyTorch and Pillow for the drawing window", flush=True)
    subprocess.run(
        [
            sys.executable, "-m", "pip", "--disable-pip-version-check",
            "install", "--quiet", "-r", PROJECT_DIR / "requirements.txt",
        ],
        check=True,
    )

    from main import main as open_canvas

    open_canvas()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
