"""Подключает готовые SVG к сайту без копирования в каталог docs."""

import os
from pathlib import Path

from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File


def on_files(files, *, config):
    project_dir = Path(config.config_file_path).resolve().parent
    svg_dir = Path(os.environ.get("C4_SVG_DIR", project_dir / "diagrams/generated")).resolve()
    diagrams = sorted(svg_dir.rglob("*.svg"))
    if not diagrams:
        raise PluginError(
            f"В {svg_dir} нет диаграмм SVG. Скачайте артефакт c4-diagrams "
            "или укажите путь к готовым диаграммам в C4_SVG_DIR. См. README.md."
        )

    for diagram in diagrams:
        relative_path = diagram.relative_to(svg_dir).as_posix()
        try:
            source = diagram.resolve(strict=True)
        except (OSError, RuntimeError) as error:
            raise PluginError(f"Не удалось открыть диаграмму: {relative_path}.") from error
        if not source.is_relative_to(svg_dir) or not source.is_file():
            raise PluginError(f"Ожидался обычный файл в каталоге диаграмм: {relative_path}.")
        files.append(File.generated(config, f"assets/diagrams/{relative_path}", abs_src_path=str(source)))
    return files
