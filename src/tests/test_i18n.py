import pygame

from i18n import I18N
from text_cache import TextSurfaceCache


def test_i18n_loads_active_locale_and_falls_back_to_english(tmp_path):
    locales_dir = tmp_path / "_locales"
    (locales_dir / "en").mkdir(parents=True)
    (locales_dir / "fr").mkdir(parents=True)

    (locales_dir / "en" / "messages.json").write_text(
        '{"menu_play": {"message": "Play"}, "hud_score": {"message": "Score: $score$", "placeholders": {"score": {"content": "$score$"}}}}',
        encoding="utf-8",
    )
    (locales_dir / "fr" / "messages.json").write_text(
        '{"menu_play": {"message": "Jouer"}}', encoding="utf-8"
    )

    i18n = I18N(locales_dir)
    assert i18n.locale == "en"
    assert i18n.t("menu_play") == "Play"
    assert i18n.t("hud_score", score=123) == "Score: 123"

    i18n.load("fr")
    assert i18n.locale == "fr"
    assert i18n.t("menu_play") == "Jouer"
    assert i18n.t("hud_score", score=123) == "Score: 123"
    assert i18n.t("missing_key") == "missing_key"
    assert i18n.has("hud_score")


def test_i18n_leaves_malformed_tokens_unchanged(tmp_path):
    locales_dir = tmp_path / "_locales"
    (locales_dir / "en").mkdir(parents=True)
    (locales_dir / "en" / "messages.json").write_text(
        '{"example": {"message": "Value $name$ and $bad-token$"}}', encoding="utf-8"
    )

    i18n = I18N(locales_dir)
    assert i18n.t("example", name="ok") == "Value ok and $bad-token$"


def test_text_cache_reuses_surfaces_and_clears():
    pygame.font.init()
    font = pygame.font.Font(None, 16)
    cache = TextSurfaceCache()

    first = cache.render(font, "Hello", (255, 255, 255))
    second = cache.render(font, "Hello", (255, 255, 255))
    third = cache.render(font, "World", (255, 255, 255))

    assert first is second
    assert first is not third

    cache.clear()
    fourth = cache.render(font, "Hello", (255, 255, 255))
    assert fourth is not first
