# i18n analysis

This directory collects notes about localization and UI surface area for `youre-the-os`.

## Current status

- **Languages detected:** 1
  - English only
- **Localization system:** none found
  - No `i18n`, `locale`, or translation resource layer in `src/`
  - Visible UI text is hard-coded in English
- **Main player-facing UI surfaces:** 3
  - `Main Menu`
  - `How to Play`
  - `Stage` / gameplay
- **Modal / overlay UI surfaces:** at least 5
  - `About` dialog
  - `Hotkeys` dialog
  - `Custom Settings` dialog
  - `In-game Menu` dialog
  - `Game Over` dialog

## UI map

```mermaid
flowchart TD
    A[Game] --> B[Main Menu]
    A --> C[How to Play]
    A --> D[Stage / Gameplay]

    D --> E[About Dialog]
    D --> F[Hotkeys Dialog]
    D --> G[Custom Settings Dialog]
    D --> H[In-game Menu Dialog]
    D --> I[Game Over Dialog]
```

## Where the English text lives today

```mermaid
mindmap
  root((Hard-coded text))
    scenes
      main_menu.py
      how_to_play.py
      stage.py
    scene_objects
      game_over_dialog.py
      in_game_menu_dialog.py
      about_dialog.py
      hotkey_dialog.py
      custom_settings_dialog.py
```

## Why this matters

The game currently ships as a single-language experience. That keeps the code simple, but it also means:

- every new UI string is embedded directly in Python files
- adding a second language would require searching and replacing many scattered literals
- UI text cannot be switched at runtime without structural changes

## Suggested i18n direction

A lightweight future structure could be:

```mermaid
flowchart LR
    A[UI code] --> B[Translation lookup helper]
    B --> C[en resource file]
    B --> D[fr resource file]
    B --> E[other locales]
```

A practical next step would be to introduce a tiny translation module and move user-facing strings into resource dictionaries or files by locale.

## Notes from the current codebase

- The project is built on `pygame-ce` and uses `pygbag` for web builds.
- That makes Python a good fit for fast iteration and for sharing the same codebase across desktop and web targets.
- There is no evidence of compiled-language tooling in the current project layout.
