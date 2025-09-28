from __future__ import annotations

import importlib.metadata

import vectors3d_ms as m


def test_version():
    assert importlib.metadata.version("vectors3d_ms") == m.__version__
