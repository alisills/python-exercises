"""Checks for Intermediate Python."""
from importlib import import_module


def checks(module, level, number):
    suite = import_module(f".i{level:02}", __name__)
    yield from suite.checks(module, number)

