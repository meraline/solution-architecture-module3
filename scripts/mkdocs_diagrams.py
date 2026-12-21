"""Подключает готовые SVG к сайту без копирования в каталог docs."""

import os
from pathlib import Path

from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File


def on_files(files, *, config):
    project_dir = Path(config.config_file_path).resolve().parent
    svg_dir = Path(os.environ.get("C4_SVG_DIR", project_dir / "diagrams/generated")).resolve()
    diagrams = sorted(path for path in svg_dir.rglob("*.svg") if path.is_file())
    if not diagrams:
        raise PluginError(
            f"В {svg_dir} нет диаграмм SVG. Скачайте артефакт c4-diagrams "
            "или укажите путь к готовым диаграммам в C4_SVG_DIR. См. README.md."
        )

    for diagram in diagrams:
        uri = "assets/diagrams/" + diagram.relative_to(svg_dir).as_posix()
        files.append(File.generated(config, uri, abs_src_path=str(diagram)))
    return files
