from engine.modal_view import ModalView
from i18n import I18N_INSTANCE
from text_cache import TEXT_CACHE
from ui.color import Color
from ui.fonts import FONT_PRIMARY_XXLARGE, FONT_SECONDARY_SMALL


class HotkeyDialogView(ModalView):
    def __init__(self, dialog):
        self.dialog = dialog
        super().__init__()

        self._title_text = TEXT_CACHE.render(
            FONT_PRIMARY_XXLARGE, I18N_INSTANCE.t("hotkeys_title"), Color.WHITE
        )
        self._explanation_text = TEXT_CACHE.render(
            FONT_SECONDARY_SMALL,
            I18N_INSTANCE.t("hotkeys_explanation"),
            Color.WHITE,
        )

        self._binding_keys = [
            TEXT_CACHE.render(
                FONT_SECONDARY_SMALL,
                I18N_INSTANCE.t("hotkeys_key_spacebar"),
                Color.WHITE,
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_SMALL, I18N_INSTANCE.t("hotkeys_key_1_9"), Color.WHITE
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_SMALL, I18N_INSTANCE.t("hotkeys_key_0"), Color.WHITE
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_SMALL,
                I18N_INSTANCE.t("hotkeys_key_shift_1_6"),
                Color.WHITE,
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_SMALL,
                I18N_INSTANCE.t("hotkeys_key_shift_click"),
                Color.WHITE,
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_SMALL, I18N_INSTANCE.t("hotkeys_key_s"), Color.WHITE
            ),
        ]

        self._binding_explanations = [
            TEXT_CACHE.render(
                FONT_SECONDARY_SMALL, I18N_INSTANCE.t("hotkeys_desc_io"), Color.WHITE
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_SMALL,
                I18N_INSTANCE.t("hotkeys_desc_remove_1_9"),
                Color.WHITE,
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_SMALL,
                I18N_INSTANCE.t("hotkeys_desc_remove_10"),
                Color.WHITE,
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_SMALL,
                I18N_INSTANCE.t("hotkeys_desc_remove_11_16"),
                Color.WHITE,
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_SMALL,
                I18N_INSTANCE.t("hotkeys_desc_swap_row"),
                Color.WHITE,
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_SMALL,
                I18N_INSTANCE.t("hotkeys_desc_sort_processes"),
                Color.WHITE,
            ),
        ]

    @ModalView.x.setter
    def x(self, value):
        self._x = value
        self.dialog.close_button.view.x = (
            self.x + (self.width - self.dialog.close_button.view.width) / 2
        )

    @ModalView.y.setter
    def y(self, value):
        self._y = value
        self.dialog.close_button.view.y = (
            self.y + self.height - self.dialog.close_button.view.height - 40
        )

    @property
    def width(self):
        return 533

    @property
    def height(self):
        return 440

    def draw_content(self, surface):
        y = self.y + 40

        surface.blit(
            self._title_text,
            (self.x + (self.width - self._title_text.get_width()) / 2, self.y + 30),
        )

        y += self._title_text.get_height() + 20
        surface.blit(
            self._explanation_text,
            (self.x + (self.width - self._explanation_text.get_width()) / 2, y),
        )

        y += self._explanation_text.get_height() + 40
        first_key_y = y

        for binding_key in self._binding_keys:
            surface.blit(binding_key, (self.x + 20, y))
            y += binding_key.get_height() + 10

        y = first_key_y

        for binding_explanation in self._binding_explanations:
            surface.blit(binding_explanation, (self.x + 150, y))
            y += binding_explanation.get_height() + 10
