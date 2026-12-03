# Copyright 2026 The RLinf Authors.
# SPDX-License-Identifier: Apache-2.0

"""Lazy exports; importing a driver must not construct an expert."""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .glove_expert import GloveExpert
    from .legacy_expert import LegacyGloveExpert

__all__ = ["GloveExpert", "LegacyGloveExpert"]


def __getattr__(name):
    if name == "GloveExpert":
        from .glove_expert import GloveExpert

        return GloveExpert
    if name == "LegacyGloveExpert":
        from .legacy_expert import LegacyGloveExpert

        return LegacyGloveExpert
    raise AttributeError(name)
