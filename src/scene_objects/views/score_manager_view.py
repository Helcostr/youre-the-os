from engine.drawable import Drawable
from i18n import I18N_INSTANCE
from text_cache import TEXT_CACHE
from ui.color import Color
from ui.fonts import FONT_PRIMARY_MEDIUM


class ScoreManagerView(Drawable):
    def __init__(self, score_manager):
        self._score_manager = score_manager
        super().__init__()

    def _text(self) -> str:
        return I18N_INSTANCE.t(
            "hud_score", score=format(self._score_manager.score, "09")
        )

    @property
    def width(self):
        return FONT_PRIMARY_MEDIUM.size(self._text())[0]

    @property
    def height(self):
        return FONT_PRIMARY_MEDIUM.size(self._text())[1]

    def draw(self, surface):
        surface.blit(
            TEXT_CACHE.render(FONT_PRIMARY_MEDIUM, self._text(), Color.WHITE, False),
            (self.x, self.y),
        )
