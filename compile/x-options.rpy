

define config.name = _("Evermore")

define build.itch_project = "Prometheus/Evermore"



define gui.show_name = False




define config.version = "0.5.1compressed"




define gui.about = _p("""
{b}Game Developer:{/b}\n
Prometheus

{a=https://www.patreon.com/PrometheusEVN}Patreon{/a}, {a=https://prometheusevn.itch.io/evermore}Itch.io{/a}, {a=https://discord.gg/wnh4XxrAQ8}Discord{/a}
""")





define build.name = "Evermore"







define config.has_sound = True
define config.has_music = True
define config.has_voice = True














define config.main_menu_music = "audio/songs/royalty.mp3"









define config.enter_transition = dissolve
define config.exit_transition = dissolve




define config.intra_transition = dissolve




define config.after_load_transition = None




define config.end_game_transition = None
















define config.window = "auto"




define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)







default preferences.text_cps = 0





default preferences.afm_time = 15
















define config.save_directory = "Evermore-1639718682"






define config.window_icon = "gui/window_icon.png"







init python:




















    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('game/**.rpy', None)
    build.classify('game/**.rpyc', 'archive')
    build.classify('game/**.jpg', 'archive')
    build.classify('game/**.png', 'archive')
    build.classify('game/**.ogg', 'archive')
    build.classify('game/**.mp3', 'archive')
    build.classify('game/**.wav', 'archive')
    build.classify('game/**.webp', 'archive')
    build.classify('game/**.webm', 'archive')









    build.documentation('*.html')
    build.documentation('*.txt')
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
