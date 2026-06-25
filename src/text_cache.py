from __future__ import annotations

from typing import Protocol, final

import pygame


class _FontLike(Protocol):
    def render(self, text: str, antialias: bool, color: object) -> object: ...


@final
class TextSurfaceCache:
    __slots__ = ("_cache",)

    def __init__(self):
        self._cache: dict[tuple[object, ...], object] = {}

    def render(
        self, font: _FontLike, text: str, color: object, antialias: bool = True
    ) -> object:
        color_key = tuple(pygame.Color(color))
        key = (id(font), text, color_key, antialias)
        surface = self._cache.get(key)
        if surface is None:
            surface = font.render(text, antialias, color)
            self._cache[key] = surface
        return surface

    def clear(self) -> None:
        self._cache.clear()


TEXT_CACHE = TextSurfaceCache()
