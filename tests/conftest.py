import subprocess
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"

@pytest.fixture(scope="session", autouse=True)
def build_site():
    """Build the site once per test session."""
    subprocess.run(["python3", "build.py"], cwd=ROOT, check=True)
    assert SITE.exists(), "_site/ was not produced by build.py"
    yield SITE
