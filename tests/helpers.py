"""Helpers for the nuke function unit tests."""

from types import SimpleNamespace


def make_rg(name, tags=None):
    """Build a fake resource group as returned by the Azure SDK."""
    return SimpleNamespace(name=name, tags=tags)
