# SPDX-License-Identifier: Apache-2.0
"""Publish the frozen reproduction guide beside the study's HTML edition."""

from __future__ import annotations

from pathlib import Path
from shutil import copyfile
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from mkdocs.config.defaults import MkDocsConfig


def on_post_build(config: MkDocsConfig) -> None:
    """Keep the README's original filename and bytes in the built site."""
    relative = Path("reports/invention-automation-research-v1/README.md")
    source = Path(config.docs_dir) / relative
    destination = Path(config.site_dir) / relative
    if not source.is_file():
        raise ValueError(f"Missing invention study download: {relative}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    copyfile(source, destination)
    if destination.read_bytes() != source.read_bytes():
        raise ValueError(f"Invention study download copy differs: {relative}")
