from engine.drawable import Drawable
from i18n import I18N_INSTANCE
from text_cache import TEXT_CACHE
from ui.color import Color
from ui.fonts import FONT_SECONDARY_MEDIUM


class DifficultySelectionLabelView(Drawable):
    def __init__(self, difficulty_selection_label):
        self._difficulty_selection_label = difficulty_selection_label
        super().__init__()

        self._text = TEXT_CACHE.render(
            FONT_SECONDARY_MEDIUM,
            I18N_INSTANCE.t("menu_select_difficulty"),
            Color.WHITE,
        )

    @property
    def width(self):
        return self._text.get_width()

    @property
    def height(self):
        return self._text.get_height()

    def draw(self, surface):
        surface.blit(self._text, (self.x, self.y))
