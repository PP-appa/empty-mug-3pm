import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run_entry(output_dir: Path) -> str:
    env = os.environ.copy()
    env["MAKEFUN_OUTPUT_DIR"] = str(output_dir)
    result = subprocess.run(
        [sys.executable, "-P", "-s", str(ROOT / "main.py")],
        check=True,
        capture_output=True,
        text=True,
        env=env,
        cwd="/",
    )
    return result.stdout


def test_message_is_short_deterministic_and_written() -> None:
    with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
        first_stdout = run_entry(Path(first))
        second_stdout = run_entry(Path(second))

        assert first_stdout == second_stdout
        message = first_stdout.strip()
        assert 0 < len(message) <= 160
        assert "3 PM" in message
        assert "mug" in message.lower()
        assert (Path(first) / "entry.txt").read_text(encoding="utf-8") == first_stdout
        assert (Path(second) / "entry.txt").read_text(encoding="utf-8") == second_stdout


if __name__ == "__main__":
    test_message_is_short_deterministic_and_written()
    print("All checks passed.")
