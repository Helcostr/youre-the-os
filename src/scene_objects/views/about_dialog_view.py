from engine.modal_view import ModalView
from game_info import COPYRIGHT_YEAR, TITLE, VERSION
from i18n import I18N_INSTANCE
from text_cache import TEXT_CACHE
from ui.color import Color
from ui.fonts import FONT_PRIMARY_XXLARGE, FONT_SECONDARY_SMALL, FONT_SECONDARY_XSMALL


class AboutDialogView(ModalView):
    def __init__(self, about_dialog):
        self.about_dialog = about_dialog
        super().__init__()

    @ModalView.x.setter
    def x(self, value):
        self._x = value
        self.about_dialog.close_button.view.x = (
            self.x + (self.width - self.about_dialog.close_button.view.width) / 2
        )

    @ModalView.y.setter
    def y(self, value):
        self._y = value
        self.about_dialog.close_button.view.y = (
            self.y + self.height - self.about_dialog.close_button.view.height - 40
        )

        self._title_text = TEXT_CACHE.render(FONT_PRIMARY_XXLARGE, TITLE, Color.WHITE)
        self._version_text = TEXT_CACHE.render(
            FONT_SECONDARY_SMALL,
            I18N_INSTANCE.t("about_version", version=VERSION),
            Color.WHITE,
        )
        self._copyright_text = TEXT_CACHE.render(
            FONT_SECONDARY_SMALL,
            I18N_INSTANCE.t("about_copyright", year=COPYRIGHT_YEAR),
            Color.WHITE,
        )
        self._license_text = TEXT_CACHE.render(
            FONT_SECONDARY_XSMALL,
            I18N_INSTANCE.t("about_license_text"),
            Color.WHITE,
        )
        self._license_url_text = TEXT_CACHE.render(
            FONT_SECONDARY_XSMALL,
            I18N_INSTANCE.t("about_license_url"),
            Color.WHITE,
        )
        self._asset_credits_title = TEXT_CACHE.render(
            FONT_SECONDARY_XSMALL,
            I18N_INSTANCE.t("about_asset_credits_title"),
            Color.WHITE,
        )
        self._asset_credits = [
            TEXT_CACHE.render(
                FONT_SECONDARY_XSMALL,
                I18N_INSTANCE.t("about_asset_icon"),
                Color.WHITE,
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_XSMALL,
                I18N_INSTANCE.t("about_asset_primary_font"),
                Color.WHITE,
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_XSMALL,
                I18N_INSTANCE.t("about_asset_secondary_font"),
                Color.WHITE,
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_XSMALL,
                I18N_INSTANCE.t("about_asset_emojis"),
                Color.WHITE,
            ),
            TEXT_CACHE.render(
                FONT_SECONDARY_XSMALL,
                I18N_INSTANCE.t("about_asset_shutdown"),
                Color.WHITE,
            ),
        ]

    @property
    def width(self):
        return 540

    @property
    def height(self):
        return 540

    def draw_content(self, surface):
        y = self.y + 40

        surface.blit(
            self._title_text,
            (self.x + (self.width - self._title_text.get_width()) / 2, self.y + 30),
        )

        y += self._title_text.get_height() + 20
        surface.blit(
            self._version_text,
            (self.x + (self.width - self._version_text.get_width()) / 2, y),
        )

        y += self._version_text.get_height() + 20
        surface.blit(
            self._copyright_text,
            (self.x + (self.width - self._copyright_text.get_width()) / 2, y),
        )

        y += self._copyright_text.get_height() + 40
        surface.blit(
            self._license_text,
            (self.x + (self.width - self._license_text.get_width()) / 2, y),
        )

        y += self._license_text.get_height() + 10
        surface.blit(
            self._license_url_text,
            (self.x + (self.width - self._license_url_text.get_width()) / 2, y),
        )

        y += self._license_url_text.get_height() + 40
        surface.blit(
            self._asset_credits_title,
            (self.x + (self.width - self._asset_credits_title.get_width()) / 2, y),
        )

        y += self._asset_credits_title.get_height() + 10
        for text in self._asset_credits:
            surface.blit(text, (self.x + (self.width - text.get_width()) / 2, y))
            y += text.get_height() + 5
