screen everloreHome:
    modal True
    add "gui/menu/everloreBackground.png"
    add "gui/menu/everloreTitle.png" xalign 0.5


    imagebutton:
        idle "gui/menu/girlsIdle.png"
        hover "gui/menu/girlsHover.png"
        action [ShowMenu("girlsMenuMainOne"), Hide("everloreHome")]

    imagebutton:
        xalign 1.0
        idle "gui/menu/beastiaryIdle.png"
        hover "gui/menu/beastiaryHover.png"
        action [ShowMenu("beastiaryCategories"), Hide("everloreHome")]



    imagebutton:
        yalign 1.0
        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("menuChoice"), Hide("girlsMenuMainOne")]


    grid 3 2:
        spacing 50
        xalign 0.5
        yalign 0.6

        imagebutton:
            idle "gui/menu/everlorePeopleIdle.png"
            hover "gui/menu/everlorePeopleHover.png"
            action [ShowMenu("everlorePeople"), Hide("everloreHome")]

        imagebutton:
            idle "gui/menu/everloreLocationsIdle.png"
            hover "gui/menu/everloreLocationsHover.png"
            action [ShowMenu("everloreLocations"), Hide("everloreHome")]

        imagebutton:
            idle "gui/menu/everloreObjectsIdle.png"
            hover "gui/menu/everloreObjectsHover.png"
            action [ShowMenu("everloreObjects"), Hide("everloreHome")]

        imagebutton:
            idle "gui/menu/everloreGroupsIdle.png"
            hover "gui/menu/everloreGroupsHover.png"
            action [ShowMenu("everloreGroups"), Hide("everloreHome")]

        imagebutton:
            idle "gui/menu/everloreEventsIdle.png"
            hover "gui/menu/everloreEventsHover.png"
            action [ShowMenu("everloreEvents"), Hide("everloreHome")]

        imagebutton:
            idle "gui/menu/everloreConceptsIdle.png"
            hover "gui/menu/everloreConceptsHover.png"
            action [ShowMenu("everloreConcepts"), Hide("everloreHome")]











































screen everloreConcepts:
    modal True
    add "gui/menu/everloreBackground.png"
    add "gui/menu/everloreTextbox.png" xpos 0.16



    add "gui/menu/conceptsTitle.png" xalign 0.5


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreHome"), Hide("everloreConcepts")]





    viewport id "conceptsButtons":
        yalign 0.7
        xalign 0.515
        draggable True
        scrollbars "vertical"
        xmaximum 600
        ymaximum 750


        has vbox

        if ichorLearned:
            imagebutton:
                idle "gui/menu/everloreEntries/ichorIdle.png"
                hover "gui/menu/everloreEntries/ichorHover.png"
                action [ShowMenu("ichorLore"), Hide("everloreConcepts")]

        if objectOfPowerLearned:
            imagebutton:
                idle "gui/menu/everloreEntries/objectOfPowerIdle.png"
                hover "gui/menu/everloreEntries/objectOfPowerHover.png"
                action [ShowMenu("objectOfPowerLore"), Hide("everloreConcepts")]

        if ichorLearned:
            imagebutton:
                idle "gui/menu/everloreEntries/soulIdle.png"
                hover "gui/menu/everloreEntries/soulHover.png"
                action [ShowMenu("soulLore"), Hide("everloreConcepts")]

        if ichorLearned:
            imagebutton:
                idle "gui/menu/everloreEntries/spiritIdle.png"
                hover "gui/menu/everloreEntries/spiritHover.png"
                action [ShowMenu("spiritLore"), Hide("everloreConcepts")]



screen everlorePeople:
    modal True
    add "gui/menu/everloreBackground.png"
    add "gui/menu/everloreTextbox.png" xpos 0.16



    add "gui/menu/peopleTitle.png" xalign 0.5


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreHome"), Hide("everlorePeople")]





    viewport id "peopleButtons":

        yalign 0.7
        xalign 0.515
        draggable True
        scrollbars "vertical"
        xmaximum 600
        ymaximum 750


        has vbox

        if bellaMet:
            imagebutton:
                idle "gui/menu/everloreEntries/bellaIdle.png"
                hover "gui/menu/everloreEntries/bellaHover.png"
                action [ShowMenu("bellaLore"), Hide("everlorePeople")]

        if camillaMet:
            imagebutton:
                idle "gui/menu/everloreEntries/camillaIdle.png"
                hover "gui/menu/everloreEntries/camillaHover.png"
                action [ShowMenu("camillaLore"), Hide("everlorePeople")]

        if chloeMet:
            imagebutton:
                idle "gui/menu/everloreEntries/chloeIdle.png"
                hover "gui/menu/everloreEntries/chloeHover.png"
                action [ShowMenu("chloeLore"), Hide("everlorePeople")]

        imagebutton:
            idle "gui/menu/everloreEntries/emilyIdle.png"
            hover "gui/menu/everloreEntries/emilyHover.png"
            action [ShowMenu("emilyLore"), Hide("everlorePeople")]

        imagebutton:
            idle "gui/menu/everloreEntries/jessieIdle.png"
            hover "gui/menu/everloreEntries/jessieHover.png"
            action [ShowMenu("jessieLore"), Hide("everlorePeople")]

        if laylaMet:
            imagebutton:
                idle "gui/menu/everloreEntries/laylaIdle.png"
                hover "gui/menu/everloreEntries/laylaHover.png"
                action [ShowMenu("laylaLore"), Hide("everlorePeople")]

        if lillyMet:
            imagebutton:
                idle "gui/menu/everloreEntries/lillyIdle.png"
                hover "gui/menu/everloreEntries/lillyHover.png"
                action [ShowMenu("lillyLore"), Hide("everlorePeople")]

        if luciMet:
            imagebutton:
                idle "gui/menu/everloreEntries/luciIdle.png"
                hover "gui/menu/everloreEntries/luciHover.png"
                action [ShowMenu("luciLore"), Hide("everlorePeople")]







        imagebutton:
            idle "gui/menu/everloreEntries/melanieIdle.png"
            hover "gui/menu/everloreEntries/melanieHover.png"
            action [ShowMenu("melanieLore"), Hide("everlorePeople")]

        imagebutton:
            idle "gui/menu/everloreEntries/momIdle.png"
            hover "gui/menu/everloreEntries/momHover.png"
            action [ShowMenu("momLore"), Hide("everlorePeople")]

        if reynaMet:
            imagebutton:
                idle "gui/menu/everloreEntries/reynaIdle.png"
                hover "gui/menu/everloreEntries/reynaHover.png"
                action [ShowMenu("reynaLore"), Hide("everlorePeople")]

        if nornsMet:
            imagebutton:
                idle "gui/menu/everloreEntries/skuldIdle.png"
                hover "gui/menu/everloreEntries/skuldHover.png"
                action [ShowMenu("skuldLore"), Hide("everlorePeople")]

        if tiaMet:
            imagebutton:
                idle "gui/menu/everloreEntries/tiaIdle.png"
                hover "gui/menu/everloreEntries/tiaHover.png"
                action [ShowMenu("tiaLore"), Hide("everlorePeople")]

        if nornsMet:
            imagebutton:
                idle "gui/menu/everloreEntries/urdiIdle.png"
                hover "gui/menu/everloreEntries/urdiHover.png"
                action [ShowMenu("urdiLore"), Hide("everlorePeople")]

        if nornsMet:
            imagebutton:
                idle "gui/menu/everloreEntries/verdandiIdle.png"
                hover "gui/menu/everloreEntries/verdandiHover.png"
                action [ShowMenu("verdandiLore"), Hide("everlorePeople")]

screen everloreObjects:
    modal True
    add "gui/menu/everloreBackground.png"
    add "gui/menu/everloreTextbox.png" xpos 0.16



    add "gui/menu/objectsTitle.png" xalign 0.5


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreHome"), Hide("everloreObjects")]





    viewport id "objectsButtons":
        yalign 0.7
        xalign 0.515
        draggable True
        scrollbars "vertical"
        xmaximum 600
        ymaximum 750


        has vbox
        if arioMagicPantsObtained:
            imagebutton:
                idle "gui/menu/everloreEntries/arioMagicPantsIdle.png"
                hover "gui/menu/everloreEntries/arioMagicPantsHover.png"
                action [ShowMenu("arioMagicPantsLore"), Hide("everloreObjects")]
        if jadeBookExplained:
            imagebutton:
                idle "gui/menu/everloreEntries/jadeBookIdle.png"
                hover "gui/menu/everloreEntries/jadeBookHover.png"
                action [ShowMenu("jadeBookLore"), Hide("everloreObjects")]
        if nikeSandalAbsorbed:
            imagebutton:
                idle "gui/menu/everloreEntries/nikeSandalIdle.png"
                hover "gui/menu/everloreEntries/nikeSandalHover.png"
                action [ShowMenu("nikeSandalLore"), Hide("everloreObjects")]
        if agarthaFound:
            imagebutton:
                idle "gui/menu/everloreEntries/waystoneHubIdle.png"
                hover "gui/menu/everloreEntries/waystoneHubHover.png"
                action [ShowMenu("waystoneHubLore"), Hide("everloreObjects")]

screen everloreLocations:
    modal True
    add "gui/menu/everloreBackground.png"
    add "gui/menu/everloreTextbox.png" xpos 0.16



    add "gui/menu/locationsTitle.png" xalign 0.5


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreHome"), Hide("everloreLocations")]





    viewport id "agarthaButtons":
        yalign 0.7
        xalign 0.515
        draggable True
        scrollbars "vertical"
        xmaximum 600
        ymaximum 750


        has vbox

        if agarthaFound:
            imagebutton:
                xalign 0.5
                idle "gui/menu/everloreEntries/agarthaIdle.png"
                hover "gui/menu/everloreEntries/agarthaHover.png"
                action [ShowMenu("agarthaLore"), Hide("everloreLocations")]

            imagebutton:
                idle "gui/menu/everloreEntries/magMellIdle.png"
                hover "gui/menu/everloreEntries/magMellHover.png"
                action [ShowMenu("magMellLore"), Hide("everloreLocations")]

            imagebutton:
                idle "gui/menu/everloreEntries/oathwellIdle.png"
                hover "gui/menu/everloreEntries/oathwellHover.png"
                action [ShowMenu("oathwellLore"), Hide("everloreLocations")]

            imagebutton:
                idle "gui/menu/everloreEntries/oldOathwellIdle.png"
                hover "gui/menu/everloreEntries/oldOathwellHover.png"
                action [ShowMenu("oldOathwellLore"), Hide("everloreLocations")]

        imagebutton:
            idle "gui/menu/everloreEntries/waltonIdle.png"
            hover "gui/menu/everloreEntries/waltonHover.png"
            action [ShowMenu("waltonLore"), Hide("everloreLocations")]



screen everloreEvents:
    modal True
    add "gui/menu/everloreBackground.png"
    add "gui/menu/everloreTextbox.png" xpos 0.16



    add "gui/menu/eventsTitle.png" xalign 0.5


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreHome"), Hide("everloreEvents")]





    viewport id "eventsButtons":
        yalign 0.7
        xalign 0.515
        draggable True
        scrollbars "vertical"
        xmaximum 600
        ymaximum 750


        has vbox

        if festivalTalk:
            imagebutton:

                idle "gui/menu/everloreEntries/evermoreFestivalIdle.png"
                hover "gui/menu/everloreEntries/evermoreFestivalHover.png"
                action [ShowMenu("evermoreFestivalLore"), Hide("everloreEvents")]
        if agarthaFound:
            imagebutton:

                idle "gui/menu/everloreEntries/fallOfOldOathwellIdle.png"
                hover "gui/menu/everloreEntries/fallOfOldOathwellHover.png"
                action [ShowMenu("fallOfOldOathwellLore"), Hide("everloreEvents")]

        imagebutton:

            idle "gui/menu/everloreEntries/firstFamilyTragedyIdle.png"
            hover "gui/menu/everloreEntries/firstFamilyTragedyHover.png"
            action [ShowMenu("firstFamilyTragedyLore"), Hide("everloreEvents")]




screen everloreGroups:
    modal True
    add "gui/menu/everloreBackground.png"
    add "gui/menu/everloreTextbox.png" xpos 0.16



    add "gui/menu/groupsTitle.png" xalign 0.5


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreHome"), Hide("everloreGroups")]





    viewport id "groupsButtons":
        yalign 0.7
        xalign 0.515
        draggable True
        scrollbars "vertical"
        xmaximum 600
        ymaximum 750


        has vbox

        imagebutton:

            idle "gui/menu/everloreEntries/firstOnesIdle.png"
            hover "gui/menu/everloreEntries/firstOnesHover.png"
            action [ShowMenu("firstOnesLore"), Hide("everloreGroups")]


        imagebutton:

            idle "gui/menu/everloreEntries/orderOfDagonIdle.png"
            hover "gui/menu/everloreEntries/orderOfDagonHover.png"
            action [ShowMenu("orderOfDagonLore"), Hide("everloreGroups")]
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
