# ============================================================
#  mod_menu.rpy — Evermore Mod/Cheat Menu (tự chứa, an toàn)
# ============================================================

init -100 python:
    MOD_LOVE_STATS = [
        ("tia_love",     "Tia"),
        ("e_love",       "Emily"),
        ("j_love",       "Jessie"),
        ("m_love",       "Melanie"),
        ("n_love",       "Natalie"),
        ("c_love",       "Chloe"),
        ("t_love",       "Tamia"),
        ("cam_love",     "Camilla"),
        ("a_love",       "Aria"),
        ("bella_love",   "Bella"),
        ("aurora_love",  "Aurora"),
        ("maddie_love",  "Maddie"),
    ]

    MOD_PATH_FLAGS = [
        ("Emily_path",    "Emily"),
        ("Natalie_path",  "Natalie"),
        ("Melanie_path",  "Melanie"),
        ("Jessie_path",   "Jessie"),
        ("Chloe_path",    "Chloe"),
        ("Aria_path",     "Aria"),
        ("Tamia_path",    "Tamia"),
        ("Camilla_path",  "Camilla"),
        ("Tia_path",      "Tia"),
        ("Bella_path",    "Bella"),
        ("Tita_path",     "Tita"),
        ("Aurora_path",   "Aurora"),
        ("Maddie_path",   "Maddie"),
    ]

    def mod_get(name, default=0):
        v = getattr(store, name, default)
        if isinstance(v, bool):
            return "BẬT" if v else "TẮT"
        return v

    def mod_set(name, value):
        setattr(store, name, value)
        renpy.restart_interaction()

    def mod_add(name, delta, cap=100):
        v = getattr(store, name, 0)
        if not isinstance(v, (int, float)):
            v = 0
        mod_set(name, min(v + delta, cap))

    def mod_max_love():
        for n, _ in MOD_LOVE_STATS:
            setattr(store, n, 100)
        renpy.restart_interaction()

    def mod_unlock_paths():
        for n, _ in MOD_PATH_FLAGS:
            setattr(store, n, True)
        renpy.restart_interaction()

    config.overlay_screens.append("mod_button")


screen mod_button():
    zorder 1000
    textbutton "MOD":
        action ToggleScreen("mod_menu")
        xpos 0.96
        ypos 0.02
        xanchor 1.0
        yanchor 0.0


screen mod_menu():
    zorder 2000
    modal True
    frame:
        align (0.5, 0.5)
        xsize 620
        ysize 560
        has vbox
        spacing 6

        hbox:
            label "MENU MOD"
            textbutton "Đóng" action Hide("mod_menu")

        hbox:
            textbutton "Max tình cảm" action Function(mod_max_love)
            textbutton "Mở khóa route" action Function(mod_unlock_paths)

        viewport:
            scrollbars "vertical"
            mousewheel True
            xsize 600
            ysize 430
            has vbox
            spacing 4

            label "Điểm tình cảm"
            for name, label in MOD_LOVE_STATS:
                hbox:
                    text label min_width 120
                    text str(mod_get(name)) min_width 40
                    textbutton "+1" action Function(mod_add, name, 1)
                    textbutton "+5" action Function(mod_add, name, 5)
                    textbutton "MAX" action SetVariable(name, 100)
                    textbutton "0" action SetVariable(name, 0)

            label "Mở khóa route"
            for name, label in MOD_PATH_FLAGS:
                hbox:
                    text label min_width 120
                    text str(mod_get(name)) min_width 40
                    textbutton "BẬT" action SetVariable(name, True)
                    textbutton "TẮT" action SetVariable(name, False)
