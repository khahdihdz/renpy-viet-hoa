screen menuChoice:
    modal True

    imagemap:
        idle "gui/menu/menuChoiceIdle.png"
        hover "gui/menu/menuChoiceHover.png"


        hotspot (95, 166, 430, 900) clicked [ShowMenu("girlsMenuMainOne"), Hide("menuChoice")]



        hotspot (750, 0, 500, 1080) clicked [ShowMenu("everloreHome"), Hide("menuChoice")]



        hotspot (1290, 120, 540, 970) clicked [ShowMenu("beastiaryCategories"), Hide("menuChoice")]



        hotspot (0, 0, 142, 135) clicked Return()


        hotspot (1802, 16, 101, 102) clicked Return()

    text "In development. Some elements may be missing." xalign 0.5

screen girlsMenuMainOne:
    modal True
    add "gui/menu/girlsMenu.png"
    add "gui/menu/girlsTitle.png" xalign 0.5

    imagebutton:
        idle "gui/menu/beastiaryIdle.png"
        hover "gui/menu/beastiaryHover.png"
        action [ShowMenu("beastiaryCategories"), Hide("girlsMenuMainOne")]

    imagebutton:
        xalign 1.0
        idle "gui/menu/everloreButtonIdle.png"
        hover "gui/menu/everloreButtonHover.png"
        action [ShowMenu("everloreHome"), Hide("girlsMenuMainOne")]

    imagebutton:
        yalign 1.0
        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("menuChoice"), Hide("girlsMenuMainOne")]

    grid 3 2:
        xalign 0.5
        yalign 0.5


        imagebutton:
            focus_mask True
            idle "gui/menu/girlCircles/emilyIdle.png"
            hover "gui/menu/girlCircles/emilyHover.png"
            insensitive "gui/menu/girlCircles/girlLocked.png"
            action [ShowMenu("emilyGalleryOne"), Hide("girlsMenuMainOne")]

        imagebutton:
            focus_mask True
            idle "gui/menu/girlCircles/jessieIdle.png"
            hover "gui/menu/girlCircles/jessieHover.png"
            insensitive "gui/menu/girlCircles/girlLocked.png"
            action [ShowMenu("jessieGalleryOne"), Hide("girlsMenuMainOne")]

        imagebutton:
            focus_mask True
            idle "gui/menu/girlCircles/melanieIdle.png"
            hover "gui/menu/girlCircles/melanieHover.png"
            insensitive "gui/menu/girlCircles/girlLocked.png"
            action [ShowMenu("melanieGalleryOne"), Hide("girlsMenuMainOne")]


        imagebutton:
            focus_mask True
            idle "gui/menu/girlCircles/natalieIdle.png"
            hover "gui/menu/girlCircles/natalieHover.png"
            insensitive "gui/menu/girlCircles/girlLocked.png"
            action [ShowMenu("natalieGalleryOne"), Hide("girlsMenuMainOne")]

        if camillaMet:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/camillaIdle.png"
                hover "gui/menu/girlCircles/camillaHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("camillaGalleryOne"), Hide("girlsMenuMainOne")]
        else:
            null
        if bellaMet:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/bellaIdle.png"
                hover "gui/menu/girlCircles/bellaHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("bellaGalleryOne"), Hide("girlsMenuMainOne")]
        else:
            null


    imagebutton:
        focus_mask True
        xalign 0.1
        yalign 0.5
        idle "gui/menu/girlLeftIdle.png"
        hover "gui/menu/girlLeftHover.png"
        action [ShowMenu("girlsMenuMainThree"), Hide("girlsMenuMainOne")]

    imagebutton:
        focus_mask True
        xalign 0.9
        yalign 0.5
        idle "gui/menu/girlRightIdle.png"
        hover "gui/menu/girlRightHover.png"
        action [ShowMenu("girlsMenuMainTwo"), Hide("girlsMenuMainOne")]


    text "1/3" size 55 yalign 0.95 xalign 0.5


screen girlsMenuMainTwo:
    modal True
    add "gui/menu/girlsMenu.png"
    add "gui/menu/girlsTitle.png" xalign 0.5

    imagebutton:
        idle "gui/menu/beastiaryIdle.png"
        hover "gui/menu/beastiaryHover.png"
        action [ShowMenu("beastiaryCategories"), Hide("girlsMenuMainTwo")]

    imagebutton:
        xalign 1.0
        idle "gui/menu/everloreButtonIdle.png"
        hover "gui/menu/everloreButtonHover.png"
        action [ShowMenu("everloreHome"), Hide("girlsMenuMainTwo")]

    imagebutton:
        yalign 1.0
        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("menuChoice"), Hide("girlsMenuMainTwo")]

    grid 3 2:
        xalign 0.5
        yalign 0.5


        if ariaMet:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/ariaIdle.png"
                hover "gui/menu/girlCircles/ariaHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("ariaGalleryOne"), Hide("girlsMenuMainTwo")]
        else:
            null

        if chloeMet:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/chloeIdle.png"
                hover "gui/menu/girlCircles/chloeHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("chloeGalleryOne"), Hide("girlsMenuMainTwo")]
        else:
            null

        if chloeMet:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/tamiaIdle.png"
                hover "gui/menu/girlCircles/tamiaHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("tamiaGalleryOne"), Hide("girlsMenuMainTwo")]
        else:
            null


        if bellaMet:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/auroraIdle.png"
                hover "gui/menu/girlCircles/auroraHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("auroraGalleryOne"), Hide("girlsMenuMainTwo")]
        else:
            null

        if bellaMet:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/marianneIdle.png"
                hover "gui/menu/girlCircles/marianneHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("marianneGalleryOne"), Hide("girlsMenuMainTwo")]
        else:
            null

        if bellaMet:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/reynaIdle.png"
                hover "gui/menu/girlCircles/reynaHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("reynaGalleryOne"), Hide("girlsMenuMainTwo")]
        else:
            null



    imagebutton:
        focus_mask True
        xalign 0.1
        yalign 0.5
        idle "gui/menu/girlLeftIdle.png"
        hover "gui/menu/girlLeftHover.png"
        action [ShowMenu("girlsMenuMainOne"), Hide("girlsMenuMainTwo")]

    imagebutton:
        focus_mask True
        xalign 0.9
        yalign 0.5
        idle "gui/menu/girlRightIdle.png"
        hover "gui/menu/girlRightHover.png"
        action [ShowMenu("girlsMenuMainThree"), Hide("girlsMenuMainTwo")]


    text "2/3" size 55 yalign 0.95 xalign 0.5



screen girlsMenuMainThree:
    modal True
    add "gui/menu/girlsMenu.png"
    add "gui/menu/girlsTitle.png" xalign 0.5

    imagebutton:
        idle "gui/menu/beastiaryIdle.png"
        hover "gui/menu/beastiaryHover.png"
        action [ShowMenu("beastiaryCategories"), Hide("girlsMenuMainThree")]

    imagebutton:
        xalign 1.0
        idle "gui/menu/everloreButtonIdle.png"
        hover "gui/menu/everloreButtonHover.png"
        action [ShowMenu("everloreHome"), Hide("girlsMenuMainThree")]

    imagebutton:
        yalign 1.0
        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("menuChoice"), Hide("girlsMenuMainThree")]

    grid 3 2:
        xalign 0.5
        yalign 0.5


        if nornFirstMeeting:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/skuldIdle.png"
                hover "gui/menu/girlCircles/skuldHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("skuldGalleryOne"), Hide("girlsMenuMainThree")]
        else:
            null

        if nornFirstMeeting:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/urdiIdle.png"
                hover "gui/menu/girlCircles/urdiHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("urdiGalleryOne"), Hide("girlsMenuMainThree")]
        else:
            null

        if nornFirstMeeting:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/verdandiIdle.png"
                hover "gui/menu/girlCircles/verdandiHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("verdandiGalleryOne"), Hide("girlsMenuMainThree")]
        else:
            null


        if godsDiscovered:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/tiaIdle.png"
                hover "gui/menu/girlCircles/tiaHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("tiaGalleryOne"), Hide("girlsMenuMainThree")]
        else:
            null

        if godsDiscovered:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/maddieIdle.png"
                hover "gui/menu/girlCircles/maddieHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("maddieGalleryOne"), Hide("girlsMenuMainThree")]
        else:
            null

        if Tita_path:
            imagebutton:
                focus_mask True
                idle "gui/menu/girlCircles/titaniaIdle.png"
                hover "gui/menu/girlCircles/titaniaHover.png"
                insensitive "gui/menu/girlCircles/girlLocked.png"
                action [ShowMenu("titaniaGalleryOne"), Hide("girlsMenuMainThree")]
        else:
            null



    imagebutton:
        focus_mask True
        xalign 0.1
        yalign 0.5
        idle "gui/menu/girlLeftIdle.png"
        hover "gui/menu/girlLeftHover.png"
        action [ShowMenu("girlsMenuMainTwo"), Hide("girlsMenuMainThree")]

    imagebutton:
        focus_mask True
        xalign 0.9
        yalign 0.5
        idle "gui/menu/girlRightIdle.png"
        hover "gui/menu/girlRightHover.png"
        action [ShowMenu("girlsMenuMainOne"), Hide("girlsMenuMainThree")]


    text "3/3" size 55 yalign 0.95 xalign 0.5
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
