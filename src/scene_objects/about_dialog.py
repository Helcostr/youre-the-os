from engine.modal import Modal
from i18n import I18N_INSTANCE
from scene_objects.button import Button
from scene_objects.views.about_dialog_view import AboutDialogView


class AboutDialog(Modal):
    def __init__(self):
        super().__init__(AboutDialogView(self))

        self.close_button = Button(I18N_INSTANCE.t("menu_close"), self.close)
        self.children.append(self.close_button)
