"""pytest setup for the offline NeetCode 75 kit.

- puts lib/ on the import path so tests and solutions can `from lckit import ...`
- gives every test a time limit, so a slow or looping solution fails instead of hanging
- optionally writes a per-problem summary for `./lc status`
"""

import json
import os
import signal
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "lib"))
sys.dont_write_bytecode = True
sys.setrecursionlimit(10_000)  # LeetCode also runs Python with a raised limit

DEFAULT_TIME_LIMIT = 2.0  # seconds per test case


@pytest.fixture(autouse=True)
def _time_limit(request):
    marker = request.node.get_closest_marker("time_limit")
    limit = float(marker.args[0]) if marker else DEFAULT_TIME_LIMIT
    if not hasattr(signal, "setitimer"):  # not available on Windows
        yield
        return

    def on_timeout(signum, frame):
        pytest.fail(
            f"Time limit exceeded ({limit:g}s). The approach is too slow for this input, "
            "or it never terminates.",
            pytrace=False,
        )

    previous = signal.signal(signal.SIGALRM, on_timeout)
    signal.setitimer(signal.ITIMER_REAL, limit)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


def pytest_make_parametrize_id(config, val, argname):
    """Keep very long string inputs out of the test names."""
    if isinstance(val, str) and len(val) > 40:
        return f"{argname}_{len(val)}chars"
    return None


# --- keep the output readable: full details for the first few failures only ----

_MAX_DETAILS = int(os.environ.get("LC_MAX_DETAILS", "0"))  # 0 = show everything


@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_terminal_summary(terminalreporter):
    failed = terminalreporter.stats.get("failed", [])
    hidden = []
    if _MAX_DETAILS and len(failed) > _MAX_DETAILS:
        hidden = failed[_MAX_DETAILS:]
        del failed[_MAX_DETAILS:]          # the reporter prints what is left in this list
    result = yield
    if hidden:
        failed.extend(hidden)              # put them back so the final count is right
        terminalreporter.write_line(
            f"... and {len(hidden)} more failing cases not shown (add --all to see them)"
        )
    return result


# --- summary for `./lc status` ------------------------------------------------

_summary = {}


def _entry(path):
    name = Path(str(path)).parent.name
    return _summary.setdefault(name, {"passed": 0, "failed": 0, "error": False})


def pytest_collectreport(report):
    if report.failed and str(report.fspath).endswith("test_solution.py"):
        _entry(report.fspath)["error"] = True


def pytest_runtest_logreport(report):
    entry = _entry(report.fspath)
    if report.when == "call":
        entry["passed" if report.passed else "failed"] += 1
    elif report.failed:  # setup or teardown blew up
        entry["failed"] += 1


def pytest_sessionfinish(session):
    target = os.environ.get("LC_STATUS_FILE")
    if target:
        Path(target).write_text(json.dumps(_summary))
