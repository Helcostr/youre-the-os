from engine.modal import Modal
from i18n import I18N_INSTANCE
from scene_objects.button import Button
from scene_objects.views.game_over_dialog_view import GameOverDialogView


class GameOverDialog(Modal):
    def __init__(
        self,
        *,
        uptime,
        stage_name,
        score,
        restart_game_fn,
        main_menu_fn,
        standalone=False,
    ):
        self.uptime = uptime
        self.score = score
        self.stage_name = stage_name
        self.standalone = standalone
        super().__init__(GameOverDialogView(self))

        self.play_again_button = Button(
            I18N_INSTANCE.t("menu_play_again"), restart_game_fn
        )
        self.children.append(self.play_again_button)

        if not self.standalone:
            self.main_menu_button = Button(
                I18N_INSTANCE.t("menu_main_menu"), main_menu_fn
            )
            self.children.append(self.main_menu_button)
