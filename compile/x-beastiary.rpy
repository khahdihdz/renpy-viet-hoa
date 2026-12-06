screen beastiaryCategories:
    modal True




    add "gui/menu/beastiaryBackground.png"
    add "gui/menu/beastiaryChoiceBox.png" yalign 1.0


    imagebutton:
        idle "gui/menu/everloreButtonIdle.png"
        hover "gui/menu/everloreButtonHover.png"
        at topleft
        action [ShowMenu("everloreHome"), Hide("beastiaryCategories")]

    imagebutton:
        yalign 1.0
        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("menuChoice"), Hide("beastiaryCategories")]



    vbox:
        yalign 0.21
        xalign 0.025





        if demonsCategoryActivate:
            imagebutton:
                idle "gui/menu/beastiaryEntries/demonHeaderIdle.png"
                hover "gui/menu/beastiaryEntries/demonHeaderHover.png"
                action [ShowMenu("beastiaryDemon"), Hide("beastiaryCategories")]

        if humanoidCategoryActivate:
            imagebutton:
                idle "gui/menu/beastiaryEntries/humanoidHeaderIdle.png"
                hover "gui/menu/beastiaryEntries/humanoidHeaderHover.png"
                action [ShowMenu("beastiaryHumanoid"), Hide("beastiaryCategories")]


screen beastiaryHumanoid:
    modal True




    add "gui/menu/beastiaryBackground.png"
    add "gui/menu/beastiaryChoiceBox.png" yalign 1.0


    imagebutton:
        idle "gui/menu/everloreButtonIdle.png"
        hover "gui/menu/everloreButtonHover.png"
        at topleft
        action Return()

    imagebutton:
        yalign 1.0
        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("beastiaryCategories"), Hide("beastiaryHumanoid")]


    vbox:
        yalign 0.23
        xalign 0.025
        spacing 5

        if beastmenDiscovered:
            imagebutton:
                idle "gui/menu/beastiaryEntries/beastmenIdle.png"
                hover "gui/menu/beastiaryEntries/beastmenHover.png"
                action [ShowMenu("beastMenBeastiary"), Hide("beastiaryHumanoid")]

        if elvesDiscovered:
            imagebutton:
                idle "gui/menu/beastiaryEntries/elfIdle.png"
                hover "gui/menu/beastiaryEntries/elfHover.png"
                action [ShowMenu("elfBeastiary"), Hide("beastiaryHumanoid")]

        if godsDiscovered:
            imagebutton:
                idle "gui/menu/beastiaryEntries/godsIdle.png"
                hover "gui/menu/beastiaryEntries/godsHover.png"
                action [ShowMenu("godsBeastiary"), Hide("beastiaryHumanoid")]

        if immortalsDiscovered:
            imagebutton:
                idle "gui/menu/beastiaryEntries/immortalsIdle.png"
                hover "gui/menu/beastiaryEntries/immortalsHover.png"
                action [ShowMenu("immortalsBeastiary"), Hide("beastiaryHumanoid")]


screen beastiaryDemon:
    modal True




    add "gui/menu/beastiaryBackground.png"
    add "gui/menu/beastiaryChoiceBox.png" yalign 1.0

    imagebutton:
        yalign 1.0
        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("beastiaryCategories"), Hide("beastiaryDemon")]


    imagebutton:
        idle "gui/menu/everloreButtonIdle.png"
        hover "gui/menu/everloreButtonHover.png"
        at topleft
        action Return()



    vbox:
        yalign 0.23
        xalign 0.025
        spacing 5
        imagebutton:
            idle "gui/menu/beastiaryEntries/soulrenderIdle.png"
            hover "gui/menu/beastiaryEntries/soulrenderHover.png"
            action [ShowMenu("soulrenderBeastiary"), Hide("beastiaryDemon")]


screen soulrenderBeastiary:
    modal True
    add "gui/menu/beastiaryBackground.png"
    add "gui/menu/beastiaryEntries/soulrenderBeastiary.png"
    add "gui/menu/beastiaryTextbox.png" xalign 1.0 yalign 1.0

    imagebutton:
        yalign 1.0
        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("beastiaryDemon"), Hide("soulrenderBeastiary")]


    vbox:
        xalign 0.962
        yalign 0.2

        add "gui/menu/beastiaryEntries/soulrenderTitle.png"

    viewport:
        xmaximum 580
        ymaximum 800
        draggable True
        scrollbars "vertical"
        xalign 0.985
        yalign 0.925

        has vbox
        spacing 25
        text "These lesser demons have no mind of their own. They live to serve and are among the easiest to summon. Despite this, they are relatively powerful and are often summoned to destabilize enemy ranks or used as a flanking force to break enemy formations. If you are a mortal and come across a soulrender, ask yourself this question: do you have silver weapons, explosives, fire, or the ability to punch a hole through concrete? If your answer is no, then your best chance of survival is to get away before it senses you. Once a soulrender locks onto a target, very little can sway its attention elsewhere, besides the screams of a child. If you have a device capable of emitting such a sound, then it will be your best hope for survival." size 26 color "#e0e0e0"
        text "Besides being used for warfare, another use for soulrenders is for the harvesting of souls. Many dark rituals require the sacrifice of souls, and one of the easiest ways to harvest a large amount of them is to tie a soulrender summoning to your ritual. As their name implies, soulrenders rip a mortal's soul away away from their spirit as they kill them. By tying them to the ritual, it directs this torn soul to the site of the ritual and can allow for vast amounts to be harvested. One convenient aspect of these types of soulrender summonings is that as soon as the ritual is over, the soulrenders are cast back into Hell and the summoner does not need to deal with them afterwards." size 26 color "#e0e0e0"
        text "It's unlikely that you will ever encounter a soulrender in the wild, but they do exist. Most of them remain in Hell, but some inexperienced sorcerors accidentally summon them at times, and they then get loose after killing their summoner. Luckily those soulrenders are few in number, the main region you will need to take heed in is the Adirondack mountains where there are have been 4 on the loose since the late 1600's." size 26 color "#e0e0e0"



screen immortalsBeastiary:
    modal True
    add "gui/menu/beastiaryBackground.png"
    add "gui/menu/beastiaryEntries/immortalsBeastiary.png"
    add "gui/menu/beastiaryTextbox.png" xalign 1.0 yalign 1.0

    imagebutton:
        yalign 1.0
        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("beastiaryHumanoid"), Hide("immortalsBeastiary")]


    vbox:
        xalign 0.962
        yalign 0.2

        add "gui/menu/beastiaryEntries/immortalsTitle.png"

    viewport:
        xmaximum 580
        ymaximum 800
        draggable True
        scrollbars "vertical"
        xalign 0.985
        yalign 0.925

        has vbox
        spacing 25
        text "Many different beings in the universe are immortal, but the title of {i}Immortal{/i} does not refer to those, it refers to mortal beings who have achieved immortality. There are many ways to achieve immortality, such as: Reaching Nirvana, attaining sainthood, or aquiring a Jade Book. These are not the only ways of course, though they are the main paths one can follow to achieve immortality." size 26 color "#e0e0e0"
        text "One such exception to the norm, is the man known as the Stygian Wraith. The Stygian Wraith's immortality has characteristics that cannot be found in any other form of immortality. The type of immortality he has is most similar to is sainthood, though even if he had once achieved sainthood, it is impossible for such a brutal warrior and seasoned killer to retain sainthood. The Stygian Wraith's healing factor is much more powerful than a saint's to begin with, and he'd have lost it upon killing his first god." size 26 color "#e0e0e0"
        text "Most forms of immortality have a few common traits, they stop aging, they have enhanced healing capabilities, and at least one attribute or capability is enhanced. Here are some specifics on the unique abilities that these forms of immortality have:" size 26 color "#e0e0e0"
        text "{b}Saints{/b}: " size 26 color "#e0e0e0"
        text "-Stronger healing capabilities than most immortals" size 26 color "#e0e0e0"
        text "-A holy blessing" size 26 color "#e0e0e0"
        text "-Capable of healing others" size 26 color "#e0e0e0"
        text "-Enhanced physical capabilities" size 26 color "#e0e0e0"
        text "" size 26 color "#e0e0e0"
        text "{b}Arhats{/b} (Those who have achieved Nirvana.):" size 26 color "#e0e0e0"
        text "-Enhanced mental processing power" size 26 color "#e0e0e0"
        text "-Making copies of themselves" size 26 color "#e0e0e0"
        text "-Invisibility" size 26 color "#e0e0e0"
        text "-Levitation" size 26 color "#e0e0e0"
        text "" size 26 color "#e0e0e0"
        text "{b}Owners of a Jade Book{/b}:" size 26 color "#e0e0e0"
        text "-Exorcism of evil entities" size 26 color "#e0e0e0"
        text "-Enhanced agility" size 26 color "#e0e0e0"
        text "-Short distance teleportation" size 26 color "#e0e0e0"
        text "-Gateway to Yggdrasil (A rare occurrence)" size 26 color "#e0e0e0"
        text "" size 26 color "#e0e0e0"
        text "{b}The Stygian Wraith{/b}:" size 26 color "#e0e0e0"
        text "-Complete immunity to death" size 26 color "#e0e0e0"
        text "-Immunity to mind control, possession, etc." size 26 color "#e0e0e0"
        text "-Enhanced strength and reflexes" size 26 color "#e0e0e0"


screen elfBeastiary:
    modal True
    add "gui/menu/beastiaryBackground.png"
    add "gui/menu/beastiaryEntries/elfBeastiary.png"
    add "gui/menu/beastiaryTextbox.png" xalign 1.0 yalign 1.0

    imagebutton:
        yalign 1.0
        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("beastiaryHumanoid"), Hide("elfBeastiary")]


    vbox:
        xalign 0.962
        yalign 0.2

        add "gui/menu/beastiaryEntries/elfTitle.png"

    viewport:
        xmaximum 580
        ymaximum 800
        draggable True
        scrollbars "vertical"
        xalign 0.985
        yalign 0.925

        has vbox
        spacing 25
        text "Elves come in many different varieties such as the Drow (Dark Elves), Kraan (Wood Elves), Summuc (High Elves), and the Shamsi (Light Elves). There are many more sub-groups within those such as the Juratus elves who are a faction within the Summuc, and the Voidlight elves who are a faction within the Drow." size 26 color "#e0e0e0"
        text "Elves used to be very common on the surface. Humans and Elves coexisted, in separate cities of course, but in relative peace. They were the two dominant races on the surface, the power and long-lived nature of elves put them on par with humanity in terms of territorial control. This all changed when gods enslaved the elves around the year 5 AD." size 26 color "#e0e0e0"
        text "Many elves had sorcerer abilities, and even those without any special abilities were useful to the gods because of their enhanced agility and senses. The gods used them as pawns for war, and many human lives were lost as collateral damage. This built up resentment among humans that did not leave after the war ended and the elves were freed. Skirmishes broke out and overtime, the battles turned into genocide. The majority of the powerful elven sorcerers were killed in the war the gods had them fight and elven fertility is notoriously low, a problem which led to difficulties in repopulation. This, compounded with the ever increasing slaughter from the humans, made the Elves turn tail and escape to Agartha. Having ceded their lands to humanity, it didn't take long before humanity's population began to boom and the elves lost any hope of returning to the surface." size 26 color "#e0e0e0"


screen godsBeastiary:
    modal True
    add "gui/menu/beastiaryBackground.png"
    add "gui/menu/beastiaryEntries/godsBeastiary.png"
    add "gui/menu/beastiaryTextbox.png" xalign 1.0 yalign 1.0

    imagebutton:
        yalign 1.0
        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("beastiaryHumanoid"), Hide("godsBeastiary")]


    vbox:
        xalign 0.962
        yalign 0.2

        add "gui/menu/beastiaryEntries/godsTitle.png"

    viewport:
        xmaximum 580
        ymaximum 800
        draggable True
        scrollbars "vertical"
        xalign 0.985
        yalign 0.925

        has vbox
        spacing 25
        text "The gods are beings of legend that were worshipped worldwide since ancient time. While they are much weaker now than in past ages, many gods are still worshipped around the world to this day. A large portion of the human population now believes them to be myths and characters from stories that their ancestors used to impart lessons and values to others." size 26 color "#e0e0e0"
        text "The gods have a natural mastery of Ichor beyond what is possible for even the most talented of sorcerers. It is incredibly rare for a mortal to pose a threat to any of them." size 26 color "#e0e0e0"
        text "Much is unknown about the gods, as they have kept their affairs to themselves, but it is known that while they once organized themselves in pantheons. A war among them caused many of them to die and many others are left wandering the world aimlessly. Some have reorganized into a group known as the First ones, but to avoid another war like the one that crippled their kind, many have gone into hiding to lead a simple life. These gods have lost their old desire for power that had driven them to be at each others throats after seeing the sheer destruction that can be wrought by them." size 26 color "#e0e0e0"

screen beastMenBeastiary:
    modal True
    add "gui/menu/beastiaryBackground.png"
    add "gui/menu/beastiaryEntries/beastMenBeastiary.png"
    add "gui/menu/beastiaryTextbox.png" xalign 1.0 yalign 1.0

    imagebutton:
        yalign 1.0
        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("beastiaryHumanoid"), Hide("beastMenBeastiary")]


    vbox:
        xalign 0.962
        yalign 0.2

        add "gui/menu/beastiaryEntries/beastMenTitle.png"

    viewport:
        xmaximum 580
        ymaximum 800
        draggable True
        scrollbars "vertical"
        xalign 0.985
        yalign 0.925

        has vbox
        spacing 25
        text "Beastmen is an overarching term referring to a specific taxonomic family tree, the Bestoid family to be specific. It is more apparent on some sub-races than others, but the Bestoid family is part of the Hominoidea Superfamily. While some take offense to the term {i}Beastmen{/i} (due to the subtext implying inferiority among other humanoid races), some Beastmen wear the name with pride because of their close ties and respect for the natural world." size 26 color "#e0e0e0"
        text "The Gatormen are a sub-race within the Beastmen family that have often been antagonists to the other mortal races. They are quite powerful and notoriously difficult to defeat in combat. Their society is relatively undeveloped, but they have a low drive for innovation and would prefer to keep living in mud huts or caves, rather than cut down trees and destroy the natural world. Their reverence of plantlife and animals has frequently led to conflict with humans and dwarves in particular. Long before the age of mortals even began, the humans and dwarves collaboratively fought back against the Gatormen, forcing them to retreat underground and make Agartha their home." size 26 color "#e0e0e0"
        text "The Gatormen worship the Lord of the wilds Cernunnos. He has always treated them with respect and preference, and many fear that he could one day organize them and have them join his army of beasts. While small unorganized tribes are manageable, a large organized army of Gatormen could easily devastate many of the city-states of Agartha and even large areas of Earth's surface." size 26 color "#e0e0e0"
        text "Despite this history, the Gatormen are quick to accept any who prove to be true friends of nature. Their definition of a {i}friend of nature{/i} is very strict however, and very few people meet the requirements." size 26 color "#e0e0e0"
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
