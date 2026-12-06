screen emilyProfile:
    modal True

    add "emilyProfileImage"

    add "gui/menu/profileOverlays/emilyProfileSmoke.png"


    text "[e]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Adoptive Sister" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 19" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[e_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Emily_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5


screen emilyGalleryOne:
    modal True
    use emilyProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15



                imagebutton:

                    action Replay("efuckfirst", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("efuckfirst") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/emilyCampIdle.webp"
                    hover "gui/menu/galleryImages/emilyCampHover.webp"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Emily Camping Sex"

                imagebutton:
                    action Replay("mandeshop", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("mandeshop") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/emilyMelanieSuckTheRedRangerIdle.webp"
                    hover "gui/menu/galleryImages/emilyMelanieSuckTheRedRangerHover.webp"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Emily and Melanie Blowjob"

                imagebutton:
                    action Replay("emilyMarianneFuck", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("emilyMarianneFuck") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/emilyMarianneFuckIdle.png"
                    hover "gui/menu/galleryImages/emilyMarianneFuckHover.png"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"

                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainOne"), Hide("emilyGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"
            action [ShowMenu("emilyLore"), Hide("emilyGalleryOne")]

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("emilyOutfitSelect"), Hide("emilyGalleryOne")]

screen emilyOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/emilyOverallsSelectIdle.png"
            hover "gui/menu/girlBackgrounds/emilyOverallsSelectHover.png"
            action [SetVariable("emilyOutfit", "Overalls"), ShowMenu("emilyGalleryOne"), Hide("emilyOutfitSelect")]

        if renpy.seen_label("Return_home"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/emilyWhiteTopSelectIdle.png"
                hover "gui/menu/girlBackgrounds/emilyWhiteTopSelectHover.png"
                action [SetVariable("emilyOutfit", "WhiteTop"), ShowMenu("emilyGalleryOne"), Hide("emilyOutfitSelect")]
        else:
            null

        if renpy.seen_label("v2_start"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/emilyUnderwearSelectIdle.png"
                hover "gui/menu/girlBackgrounds/emilyUnderwearSelectHover.png"
                action [SetVariable("emilyOutfit", "Underwear"), ShowMenu("emilyGalleryOne"), Hide("emilyOutfitSelect")]
        else:
            null

        if renpy.seen_label("End_day2"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/emilyBlueTopSelectIdle.png"
                hover "gui/menu/girlBackgrounds/emilyBlueTopHoverIdle.png"
                action [SetVariable("emilyOutfit", "BlueTop"), ShowMenu("emilyGalleryOne"), Hide("emilyOutfitSelect")]
        else:
            null

        if renpy.seen_label("End_day2"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/emilyBlueCropSelectIdle.png"
                hover "gui/menu/girlBackgrounds/emilyBlueCropSelectHover.png"
                action [SetVariable("emilyOutfit", "BlueCrop"), ShowMenu("emilyGalleryOne"), Hide("emilyOutfitSelect")]
        else:
            null




        if renpy.seen_label("efuckfirst"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/emilyNudeSelectIdle.png"
                hover "gui/menu/girlBackgrounds/emilyNudeSelectHover.png"
                action [SetVariable("emilyOutfit", "Nude"), ShowMenu("emilyGalleryOne"), Hide("emilyOutfitSelect")]
        else:
            null

        if renpy.seen_label("evermoreFestivalStart"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/emilyDvaSuitSelectIdle.png"
                hover "gui/menu/girlBackgrounds/emilyDvaSuitSelectHover.png"
                action [SetVariable("emilyOutfit", "DvaSuit"), ShowMenu("emilyGalleryOne"), Hide("emilyOutfitSelect")]
        else:
            null



        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


screen melanieProfile:
    modal True

    add "melanieProfileImage"

    add "gui/menu/profileOverlays/melanieProfileSmoke.png"


    text "[m]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Adoptive Sister" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 21" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[m_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Melanie_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5


screen melanieGalleryOne:
    modal True
    use melanieProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15

                imagebutton:
                    action Replay("Melanie_Fondling", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("Melanie_Fondling") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/melanieBlowjobIdle.webp"
                    hover "gui/menu/galleryImages/melanieBlowjobHover.webp"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Melanie Locker Room"

                imagebutton:
                    action Replay("Melanie_Cunnilingus", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("Melanie_Cunnilingus") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/melanieCuniIdle.webp"
                    hover "gui/menu/galleryImages/melanieCuniHover.webp"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Melanie Pussy Eating"

                imagebutton:
                    action Replay("mandeshop", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("mandeshop") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/emilyMelanieSuckTheRedRangerIdle.webp"
                    hover "gui/menu/galleryImages/emilyMelanieSuckTheRedRangerHover.webp"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Emily and Melanie Blowjob"

                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainOne"), Hide("melanieGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"
            action [ShowMenu("melanieLore"), Hide("melanieGalleryOne")]

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("melanieOutfitSelect"), Hide("melanieGalleryOne")]

screen melanieOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/melaniePinkTopSelectIdle.png"
            hover "gui/menu/girlBackgrounds/melaniePinkTopSelectHover.png"
            action [SetVariable("melanieOutfit", "PinkTop"), ShowMenu("melanieGalleryOne"), Hide("melanieOutfitSelect")]

        if renpy.seen_label("evermoreFestivalStart"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/melanieChunLiSelectIdle.png"
                hover "gui/menu/girlBackgrounds/melanieChunLiSelectHover.png"
                action [SetVariable("melanieOutfit", "ChunLi"), ShowMenu("melanieGalleryOne"), Hide("melanieOutfitSelect")]
        else:
            null

        if renpy.seen_label("jAndMTraining"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/melanieBattleSuitSelectIdle.png"
                hover "gui/menu/girlBackgrounds/melanieBattleSuitSelectHover.png"
                action [SetVariable("melanieOutfit", "BattleSuit"), ShowMenu("melanieGalleryOne"), Hide("melanieOutfitSelect")]
        else:
            null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


screen jessieProfile:
    modal True

    add "jessieProfileImage"

    add "gui/menu/profileOverlays/jessieProfileWatercolor.png"


    text "[j]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Adoptive Sister" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 18" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[j_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Jessie_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5


screen jessieGalleryOne:
    modal True
    use jessieProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"
                action [ShowMenu("jessieGalleryTwo"), Hide("jessieGalleryOne")]

            grid 2 2:
                spacing 10
                ypos 15

                imagebutton:
                    action Replay("Jessie_Skinny_Dip", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("Jessie_Hot_Spring_Nude") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/jessieSkinnyDipIdle.png"
                    hover "gui/menu/galleryImages/jessieSkinnyDipHover.png"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Jessie Skinny Dipping"
                imagebutton:
                    action Replay("Jessie_Masturbation", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("Jessie_Masturbation") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/jessieMasturbatingIdle.png"
                    hover "gui/menu/galleryImages/jessieMasturbatingHover.png"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Jessie Masturbating"

                imagebutton:
                    action Replay("Aria_Jessie_Skinny_Dip", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("Aria_Jessie_Skinny_Dip") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/jessieAriaIdle.png"
                    hover "gui/menu/galleryImages/jessieAriaHover.png"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Jessie and Aria Skinny Dipping"

                imagebutton:
                    action Replay("jessieDickTouch", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("jessieDickTouch") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/jessieShowerIdle.png"
                    hover "gui/menu/galleryImages/jessieShowerHover.png"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Jessie's science experiment"


            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"
                action [ShowMenu("jessieGalleryTwo"), Hide("jessieGalleryOne")]

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainOne"), Hide("jessieGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"
            action [ShowMenu("jessieLore"), Hide("jessieGalleryOne")]

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("jessieOutfitSelect"), Hide("jessieGalleryOne")]


screen jessieGalleryTwo:
    modal True
    use jessieProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"
                action [ShowMenu("jessieGalleryOne"), Hide("jessieGalleryTwo")]

            grid 2 2:
                spacing 10
                ypos 15

                imagebutton:
                    action Replay("JessiePoliceTease", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("JessiePoliceTease") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/jessiePoliceIdle.png"
                    hover "gui/menu/galleryImages/jessiePoliceHover.png"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Jessie Police Roleplay"

                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"


            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"
                action [ShowMenu("jessieGalleryOne"), Hide("jessieGalleryTwo")]

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainOne"), Hide("jessieGalleryTwo")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"
            action [ShowMenu("jessieLore"), Hide("jessieGalleryTwo")]

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("jessieOutfitSelect"), Hide("jessieGalleryTwo")]

screen jessieOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/jessieRedTopSelectIdle.png"
            hover "gui/menu/girlBackgrounds/jessieRedTopSelectHover.png"
            action [SetVariable("jessieOutfit", "RedTop"), ShowMenu("jessieGalleryOne"), Hide("jessieOutfitSelect")]

        if renpy.seen_label("Melanie_Talk"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/jessieBikiniSelectIdle.png"
                hover "gui/menu/girlBackgrounds/jessieBikiniSelectHover.png"
                action [SetVariable("jessieOutfit", "Bikini"), ShowMenu("jessieGalleryOne"), Hide("jessieOutfitSelect")]
        else:
            null

        if renpy.seen_label("Jessie_Masturbation"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/jessieNudeSelectIdle.png"
                hover "gui/menu/girlBackgrounds/jessieNudeSelectHover.png"
                action [SetVariable("jessieOutfit", "Nude"), ShowMenu("jessieGalleryOne"), Hide("jessieOutfitSelect")]
        else:
            null

        if renpy.seen_label("jAndMTraining"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/jessieArmorSelectIdle.png"
                hover "gui/menu/girlBackgrounds/jessieArmorSelectHover.png"
                action [SetVariable("jessieOutfit", "Armor"), ShowMenu("jessieGalleryOne"), Hide("jessieOutfitSelect")]
        else:
            null

        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null

screen natalieProfile:
    modal True

    add "natalieProfileImage"

    add "gui/menu/profileOverlays/natalieProfileSmoke.png"


    text "[n]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Adoptive Mother" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 39" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[n_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Natalie_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5


screen natalieGalleryOne:
    modal True
    use natalieProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15

                imagebutton:
                    action Replay("Ntits", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("Ntits") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/natalieTittyIdle.png"
                    hover "gui/menu/galleryImages/natalieTittyHover.png"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Natalie titty touch"


                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainOne"), Hide("natalieGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("natalieOutfitSelect"), Hide("natalieGalleryOne")]

screen natalieOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/natalieGreenTopIdle.png"
            hover "gui/menu/girlBackgrounds/natalieGreenTopHover.png"
            action [SetVariable("natalieOutfit", "GreenTop"), ShowMenu("natalieGalleryOne"), Hide("natalieOutfitSelect")]
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null

screen camillaProfile:
    modal True

    add "camillaProfileImage"

    add "gui/menu/profileOverlays/camillaProfileSmoke.png"


    text "[cam]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Ex Adoptive Sister" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 18" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[cam_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Camilla_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5


screen camillaGalleryOne:
    modal True
    use camillaProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15

                imagebutton:
                    action Replay("Camilla_Tattoo", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("Camilla_Tattoo") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/camillaBlowjobIdle.png"
                    hover "gui/menu/galleryImages/camillaBlowjobHover.png"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Camilla's first blowjob"

                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainOne"), Hide("bellaGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"
            action [ShowMenu("camillaLore"), Hide("camillaGalleryOne")]

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("camillaOutfitSelect"), Hide("camillaGalleryOne")]

screen camillaOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/camillaBlackTopIdle.png"
            hover "gui/menu/girlBackgrounds/camillaBlackTopHover.png"
            action [SetVariable("camillaOutfit", "BlackTop"), ShowMenu("camillaGalleryOne"), Hide("camillaOutfitSelect")]
        imagebutton:
            idle "gui/menu/girlBackgrounds/camillaLingerieSelectIdle.png"
            hover "gui/menu/girlBackgrounds/camillaLingerieSelectHover.png"
            action [SetVariable("camillaOutfit", "Lingerie"), ShowMenu("camillaGalleryOne"), Hide("camillaOutfitSelect")]
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null

screen bellaProfile:
    modal True

    add "bellaProfileImage"

    add "gui/menu/profileOverlays/bellaProfileSmoke.png"


    text "[bella]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03
    if patch:
        text "Relation: Sister" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    else:
        text "Relation: Parents' Adopted Child" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 26" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[bella_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Bella_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5


screen bellaGalleryOne:
    modal True
    use bellaProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15


                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainOne"), Hide("bellaGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"
            action [ShowMenu("bellaLore"), Hide("bellaGalleryOne")]

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("bellaOutfitSelect"), Hide("bellaGalleryOne")]

screen bellaOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/bellaGreyTopIdle.png"
            hover "gui/menu/girlBackgrounds/bellaGreyTopHover.png"
            action [SetVariable("bellaOutfit", "GreyTop"), ShowMenu("bellaGalleryOne"), Hide("bellaOutfitSelect")]
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null

screen ariaProfile:
    modal True

    add "ariaProfileImage"

    add "gui/menu/profileOverlays/ariaProfileSmoke.png"


    text "[a]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Friend" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 18" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[a_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Aria_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5


screen ariaGalleryOne:
    modal True
    use ariaProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15


                imagebutton:
                    action Replay("Aria_couch_sex", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("Aria_couch_sex") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/ariaSexIdle.png"
                    hover "gui/menu/galleryImages/ariaSexHover.png"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                    tooltip "Aria Couch Sex"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainTwo"), Hide("ariaGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("ariaOutfitSelect"), Hide("ariaGalleryOne")]

screen ariaOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/ariaGreyTopIdle.png"
            hover "gui/menu/girlBackgrounds/ariaGreyTopHover.png"
            action [SetVariable("ariaOutfit", "GreyTop"), ShowMenu("ariaGalleryOne"), Hide("ariaOutfitSelect")]
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null

screen chloeProfile:
    modal True

    add "chloeProfileImage"

    add "gui/menu/profileOverlays/chloeProfileSmoke.png"


    text "[c]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Classmate" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 19" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[c_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Chloe_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5


screen chloeGalleryOne:
    modal True
    use chloeProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15


                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainTwo"), Hide("chloeGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"
            action [ShowMenu("chloeLore"), Hide("chloeGalleryOne")]

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("chloeOutfitSelect"), Hide("chloeGalleryOne")]

screen chloeOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/chloeBlackTopIdle.png"
            hover "gui/menu/girlBackgrounds/chloeBlackTopHover.png"
            action [SetVariable("chloeOutfit", "BlackTop"), ShowMenu("chloeGalleryOne"), Hide("chloeOutfitSelect")]

        if renpy.seen_label("speakWithChloe"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/chloeCostumeOneSelectIdle.png"
                hover "gui/menu/girlBackgrounds/chloeCostumeOneSelectHover.png"
                action [SetVariable("chloeOutfit", "CostumeOne"), ShowMenu("chloeGalleryOne"), Hide("chloeOutfitSelect")]
        else:
            null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


screen tamiaProfile:
    modal True

    add "tamiaProfileImage"

    add "gui/menu/profileOverlays/tamiaProfileSmoke.png"


    text "[t]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Vice-Principal" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 27" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[t_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Tamia_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5


screen tamiaGalleryOne:
    modal True
    use tamiaProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15


                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainTwo"), Hide("tamiaGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("tamiaOutfitSelect"), Hide("tamiaGalleryOne")]

screen tamiaOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/tamiaPinkDressIdle.png"
            hover "gui/menu/girlBackgrounds/tamiaPinkDressHover.png"
            action [SetVariable("tamiaOutfit", "PinkDress"), ShowMenu("tamiaGalleryOne"), Hide("tamiaOutfitSelect")]

        if renpy.seen_label("update5start"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/tamiaHannyaSelectIdle.png"
                hover "gui/menu/girlBackgrounds/tamiaHannyaSelectHover.png"
                action [SetVariable("tamiaOutfit", "HannyaSelect"), ShowMenu("tamiaGalleryOne"), Hide("tamiaOutfitSelect")]
        else:
            null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null

screen auroraProfile:
    modal True

    add "auroraProfileImage"

    add "gui/menu/profileOverlays/auroraProfileSmoke.png"


    text "[aur]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Job: Scout" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 28" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[aurora_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Aurora_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5

screen auroraGalleryOne:
    modal True
    use auroraProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15


                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainTwo"), Hide("auroraGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("auroraOutfitSelect"), Hide("auroraGalleryOne")]

screen auroraOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/auroraBlueOutfitIdle.png"
            hover "gui/menu/girlBackgrounds/auroraBlueOutfitHover.png"
            action [SetVariable("auroraOutfit", "BlueOutfit"), ShowMenu("auroraGalleryOne"), Hide("auroraOutfitSelect")]
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


screen marianneProfile:
    modal True

    add "marianneProfileImage"

    add "gui/menu/profileOverlays/marianneProfileSmoke.png"


    text "[mari]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Servant" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 31" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Servitude{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "Religious" outlines [(2, "#000000", 2, 2)] size 40 xalign 0.5









screen marianneGalleryOne:
    modal True
    use marianneProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15


                imagebutton:
                    action Replay("emilyMarianneFuck", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("emilyMarianneFuck") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/emilyMarianneFuckIdle.png"
                    hover "gui/menu/galleryImages/emilyMarianneFuckHover.png"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"

                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainTwo"), Hide("marianneGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("marianneOutfitSelect"), Hide("marianneGalleryOne")]

screen marianneOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/marianneWitchDressIdle.png"
            hover "gui/menu/girlBackgrounds/marianneWitchDressHover.png"
            action [SetVariable("marianneOutfit", "WitchDress"), ShowMenu("marianneGalleryOne"), Hide("marianneOutfitSelect")]
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null

screen reynaProfile:
    modal True

    add "reynaProfileImage"

    add "gui/menu/profileOverlays/reynaProfileSmoke.png"


    text "[reyna]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Servant" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 2011" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Servitude{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "Absolute" outlines [(2, "#000000", 2, 2)] size 40 xalign 0.5










screen reynaGalleryOne:
    modal True
    use reynaProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15


                imagebutton:
                    action Replay("reynaBath", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("reynaBath") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/reynaBathIdle.png"
                    hover "gui/menu/galleryImages/reynaBathHover.png"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainTwo"), Hide("reynaGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"
            action [ShowMenu("reynaLore"), Hide("reynaGalleryOne")]

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("reynaOutfitSelect"), Hide("reynaGalleryOne")]

screen reynaOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/reynaBattleSuitIdle.png"
            hover "gui/menu/girlBackgrounds/reynaBattleSuitHover.png"
            action [SetVariable("reynaOutfit", "BattleSuit"), ShowMenu("reynaGalleryOne"), Hide("reynaOutfitSelect")]
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


screen skuldProfile:
    modal True

    add "skuldProfileImage"

    add "gui/menu/profileOverlays/skuldProfileSmoke.png"


    text "[s]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: ???" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: ∞" outlines [(2, "#000000", 2, 2)] xalign 0.035 yalign 0.21




















screen skuldGalleryOne:
    modal True
    use skuldProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15


                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainThree"), Hide("skuldGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"
            action [ShowMenu("skuldLore"), Hide("skuldGalleryOne")]

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("skuldOutfitSelect"), Hide("skuldGalleryOne")]

screen skuldOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/skuldBlueDressIdle.png"
            hover "gui/menu/girlBackgrounds/skuldBlueDressHover.png"
            action [SetVariable("skuldOutfit", "BlueDress"), ShowMenu("skuldGalleryOne"), Hide("skuldOutfitSelect")]
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null

screen verdandiProfile:
    modal True

    add "verdandiProfileImage"

    add "gui/menu/profileOverlays/verdandiProfileSmoke.png"


    text "[v]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: ???" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: ∞" outlines [(2, "#000000", 2, 2)] xalign 0.035 yalign 0.21




















screen verdandiGalleryOne:
    modal True
    use verdandiProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15


                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainThree"), Hide("verdandiGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"
            action [ShowMenu("verdandiLore"), Hide("verdandiGalleryOne")]

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("verdandiOutfitSelect"), Hide("verdandiGalleryOne")]

screen verdandiOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/verdandiArmorIdle.png"
            hover "gui/menu/girlBackgrounds/verdandiArmorHover.png"
            action [SetVariable("verdandiOutfit", "Armor"), ShowMenu("verdandiGalleryOne"), Hide("verdandiOutfitSelect")]
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null

screen urdiProfile:
    modal True

    add "urdiProfileImage"

    add "gui/menu/profileOverlays/urdiProfileSmoke.png"


    text "[u]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: ???" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: ∞" outlines [(2, "#000000", 2, 2)] xalign 0.035 yalign 0.21




















screen urdiGalleryOne:
    modal True
    use urdiProfile


    vbox:
        xalign 0.01
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15


                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"
                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainThree"), Hide("urdiGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"
            action [ShowMenu("urdiLore"), Hide("urdiGalleryOne")]

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("urdiOutfitSelect"), Hide("urdiGalleryOne")]

screen urdiOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/urdiPinkDressIdle.png"
            hover "gui/menu/girlBackgrounds/urdiPinkDressHover.png"
            action [SetVariable("urdiOutfit", "PinkDress"), ShowMenu("urdiGalleryOne"), Hide("urdiOutfitSelect")]
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null

screen tiaProfile:
    modal True

    add "tiaProfileImage"

    add "gui/menu/profileOverlays/tiaProfileSmoke.png"


    text "[ti]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Teacher's Wife" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: 3347" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[tia_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Tia_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5


screen tiaGalleryOne:
    modal True
    use tiaProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15



                add "gui/menu/galleryImages/emptyFrame.webp"

                add "gui/menu/galleryImages/emptyFrame.webp"

                add "gui/menu/galleryImages/emptyFrame.webp"

                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainThree"), Hide("tiaGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"
            action [ShowMenu("tiaLore"), Hide("tiaGalleryOne")]

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("tiaOutfitSelect"), Hide("tiaGalleryOne")]

screen tiaOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/tiaPurpleDressIdle.png"
            hover "gui/menu/girlBackgrounds/tiaPurpleDressHover.png"
            action [SetVariable("tiaOutfit", "PurpleDress"), ShowMenu("tiaGalleryOne"), Hide("tiaOutfitSelect")]

        if renpy.seen_label("tiaQuestions"):
            imagebutton:
                idle "gui/menu/girlBackgrounds/tiaBlueTopSelectIdle.png"
                hover "gui/menu/girlBackgrounds/tiaBlueTopSelectHover.png"
                action [SetVariable("tiaOutfit", "BlueTop"), ShowMenu("tiaGalleryOne"), Hide("tiaOutfitSelect")]
        else:
            null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


screen maddieProfile:
    modal True

    add "maddieProfileImage"

    add "gui/menu/profileOverlays/maddieProfileSmoke.png"


    text "[mad]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Tia's little Sister" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: ???" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[maddie_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Maddie_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5


screen maddieGalleryOne:
    modal True
    use maddieProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15



                add "gui/menu/galleryImages/emptyFrame.webp"

                add "gui/menu/galleryImages/emptyFrame.webp"

                add "gui/menu/galleryImages/emptyFrame.webp"

                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainThree"), Hide("maddieGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("maddieOutfitSelect"), Hide("maddieGalleryOne")]

screen maddieOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/maddieArmorIdle.png"
            hover "gui/menu/girlBackgrounds/maddieArmorHover.png"
            action [SetVariable("maddieOutfit", "Armor"), ShowMenu("maddieGalleryOne"), Hide("maddieOutfitSelect")]
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null

screen titaniaProfile:
    modal True

    add "titaniaProfileImage"

    add "gui/menu/profileOverlays/titaniaProfileSmoke.png"


    text "[tita]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.035 yalign 0.03

    text "Relation: Mate" outlines [(2, "#000000", 2, 2)] xalign 0.04 yalign 0.155
    text "Age: ???" outlines [(2, "#000000", 2, 2)] xalign 0.033 yalign 0.21



    hbox:
        spacing 20
        xalign 0.04
        yalign 0.32
        vbox:
            spacing 10
            text "{u}Love{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            text "[tita_love]" outlines [(2, "#000000", 2, 2)] xalign 0.5

        vbox:
            spacing 10
            text "{u}Path{/u}" outlines [(2, "#000000", 2, 2)] size 50 xalign 0.5
            if Tita_path:
                text "Following" outlines [(2, "#000000", 2, 2)] xalign 0.5
            else:
                text "Lost" outlines [(2, "#000000", 2, 2)] xalign 0.5


screen titaniaGalleryOne:
    modal True
    use titaniaProfile


    vbox:
        xalign 0.04
        yalign 0.7
        text "Gallery:" outlines [(2, "#000000", 2, 2)] size 50

        hbox:
            spacing 8

            imagebutton:
                yalign 0.55
                idle "gui/menu/galleryImages/galleryLeftIdle.webp"
                hover "gui/menu/galleryImages/galleryLeftHover.webp"
                insensitive "gui/menu/galleryImages/galleryLeftInsensitive.webp"

            grid 2 2:
                spacing 10
                ypos 15



                imagebutton:
                    action Replay("fairyQueenFirstFuck", scope={"persistent.p_name": "[player]" or "Frank"}, locked=not (renpy.seen_label("fairyQueenFirstFuck") or persistent.gallery_unlock))
                    idle "gui/menu/galleryImages/fairyQueenFirstFuckIdle.png"
                    hover "gui/menu/galleryImages/fairyQueenFirstFuckHover.png"
                    insensitive "gui/menu/galleryImages/galleryLocked.webp"

                add "gui/menu/galleryImages/emptyFrame.webp"

                add "gui/menu/galleryImages/emptyFrame.webp"

                add "gui/menu/galleryImages/emptyFrame.webp"

            imagebutton:
                yalign 0.55

                idle "gui/menu/galleryImages/galleryRightIdle.webp"
                hover "gui/menu/galleryImages/galleryRightHover.webp"
                insensitive "gui/menu/galleryImages/galleryRightInsensitive.webp"

    hbox:
        spacing 30
        yalign 1.0

        imagebutton:
            hover "gui/menu/galleryBackPurple.webp"
            idle "gui/menu/galleryBackWhite.webp"
            action [ShowMenu("girlsMenuMainThree"), Hide("titaniaGalleryOne")]

        imagebutton:
            idle "gui/menu/everloreButtonIdle.png"
            hover "gui/menu/everloreButtonHover.png"

        imagebutton:
            hover "gui/menu/hangerPurple.webp"
            idle "gui/menu/hangerWhite.webp"
            action [ShowMenu("titaniaOutfitSelect"), Hide("titaniaGalleryOne")]

screen titaniaOutfitSelect:
    modal True
    add "gui/menu/girlsMenu.png"
    text "Select an image:" size 60 xalign 0.5 yalign 0.05 outlines [(2, "#000000", 2, 2)]

    grid 5 4:
        yalign 0.6
        xalign 0.5
        spacing 20


        imagebutton:
            idle "gui/menu/girlBackgrounds/titaniaLingerieIdle.png"
            hover "gui/menu/girlBackgrounds/titaniaLingerieHover.png"
            action [SetVariable("titaniaOutfit", "Lingerie"), ShowMenu("titaniaGalleryOne"), Hide("titaniaOutfitSelect")]
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null


        null
        null
        null
        null
        null
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
