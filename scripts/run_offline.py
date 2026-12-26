"""Run application and backlog tests without credentials or live services."""
import argparse
import os
import socket
import sys
import unittest
from contextlib import ExitStack, chdir, redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


class FailureProbe(unittest.TestCase):
    def test_controlled_failure(self):
        print("synthetic-private-output")
        self.fail("synthetic-private-error")


def run(probe=False):
    with ExitStack() as stack:
        tmp = stack.enter_context(TemporaryDirectory())
        stack.enter_context(chdir(tmp))
        stack.enter_context(patch.dict(os.environ, {"HOME": tmp, "USERPROFILE": tmp}, clear=True))
        for name in ("connect", "connect_ex", "sendto"):
            stack.enter_context(patch.object(socket.socket, name, side_effect=AssertionError))
        stack.enter_context(patch.object(socket, "getaddrinfo", side_effect=AssertionError))

        # Keep test output, exception messages and traceback locals out of CI logs.
        sink = stack.enter_context(open(os.devnull, "w"))
        stack.enter_context(redirect_stdout(sink))
        stack.enter_context(redirect_stderr(sink))
        suite = unittest.TestSuite()
        if probe:
            suite.addTest(FailureProbe("test_controlled_failure"))
        else:
            for folder in ("tests", ".github/backlog"):
                suite.addTests(unittest.TestLoader().discover(str(ROOT / folder)))
        result = unittest.TestResult()
        suite.run(result)

    for status, cases in (("FAIL", result.failures), ("ERROR", result.errors)):
        for case, _ in cases:
            # Subtest IDs can include parameter values.
            print(status, case.id().split(" ", 1)[0])
    for case in result.unexpectedSuccesses:
        print("UNEXPECTED SUCCESS", case.id())
    print(f"Tests: {result.testsRun}, skipped: {len(result.skipped)}")
    return 0 if result.testsRun and result.wasSuccessful() else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--probe-failure", action="store_true")
    sys.exit(run(parser.parse_args().probe_failure))
