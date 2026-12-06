# ============================================================
#  mod_menu.rpy — Evermore Mod/Cheat Menu (tự chứa, độc lập)
#  Bản tiếng Việt
#
#  File này KHÔNG sửa bất kỳ script gốc nào của game. Nó chỉ đọc/ghi
#  biến trạng thái qua store của Ren'Py, nên khi game cập nhật phiên
#  bản mới, chỉ cần chèn lại đúng file này vào assets/x-game/ là xong.
# ============================================================

init -100 python:
    # --- Danh sách chỉ số tình cảm: (tên biến, tên hiển thị) ---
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
        # ("tita_love", "Tita") bị bỏ vì giá trị gốc là chuỗi "Unclear"
    ]

    # --- Cờ mở khóa route: (tên biến, tên hiển thị) ---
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
        if isinstance(v, str):
            return v
        return v

    def mod_set(name, value):
        setattr(store, name, value)
        renpy.restart_interaction()

    def mod_add(name, delta, cap=100):
        cur = getattr(store, name, 0)
        if not isinstance(cur, (int, float)):
            cur = 0
        mod_set(name, min(cur + delta, cap))

    def mod_max_love():
        for n, _ in MOD_LOVE_STATS:
            setattr(store, n, 100)
        renpy.restart_interaction()

    def mod_unlock_paths():
        for n, _ in MOD_PATH_FLAGS:
            setattr(store, n, True)
        renpy.restart_interaction()

    # --- Nút nổi luôn hiển thị trên mọi màn hình ---
    config.overlay_screens.append("mod_button")

    # --- Phím tắt (khi chơi trên máy có bàn phím) ---
    def _mod_toggle():
        if renpy.get_screen("mod_menu"):
            renpy.hide_screen("mod_menu")
        else:
            renpy.show_screen("mod_menu")

    config.keymap["mod_menu_toggle"] = ["ctrl_M"]
    config.underlay.append(renpy.Keymap(mod_menu_toggle=[Function(_mod_toggle)]))


# Nút nổi (có thể kéo bằng cách giữ vào ô)
screen mod_button():
    zorder 1000
    drag:
        drag_name "mod_button_drag"
        drag_handle (0, 0, 96, 44)
        xpos 0.96
        ypos 0.02
        xanchor 1.0
        yanchor 0.0
        textbutton "⚙ MOD":
            action ToggleScreen("mod_menu")
            text_color "#ffffff"
            background "#000000cc"
            hover_background "#333333ee"
            xysize (96, 44)


# Menu cheat chính
screen mod_menu():
    zorder 2000
    modal True
    frame:
        align (0.5, 0.5)
        xsize 620
        ysize 560
        background "#000000ee"
        style_prefix "mod_menu"
        has vbox
        spacing 6

        hbox:
            label "MOD MENU" xalign 0.0 text_color "#00ffaa"
            null width 220
            textbutton "ĐÓNG":
                action Hide("mod_menu")
                xalign 1.0

        hbox:
            textbutton "MAX TÌNH CẢM":
                action Function(mod_max_love)
            textbutton "MỞ KHÓA ROUTE":
                action Function(mod_unlock_paths)

        viewport:
            scrollbars "vertical"
            mousewheel True
            xsize 600
            ysize 430
            has vbox
            spacing 4

            label "Điểm tình cảm" text_color "#ffcc66"
            for name, label in MOD_LOVE_STATS:
                hbox:
                    text label:
                        min_width 120
                    text str(mod_get(name)):
                        min_width 40
                    textbutton "+1":
                        action Function(mod_add, name, 1)
                    textbutton "+5":
                        action Function(mod_add, name, 5)
                    textbutton "MAX":
                        action Function(mod_set, name, 100)
                    textbutton "0":
                        action Function(mod_set, name, 0)

            null height 12
            label "Mở khóa route" text_color "#ffcc66"
            for name, label in MOD_PATH_FLAGS:
                hbox:
                    text label:
                        min_width 120
                    text str(mod_get(name)):
                        min_width 40
                    textbutton "BẬT":
                        action Function(mod_set, name, True)
                    textbutton "TẮT":
                        action Function(mod_set, name, False)
