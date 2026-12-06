# ============================================================
#  mod_menu.rpy — Evermore Mod/Cheat Menu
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


# Nút nổi nhỏ, tông màu hợp game
screen mod_button():
    zorder 1000
    textbutton "MOD":
        action ToggleScreen("mod_menu")
        xpos 0.97
        ypos 0.02
        xanchor 1.0
        yanchor 0.0
        background "#000000cc"
        hover_background "#1f2833"
        xysize (60, 32)
        text_size 13
        text_color "#00d1a0"


# Menu chính — UI tối, gọn, phân khu rõ
screen mod_menu():
    zorder 2000
    modal True

    add "#000000aa"

    frame:
        align (0.5, 0.5)
        xsize 700
        ysize 540
        background "#0d1017"
        padding (0, 0)
        has vbox
        spacing 0

        # Thanh tiêu đề
        frame:
            xfill True
            background "#161c28"
            padding (14, 10)
            hbox:
                text "MOD MENU" size 20 bold True color "#00d1a0"
                null width 270
                textbutton "ĐÓNG":
                    action Hide("mod_menu")
                    background "#2a3340"
                    hover_background "#3a4656"
                    text_size 13
                    text_color "#e6edf3"

        # Hành động nhanh
        hbox:
            xfill True
            spacing 8
            padding (12, 10)
            textbutton "MAX TÌNH CẢM":
                action Function(mod_max_love)
                background "#1c2430"
                hover_background "#2a3340"
                text_size 14
                text_color "#e6edf3"
            textbutton "MỞ KHÓA ROUTE":
                action Function(mod_unlock_paths)
                background "#1c2430"
                hover_background "#2a3340"
                text_size 14
                text_color "#e6edf3"

        # Nội dung
        viewport:
            scrollbars "vertical"
            mousewheel True
            xfill True
            ysize 400
            has vbox
            spacing 10
            left_padding 14
            right_padding 14
            top_padding 6

            text "ĐIỂM TÌNH CẢM" size 15 bold True color "#00d1a0"
            grid 2 6:
                spacing 6
                for name, label in MOD_LOVE_STATS:
                    hbox:
                        spacing 3
                        text label min_width 82 size 14 color "#e6edf3"
                        text str(mod_get(name)) min_width 26 size 14 color "#00d1a0"
                        textbutton "+1":
                            action Function(mod_add, name, 1)
                            text_size 12
                        textbutton "+5":
                            action Function(mod_add, name, 5)
                            text_size 12
                        textbutton "MAX":
                            action SetVariable(name, 100)
                            text_size 12
                        textbutton "0":
                            action SetVariable(name, 0)
                            text_size 12

            null height 2
            text "MỞ KHÓA ROUTE" size 15 bold True color "#00d1a0"
            grid 2 7:
                spacing 6
                for name, label in MOD_PATH_FLAGS:
                    hbox:
                        spacing 3
                        text label min_width 82 size 14 color "#e6edf3"
                        text str(mod_get(name)) min_width 34 size 14 color "#00d1a0"
                        textbutton "BẬT":
                            action SetVariable(name, True)
                            text_size 12
                        textbutton "TẮT":
                            action SetVariable(name, False)
                            text_size 12
