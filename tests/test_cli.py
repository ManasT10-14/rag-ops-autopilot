import subprocess
import sys
from pathlib import Path


def test_cli_prints_local_pilot_status():
    result = subprocess.run(
        [sys.executable, "-m", "ragops"],
        cwd=Path(__file__).resolve().parents[1],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout == "LOCAL PILOT\n"
