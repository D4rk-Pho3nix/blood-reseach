import platform
import sys
from importlib.metadata import distributions
from pathlib import Path

LOCK = Path(__file__).with_name("requirements.lock")


def installed():
    packages = sorted(f"{d.name}=={d.version}" for d in distributions())
    return "\n".join([f"# python {platform.python_version()}", *packages]) + "\n"


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(0 if LOCK.read_text() == installed() else "requirements.lock differs from the environment")
    LOCK.write_text(installed())
