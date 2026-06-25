from engine.modal import Modal
from i18n import I18N_INSTANCE
from scene_objects.button import Button
from scene_objects.views.hotkey_dialog_view import HotkeyDialogView


class HotkeyDialog(Modal):
    def __init__(self):
        super().__init__(HotkeyDialogView(self))

        self.close_button = Button(I18N_INSTANCE.t("menu_close"), self.close)
        self.children.append(self.close_button)
