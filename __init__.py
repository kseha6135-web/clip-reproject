# -*- coding: utf-8 -*-
"""Точка входа плагина Clip Reproject для QGIS."""


def classFactory(iface):
    """Создаёт и возвращает экземпляр плагина.

    Args:
        iface: Экземпляр QgsInterface.

    Returns:
        Объект плагина ClipReproject.
    """
    from .clip_reproject import ClipReproject

    return ClipReproject(iface)
