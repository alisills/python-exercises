"""Inspect prints without hiding them from the terminal grader."""
from contextlib import redirect_stdout
import io
import sys


def printed(function, *args):
    stream = sys.stdout
    if hasattr(stream, "capture_lines"):
        return stream.capture_lines(function, *args)
    with redirect_stdout(io.StringIO()) as buffer:
        function(*args)
    return buffer.getvalue().splitlines()
