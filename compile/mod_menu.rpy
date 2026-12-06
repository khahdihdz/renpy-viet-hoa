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


# Nút nổi nhỏ gọn
screen mod_button():
    zorder 1000
    textbutton "MOD":
        action ToggleScreen("mod_menu")
        xpos 0.97
        ypos 0.02
        xanchor 1.0
        yanchor 0.0
        background "#000000cc"
        hover_background "#333333ee"
        xysize (52, 32)
        text_size 14


# Menu chính — bố cục gọn, rõ ràng
screen mod_menu():
    zorder 2000
    modal True
    frame:
        align (0.5, 0.5)
        xsize 680
        ysize 500
        background "#0b0b0ff4"
        padding (14, 12)
        has vbox
        spacing 6

        # Header
        hbox:
            label "MENU MOD" text_size 20 text_color "#00ffaa"
            null width 340
            textbutton "Đóng":
                action Hide("mod_menu")
                xalign 1.0

        # Hành động nhanh
        hbox:
            spacing 6
            textbutton "MAX TÌNH CẢM" action Function(mod_max_love)
            textbutton "MỞ KHÓA ROUTE" action Function(mod_unlock_paths)

        # Nội dung cuộn
        viewport:
            scrollbars "vertical"
            mousewheel True
            ysize 380
            has vbox
            spacing 8

            label "ĐIỂM TÌNH CẢM" text_size 15 text_color "#ffcc66"
            grid 2 6:
                spacing 6
                for name, label in MOD_LOVE_STATS:
                    hbox:
                        spacing 3
                        text label min_width 82 size 14
                        text str(mod_get(name)) min_width 26 size 14 color "#ffcc66"
                        textbutton "+1" action Function(mod_add, name, 1) text_size 12
                        textbutton "+5" action Function(mod_add, name, 5) text_size 12
                        textbutton "MAX" action SetVariable(name, 100) text_size 12
                        textbutton "0" action SetVariable(name, 0) text_size 12

            label "MỞ KHÓA ROUTE" text_size 15 text_color "#ffcc66"
            grid 2 7:
                spacing 6
                for name, label in MOD_PATH_FLAGS:
                    hbox:
                        spacing 3
                        text label min_width 82 size 14
                        text str(mod_get(name)) min_width 34 size 14
                        textbutton "BẬT" action SetVariable(name, True) text_size 12
                        textbutton "TẮT" action SetVariable(name, False) text_size 12
