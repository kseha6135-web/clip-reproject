# -*- coding: utf-8 -*-
"""Сборка установочного ZIP плагина QGIS из корня репозитория."""

import re
import zipfile
from pathlib import Path

PLUGIN_DIR = Path(__file__).resolve().parents[1]
BUILD_DIR = PLUGIN_DIR / "dist"
REQUIRED = (
    "__init__.py",
    "clip_reproject.py",
    "clip_reproject_dialog.py",
    "clip_reproject_dialog_base.ui",
    "processor.py",
    "validation.py",
    "metadata.txt",
    "icon.png",
)
OPTIONAL = ("resources.py", "resources.qrc", "LICENSE", "README.md", "docs/interface.png")


def read_version():
    """Возвращает версию из metadata.txt, проверяя её формат.

    Returns:
        Строка вида "1.0.0".

    Raises:
        ValueError: Если версия отсутствует или имеет неверный формат.
    """
    for line in (PLUGIN_DIR / "metadata.txt").read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("version="):
            version = line.split("=", 1)[1].strip()
            if re.fullmatch(r"\d+(?:\.\d+){1,2}", version):
                return version
            break
    raise ValueError("В metadata.txt отсутствует корректная версия.")


def build():
    """Проверяет обязательные файлы и собирает архив с корневой папкой плагина.

    Returns:
        Путь к созданному ZIP-архиву.

    Raises:
        FileNotFoundError: Отсутствуют обязательные файлы плагина.
        RuntimeError: Готовый архив поврежден.
    """
    missing = [name for name in REQUIRED if not (PLUGIN_DIR / name).is_file()]
    if missing:
        raise FileNotFoundError("Отсутствуют обязательные файлы: " + ", ".join(missing))
    BUILD_DIR.mkdir(exist_ok=True)
    archive = BUILD_DIR / f"clip_reproject-{read_version()}.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as output:
        for name in (*REQUIRED, *OPTIONAL):
            source = PLUGIN_DIR / name
            if source.is_file():
                output.write(source, arcname=f"clip_reproject/{name}")
    with zipfile.ZipFile(archive) as result:
        if result.testzip() is not None:
            raise RuntimeError("Архив поврежден.")
    print(f"Собран: {archive} ({archive.stat().st_size / 1024:.1f} КБ)")
    return archive


if __name__ == "__main__":
    build()
