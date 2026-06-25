from os import path

import pygame

from engine.scene import Scene
from i18n import I18N_INSTANCE
from scene_objects.button import Button
from scene_objects.how_to_play_part import HowToPlayPart
from ui.color import Color


def _parts():
    return [
        HowToPlayPart(
            [
                I18N_INSTANCE.t("how_to_play_intro_1"),
                I18N_INSTANCE.t("how_to_play_intro_2"),
            ],
            [pygame.image.load(path.join("assets", "how_to_play_0_0.png"))],
        ),
        HowToPlayPart(
            [I18N_INSTANCE.t("how_to_play_cpus")],
            [pygame.image.load(path.join("assets", "how_to_play_1_0.png"))],
        ),
        HowToPlayPart(
            [I18N_INSTANCE.t("how_to_play_idle_processes")],
            [pygame.image.load(path.join("assets", "how_to_play_2_0.png"))],
        ),
        HowToPlayPart(
            [I18N_INSTANCE.t("how_to_play_assign_idle_process")],
            [
                pygame.image.load(path.join("assets", "how_to_play_3_0.png")),
                pygame.image.load(path.join("assets", "how_to_play_3_1.png")),
            ],
        ),
        HowToPlayPart(
            [I18N_INSTANCE.t("how_to_play_remove_running_process")],
            [
                pygame.image.load(path.join("assets", "how_to_play_4_0.png")),
                pygame.image.load(path.join("assets", "how_to_play_4_1.png")),
            ],
        ),
        HowToPlayPart(
            [
                I18N_INSTANCE.t("how_to_play_starvation_1"),
                I18N_INSTANCE.t("how_to_play_starvation_2"),
            ],
            [
                pygame.image.load(path.join("assets", "how_to_play_5_0.png")),
                pygame.image.load(path.join("assets", "how_to_play_5_1.png")),
                pygame.image.load(path.join("assets", "how_to_play_5_2.png")),
                pygame.image.load(path.join("assets", "how_to_play_5_3.png")),
                pygame.image.load(path.join("assets", "how_to_play_5_4.png")),
                pygame.image.load(path.join("assets", "how_to_play_5_5.png")),
            ],
        ),
        HowToPlayPart(
            [
                I18N_INSTANCE.t("how_to_play_priority_1"),
                I18N_INSTANCE.t("how_to_play_priority_2"),
            ],
            [
                pygame.image.load(path.join("assets", "how_to_play_6_0.png")),
                pygame.image.load(path.join("assets", "how_to_play_6_1.png")),
                pygame.image.load(path.join("assets", "how_to_play_6_2.png")),
                pygame.image.load(path.join("assets", "how_to_play_6_3.png")),
                pygame.image.load(path.join("assets", "how_to_play_6_4.png")),
            ],
            animation_interval=600,
        ),
        HowToPlayPart(
            [
                I18N_INSTANCE.t("how_to_play_starvation_longest_1"),
                I18N_INSTANCE.t("how_to_play_starvation_longest_2"),
            ],
            [
                pygame.image.load(path.join("assets", "how_to_play_7_0.png")),
                pygame.image.load(path.join("assets", "how_to_play_7_1.png")),
            ],
        ),
        HowToPlayPart(
            [I18N_INSTANCE.t("how_to_play_graceful_termination")],
            [pygame.image.load(path.join("assets", "how_to_play_8_0.png"))],
        ),
        HowToPlayPart(
            [
                I18N_INSTANCE.t("how_to_play_blocked_1"),
                I18N_INSTANCE.t("how_to_play_blocked_2"),
            ],
            [pygame.image.load(path.join("assets", "how_to_play_9_0.png"))],
        ),
        HowToPlayPart(
            [
                I18N_INSTANCE.t("how_to_play_io_bar_1"),
                I18N_INSTANCE.t("how_to_play_io_bar_2"),
            ],
            [
                pygame.image.load(path.join("assets", "how_to_play_10_0.png")),
                pygame.image.load(path.join("assets", "how_to_play_10_1.png")),
            ],
        ),
        HowToPlayPart(
            [
                I18N_INSTANCE.t("how_to_play_memory_1"),
                I18N_INSTANCE.t("how_to_play_memory_2"),
            ],
            [pygame.image.load(path.join("assets", "how_to_play_11_0.png"))],
        ),
        HowToPlayPart(
            [
                I18N_INSTANCE.t("how_to_play_disk_1"),
                I18N_INSTANCE.t("how_to_play_disk_2"),
            ],
            [
                pygame.image.load(path.join("assets", "how_to_play_12_0.png")),
                pygame.image.load(path.join("assets", "how_to_play_12_1.png")),
            ],
        ),
        HowToPlayPart(
            [
                I18N_INSTANCE.t("how_to_play_page_swap_1"),
                I18N_INSTANCE.t("how_to_play_page_swap_2"),
            ],
            [
                pygame.image.load(path.join("assets", "how_to_play_13_0.png")),
                pygame.image.load(path.join("assets", "how_to_play_13_1.png")),
            ],
            animation_interval=200,
        ),
        HowToPlayPart(
            [I18N_INSTANCE.t("how_to_play_swap_needed")],
            [pygame.image.load(path.join("assets", "how_to_play_14_0.png"))],
            animation_interval=200,
        ),
        HowToPlayPart(
            [
                I18N_INSTANCE.t("how_to_play_reboot_1"),
                I18N_INSTANCE.t("how_to_play_reboot_2"),
            ],
            [pygame.image.load(path.join("assets", "how_to_play_15_0.png"))],
        ),
    ]


class HowToPlay(Scene):
    def __init__(self):
        super().__init__("how_to_play")

        self.background_color = Color.LIGHT_GREY

        self._parts = []
        self._current_part_id = 0
        self._previous_button = None
        self._next_button = None
        self._current_time = 0

    def setup(self):
        self._scene_objects = []

        self._parts = _parts()

        self._current_part_id = 0
        self._scene_objects.append(self._parts[self._current_part_id])

        self._previous_button = Button("<", self._go_to_previous_part)
        self._previous_button.view.set_xy(52, self.screen.get_height() - 78)
        self._scene_objects.append(self._previous_button)

        self._next_button = Button(">", self._go_to_next_part)
        self._next_button.view.set_xy(
            self.screen.get_width() - self._next_button.view.width - 52,
            self.screen.get_height() - 78,
        )
        self._scene_objects.append(self._next_button)

    def _go_to_previous_part(self):
        if self._current_part_id == 0:
            self._return_to_main_menu()
        else:
            self._scene_objects.remove(self._previous_button)
            self._scene_objects.remove(self._next_button)
            self._scene_objects.remove(self._parts[self._current_part_id])

            self._current_part_id -= 1
            self._parts[self._current_part_id].initial_time = self._current_time

            self._scene_objects.append(self._parts[self._current_part_id])
            self._scene_objects.append(self._previous_button)
            self._scene_objects.append(self._next_button)

    def _go_to_next_part(self):
        if self._current_part_id == len(self._parts) - 1:
            self._return_to_main_menu()
        else:
            self._scene_objects.remove(self._previous_button)
            self._scene_objects.remove(self._next_button)
            self._scene_objects.remove(self._parts[self._current_part_id])

            self._current_part_id += 1
            self._parts[self._current_part_id].initial_time = self._current_time

            self._scene_objects.append(self._parts[self._current_part_id])
            self._scene_objects.append(self._previous_button)
            self._scene_objects.append(self._next_button)

    def _return_to_main_menu(self):
        self.scene_manager.start_scene("main_menu")

    def update(self, current_time, events):
        self._current_time = current_time
        for scene_object in list(self._scene_objects):
            scene_object.update(current_time, events)
