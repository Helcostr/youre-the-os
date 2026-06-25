from engine.drawable import Drawable
from i18n import I18N_INSTANCE
from text_cache import TEXT_CACHE
from ui.color import Color
from ui.fonts import FONT_PRIMARY_MEDIUM


class UptimeManagerView(Drawable):
    def __init__(self, uptime_manager):
        self._uptime_manager = uptime_manager
        super().__init__()

    def _text(self) -> str:
        return I18N_INSTANCE.t("hud_uptime", uptime=self._uptime_manager.uptime_text)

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
