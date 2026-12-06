screen everloreEntryTemplate:
    modal True
    add "gui/menu/everloreBackground.png"
    add "gui/menu/everloreTextbox.png"


screen agarthaLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("agarthaLore")]


    text "Agartha" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreLocations"), Hide("agarthaLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "agarthaText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "Agartha is the name of the world at the center of planet Earth. It is a vast land containing all manner of mythical creatures. Originally home to the dwarves and the beastmen, over the years, agartha has played host to many different races." size 25 color "#f3f3f3"
            text "Many kingdoms, such as Shambhala and Xibalba once thrived in Agartha. Though these kingdoms now lie in ruins, their people's descendants can be found living in city-states across the land. These city-states tend to be made up of a single race, though there are some exceptions such as Oathwell, the home of the Oathbound." size 25 color "#f3f3f3"
            text "The architecture and infrastructure of the different cities varies greatly. Most beastmen still call the forests their home, the elves have similar technology to humanity (with some variation), and the dwarves have wildly unusual and unpredictable cities due to their aptitude with mixing magic and technology." size 25 color "#f3f3f3"
            text "The day and night cycle generally functions the same as above ground, though a day in Agartha lasts 26 hours rather than 24. The earth's molten core floats in the sky and acts as the sun, but unlike the sun, the core is the one that moves around Agartha. This allows different parts of the underworld to receive light on regular intervals." size 25 color "#f3f3f3"
            text "While humans are not forbidden from entering Agartha, due to their bloody history with other races, the denizens of Agartha are quick to rally and fight off any incursion if a large organized group of humans attempts to enter. The last time this occurred was in 1936 AD, when the Nazis attempted to raid Agartha in search of occult artifacts. They entered through Symme's hole in the north pole but were quickly confronted by a large group of drow and dwarves. The Nazis fled, though not before stealing a dwarven berseker crystal. In reverse engineering the crystal, the Nazis created their own, albeit flawed, version of it. These crystals would later become the amphetamines that were fed to their soldiers during World War II." size 25 color "#f3f3f3"

        vbox:
            spacing 10
            add "gui/menu/everloreEntries/agartha.png"
            textbutton "{u}Mag Mell{/u}" xalign 0.5 action [ShowMenu("magMellLore"), Hide("agarthaLore")]
            text "Location of Oathwell" size 25 xalign 0.5
            text "and [tita]'s forest" size 25 xalign 0.5
            text "within Agartha." size 25 xalign 0.5

screen magMellLore:


    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("magMellLore")]


    text "Mag Mell" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreLocations"), Hide("magMellLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "magMellText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "Mag Mell, also known as the plains of joy, is a broad stretch of land in an agarthan valley. It came to be known as the plains of joy due to a rare flower blooming within it. This flower, the Dionysian Bloom, would cause a powerful feeling of ecstasy to any who ingested it. Though it has been plucked to near extinction, the plains have retained their name and adventurers may still come across one if they are lucky." size 25 color "#f3f3f3"
            text "Within Mag Mell is a grove known as the Fairy Forest. The label \"Forest\" may not make sense to most, for the fairies however, this small grove is a true forest due to their small size. The ruler of the Fairy Forest is [tita]. She is rarely seen to most, but will step in and deal with anyone who goes and disturbs the peace." size 25 color "#f3f3f3"
            text "Oathwell, the home of the Oathbound, is located in Mag Mell as well, near the fairy forest. The fairies and the Oathbound have developed a close bond and offer each other mutual protection as a result." size 25 color "#f3f3f3"

        vbox:
            spacing 10
            add "gui/menu/everloreEntries/agartha.png"
            textbutton "{u}Mag Mell{/u}" xalign 0.5 action [ShowMenu("magMellLore"), Hide("agarthaLore")]
            text "Plains of Joy" size 25 xalign 0.5
            text "of Irish legend." size 25 xalign 0.5

screen waltonLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("waltonLore")]


    text "Walton" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreLocations"), Hide("waltonLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "waltonText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "Walton is a nice little town in the eastern region of the Canadian province Quebec. It is located in the Gaspé Peninsula and is usally a calm place to live in. The town gets lively during Evermore Festival and most of its economy relies on this event." size 25 color "#f3f3f3"
            text "It has plenty of natural locations to visit around it and is a great town for those who love to do outdoor activities. The forests around town are great for camping and the beaches are equally nice. Of particular note is the hidden away beach known as \"Poseidon's Cove\", many don't know of this location so the privacy it offers makes for a relaxing time at the beach." size 25 color "#f3f3f3"
            text "Strange events occur around town at times, but many chalk it up to small town rumours and urban legends." size 25 color "#f3f3f3"


        vbox:
            spacing 10
            add "gui/menu/everloreEntries/walton.png"
            text "The town of Walton" size 25 xalign 0.5

screen oathwellLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("oathwellLore")]


    text "Oathwell" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreLocations"), Hide("oathwellLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "oathwellText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "Located in the plains of Mag Mell within Agartha, Oathwell is the home of the Oathbound. It is a strange town with many melding cultures. While most towns in Agartha are mainly populated by a single race, Oathwell contains many different races which has led different areas to look very distinct from one another." size 25 color "#f3f3f3"
            text "Oathwell's true name is actually New Oathwell, because the original Oathwell was destroyed though, nobody bothers to refer to it as such. To avoid the same fate, Oathwell is now covered in a veil of concealment put into place by the witches of the Midnight Circle. The only people who know its location are the current members of the Oathbound and the fairies of the Fairy Forest, due to their alliance." size 25 color "#f3f3f3"




        vbox:
            spacing 10
            add "gui/menu/everloreEntries/oathwell.png"
            text "Town center of Oathwell" size 25 xalign 0.5

screen oldOathwellLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("oldOathwellLore")]


    text "Oathwell" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreLocations"), Hide("oldOathwellLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "oldOathwellText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "The old home of the Oathbound. It was first founded and built in alongside the creation of the Oathbound. The same night where [p]'s parents were killed, the First Ones attacked Old Oathwell and destroyed it, scattering the Oathbound in the process." size 25 color "#f3f3f3"
            text "Like New Oathwell, Old Oathwell was located in the plains of Mag Mell, not too far from the Fairy Forest, but further than New Oathwell currently is. Old Oathwell didn't have as many security and concealing measures put into place and due to this, it was easy for the First Ones to find it. Its distance from the fairy forest also prevented them from finding out about the attack until it was to late to help them evacuate." size 25 color "#f3f3f3"
            text "It was completely destroyed and has been looted since, it may still contain some powerful artifacts if properly searched though." size 25 color "#f3f3f3"



        vbox:
            spacing 10
            add "gui/menu/everloreEntries/oldOathwell.png"
            text "The ruined cathedral of Old Oathwell" size 25 xalign 0.5


screen emilyLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("emilyLore")]


    text "Emily" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("emilyLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "emilyText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "Raised by [n], [e] generally had a regular childhood alongside her two sisters [j] and [m]. Around the time she turned 11, [n] adopted [p], a boy whose families kept passing away in tragic situations. Most kids her age might have been nervous to have a boy like that in their home, but [e] was determined, and maybe a little naive, to befriend him. She struggled to connect with [p] at first, but through her determination, she finally managed to have him open up and they quickly became inseparable." size 25 color "#f3f3f3"
            text "Her Hetero Dichromia has fascinated her and those around her for a long time. She has a green eye and a striking blue eye that almost seems to emit light at times. Even doctors are stunned when they examine her, due to the unusually reflective nature of her blue iris." size 25 color "#f3f3f3"
            text "Academically, [e] has the best performance in the household. She is especially talented when it comes to science and mathematics, but she prefers her english classes and loves to read \"long and boring books\" as [j] would often comment. As a result of her Hetero Dichromia and studious nature, [e] was often bullied as a child and the only people who stood up for her in school during this time were [m], and later, [p]. " size 25 color "#f3f3f3"
            if not emilyTruePower:
                if nornFirstMeeting and not emilyEyeChange:
                    text "The Norns spoke of [e]'s blue eye. It is unclear what they were trying to say, but what is clear, is that something unusual and potentially unnatural is going on with her eye. Hopefully it's nothing to be worried about." size 25 color "#f3f3f3"
                if emilyEyeChange:
                    text "The Norns spoke of [e]'s blue eye. It is unclear what they were trying to say, but what is clear, is that something unusual and potentially unnatural is going on with her eye. This is quickly becoming a concern, [e]'s eye has started to briefly change color on occasion. It almost seems to become red at times... " size 25 color "#f3f3f3"
                if luciMet:
                    text "A strange pink and green-eyed demon named [lu] was summoned by [da] during the ritual, it resembles [e] as if she was her twin and seemed to know [p]. When [lu] spoke to [p] telepathically, [p] almost felt as if he was speaking to [e] but something was wrong, she didn't feel... Right. She helped [p] stop the ritual and almost seemed like an ally, but who really knows, she is a demon after all. For all [p] knows, she might just be playing tricks with his head by making herself look like [e]." size 25 color "#f3f3f3"
                if emilyConnection:
                    text "It seems [e] is somehow connected to [p]. The nature of this connection is currently unknown, what is known however is that [p]'s contact with her has masked his power and presence from anyone attempting to trace him. This is likely how [p] has escaped living through another tragedy. If [e] is somehow magical, it explains why nobody could find him by attempting to find him through divination, but with the digital trail everyone leaves behind with their day to day activity, how were they not able to find him? If this is a result of [e], then her power is much more far reaching than anyone might have expected..." size 25 color "#f3f3f3"

            if emilyTruePower:
                text "The power behind [e]'s Hetero Dichromia is her angelic grace. She is an Archangel who was born to protect [p] as he develops his power and fight alongside him in the battles to come. Never before has an Archangel been born to a human, what could have caused this and why now?" size 25 color "#f3f3f3"
                text "[e] has not taken well to this revelation and nearly had a panic attack because of how quickly her life and identity got flipped on its head. All she ever wanted was to live a regular life with her loved ones, a possibility that now seems out of reach." size 25 color "#f3f3f3"


        vbox:
            spacing 10
            add "gui/menu/everloreEntries/emily.png"
            text "Age: 19" size 22 xpos 0.3
            text "Height: 5'4 | 164cm" size 22 xpos 0.3
            text "Status: Alive" size 22 xpos 0.3
            if not emilyTruePower:
                text "Race: Human" size 22 xpos 0.3
            else:
                text "Race: Archangel" size 22 xpos 0.3

screen jessieLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("jessieLore")]


    text "Jessie" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("jessieLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "jessieText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "[j] is a happy go lucky girl with an infectious smile. She always sees the best in people and has a remarkably easy time getting along with anyone. She may be a little goofy and clumsy, but her friends and family love her for it and would never want to change that about her. [j] is a truly kind soul, the likes of which can be hard to find as she doesn't doesn't have a single mean bone in her body." size 25 color "#f3f3f3"
            text "As a child, she was often jealous of how close [p] and [e] were. They often included her in the activities they were doing, but despite that, it was always clear that she was just tagging along with the duo's antics. [j], being who she is, never grew to resent either of them, she simply kept trying to win them over with her kindness and gifts. As they grew older, she seemingly started to target [p] more often than [e]. This made those around her begin to wonder, could she have a crush on [p]?" size 25 color "#f3f3f3"
            text "[j] never achieved much academic success, gaming was always a higher priority to her. To her credit, she achieved a lot of success at a young age in video game tournaments. When she was only 16, she won a big Super Smash Bros Melee tournament that was going on in Oakbrooke. She doesn't plan on playing video games competitively for a living, but she has cosidered becoming a streamer. The only thing holding her back from starting is that she's too shy, but that can always change." size 25 color "#f3f3f3"
            if ariaMet:
                text "In classic [j] fashion, she was the first to make a friend in Walton. [a] and her have a lot in common with each other, so much so that they went from classmates to friends almost immediately." size 25 color "#f3f3f3"
            if gasStationSushi:
                text "The one major struggle [j] has had in her life is the Gas Station Sushi Incident. When [j] was 16, she bought sushi from a gas station near her house. She didn't question the freshness or quality of the sushi, she was just too excited about finding inexpensive sushi near her house. She brought it home and began to eat it while starting the series {i}School Days{/i} on the TV in her room. As the first episode started and she swallowed her first piece of sushi, she immediately collapsed and began to convulse. She was foaming at the mouth and fell to the floor. Luckily [p] was home and to hear the thud and he was able to call an ambulance for her. She spent 2 weeks in a coma but luckily fully recovered after a month. [p] secretly still wonders if the true cause of her illness was the show she was watching, {i}School Days{/i}." size 25 color "#f3f3f3"


        vbox:
            spacing 10
            add "gui/menu/everloreEntries/jessie.png"
            text "Age: 18" size 22 xpos 0.3
            text "Height: 5'6 | 169cm" size 22 xpos 0.3
            text "Status: Alive" size 22 xpos 0.3
            text "Race: Human" size 22 xpos 0.3

screen melanieLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("melanieLore")]


    text "Melanie" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("melanieLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "melanieText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "[m] is the older sister of [e], [j], and now [p]. She is a confident and strong willed girl who tends to keep to herself most of the time. This isn't because she's shy or socially anxious, she simply stays away from people because she believes most people are self-centered and dishonest. Due to these beliefs, [m] decided long ago that her family was all she needed. She's open to befriending some of her siblings' friends, as she trusts their judgment, but she remains cautious around them until she believes that she fully understands what kind of person they are." size 25 color "#f3f3f3"
            text "As a child, [m] was very similar to [j]. She was a happy and friendly child who could befriend nearly anybody. Though she often struggled to understand what other people were thinking, she didn't mind because she thought all people were kind at their core. This led to her being used and betrayed one too many times, which caused her immense pain and led her to becoming who she now is. " size 25 color "#f3f3f3"
            text "One major trait that [m] has gotten from her mother [n], aside from her breasts, is her soft spot for those who have suffered or are in need. This trait, while positive, is a source of internal struggle for [m]. She knows that helping others is always the right thing to do, but some of her biggest betrayals have come from people who took advantage of her kindness for their own benefit. The only people [m] never internally debates about helping are her family, and children." size 25 color "#f3f3f3"
            text "Due to her appearance, many underestimate [m] and think she is a Stereotypical Materialistic Valley Girl, which couldn't be further from the truth. [m] is deceptively smart and is quick to catch on to new ideas. [e] may outperform her in school, but that's only because [m] doesn't care to study. She understands the subject matter immediately and as long as her grades stay 10% higher than the class average, she is satisfied. However, when it comes to subjects that pique her interest, [m] can, and will, spend hours researching and reading about it to understand it completely." size 25 color "#f3f3f3"
            text "[m] is also very athletic, she has always loved running and keeping herself fit. Even though running has become harder as she has grown (for two big reasons), she still trains whenever she has time so that she can stay healthy." size 25 color "#f3f3f3"
            if melanieBeatDownStory:
                text "When [m] was 18, she was invited to a party hosted by a popular guy in her school. She didn't want to go, but [e] convinced her that it could be fun and she might be able to make some friends. [m] still didn't want to go, but ultimately decided to accept the invitation to avoid [e]'s nagging. The party was lively and she started to have some fun playing beer pong when the host asked her to be his partner. He began to flirt with her, and even through [m]'s repeated rejections, he kept trying until he got way too handsy. A few guys pulled him away, and as he started fighting back, [m] came in and began to beat him. As onlookers yelled \"Worldstar\", [m] gave him such a profound beating that his bloodline would feel it for generations... If he still had the ability to produce children..." size 25 color "#f3f3f3"

        vbox:
            spacing 10
            add "gui/menu/everloreEntries/melanie.png"
            text "Age: 21" size 22 xpos 0.3
            text "Height: 5'7 | 171cm" size 22 xpos 0.3
            text "Status: Alive" size 22 xpos 0.3
            text "Race: Human" size 22 xpos 0.3

screen camillaLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("camillaLore")]


    text "Camilla" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("camillaLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "camillaText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "[cam] was [p]'s adoptive sister in the family he lived with before being adopted by [n]. She was 9 years old at the time [p] was adopted and quickly accepted him as her brother. [cam] often dragged [p] around and made him do stuff with her. Even if [p] initially wanted to be alone, [cam] always found a way to make him have fun when she brought him along somewhere. The two of them became very close and [cam] developed a childhood crush on him, she was shy to admit it to him at first but her parents were strangely encouraging to her on the subject." size 25 color "#f3f3f3"
            text "When she was ten years old, a fire broke out into her home and she was thought to have died. All legal documents said as much and she was nowhere to be seen. Somehow She is still alive and has finally returned to [p], she claims she never died, but how is that possible?" size 25 color "#f3f3f3"
            if camillaRitual:
                text "As monsters began their attack on the Evermore Festival, [cam] suddenly appeared and killed one by stabbing her arm through it with superhuman strength and agility. She was immune to [p]'s time stopping ability and quickly told him to turn time back on because the humans couldn't run. It is now clear that [cam] is not human, but if she isn't human, what is she?" size 25 color "#f3f3f3"

        vbox:
            spacing 10
            add "gui/menu/everloreEntries/camilla.png"
            text "Age: 18" size 22 xpos 0.3
            text "Height: 5'9 | 175cm" size 22 xpos 0.3
            text "Status: Alive" size 22 xpos 0.3
            if not camillaRitual:
                text "Race: Human" size 22 xpos 0.3
            if camillaRitual:
                text "Race: ???" size 22 xpos 0.3

screen chloeLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("chloeLore")]


    text "Chloe" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("chloeLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "chloeText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "[c] is a mysterious young girl from the town of Walton. Many rumours circle around town about her past, and as a result, she is a social outcast. The main rumour that people spread about her is that when she was young, she killed her father. " size 25 color "#f3f3f3"
            text "To cope with being an outcast, she has a tendency to read a lot and even got a job at the school library. She has a particular interest in fantasy novels and supernatural romance, her favourite series is the Stormlight Archive." size 25 color "#f3f3f3"
            if chloeApartment:
                text "After her father's death, [c] inherited a considerable amount of money. Her father was a doctor and barely spent any of the money he earned. He did have a few investments however, one of which was an apartment building which [c] now lives in. [c] has put a lot of it aside in investments and lives off her wage from the library. She would live off rent revenue if she could, but rent is cheap in the building because of the rumours surrounding her and half of the apartments are vacant." size 25 color "#f3f3f3"
            if chloeTrueStory:
                text "[c]'s mother was a sorceress and [c] inherited her abilities. These abilities have run in the family for a long and [c]'s mother would have taught her how to use them, but with her being dead, [c] now has no one to guide her." size 25 color "#f3f3f3"
                text "Before her mother's death, [c] lived in a seemingly ideal family. Her parents were in a healthy marriage and everything was going great for them. One day however, [c]'s mother became sick with a mysterious and incurable illness. Every doctor who performed tests on her was baffled and had no explanation, diagnosis, nor treatment to give her. She tried to find a cure through magic but came to a dead end. In a last ditch effort to cure herself, she attempted to summon one of the Norns in hopes that they might change her fate. While the summoning worked, [c]'s mother unintentionally summoned something dark and evil. It immediately possessed her and sucked out her husbands soul." size 25 color "#f3f3f3"
                text "After [c]'s father's soul was drained, he immediately changed. He had lost the light in his eyes. The man who used to make [c] feel safe, became her biggest fear as he became an abusive parent. He was rapidly aging and his mental state was on a steady decline, leading to harsher and harsher neglect and abuse towards [c]. One day, when [c] was only 7, she spilled coffee all over herself while trying to bring it to him. Having finally completely lost it, he began to beat her for having dropped it. When he stopped, he started walking towards his gun that he had left on the table. On his way there, he slipped on the coffee and slammed his head on the ceramic floor, knocking him out instantly. Terrified and in a panic, [c] grabbed the gun and shot her father, finally ending his tragic descent into madness." size 25 color "#f3f3f3"

        vbox:
            spacing 10
            add "gui/menu/everloreEntries/chloe.png"
            text "Age: 19" size 22 xpos 0.3
            text "Height: 5'10 | 178cm" size 22 xpos 0.3
            text "Status: Alive" size 22 xpos 0.3
            text "Race: Human" size 22 xpos 0.3

screen bellaLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("bellaLore")]


    text "Bella" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("bellaLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "bellaText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            if patch:
                text "[bella] is [p]'s biological older sister. She had always wished to have a younger sibling and even had names picked out for whether it was a boy or a girl. Her dream finally came true when she was 7 years old and her parents decided to use the name she had come up with. She helped her parents take care of [p] as much as she could but that only lasted 6 months. As [p] grew up, his presence was becoming harder and harder to hide, which was drawing unwanted attention to their home. Their parents had to make the heartbreaking decision to send [bella] away to live in Old Oathwell with [dra]." size 25 color "#f3f3f3"
            else:
                text "[bella] had always wished to have a younger sibling and even had names picked out for whether it was a boy or a girl. Her dream finally came true when she was 7 years old and [p]'s parents decided to use the name she had come up with. She helped [p]'s parents take care of [p] as much as she could but that only lasted 6 months. As [p] grew up, his presence was becoming harder and harder to hide, which was drawing unwanted attention to their home. [p]'s parents had to make the heartbreaking decision to send [bella] away to live in Old Oathwell with [dra]." size 25 color "#f3f3f3"
            text "Living with [dra] was great at first. She was heartbroken that she couldn't live with her family, but [dra] did a great job of distracting her and finding ways to make her happy." size 25 color "#f3f3f3"
            text "When [bella] was 11, the First Ones attacked Oathwell in an effort to crush the Oathbound on the same night that Harpocrates and Thoth were sent to kidnap [p]. Despite putting up a fierce resistance, the Oathbound suffered many losses and [dra] was forced to retreat and escape with [bella] or he risked her being killed in the crossfire." size 25 color "#f3f3f3"
            text "They lived on the run for many years, during this time, [dra] taught [bella] how to fight and use the magical abilities she had inherited from her father. When [bella] was 19, [dra] had finally managed to find most of the Oathbound who were still alive and they rebuilt the organization along with some new recruits. [bella] finally stopped living on the run and began to search for any sign of [p]." size 25 color "#f3f3f3"
            text "When [p] moved to Walton and met [t], [bella] was so happy to hear the news that she had to be physically held down to prevent her from running off to go see him again. [bella] was reluctant to stay idle, but ultimately she listened to reason and remained in Oathwell to avoid giving away their position while their scouts were investigating him and the gods. An attack from Harpocrates now would be the end of the Oathbound. Only their scouts could blend in and mask their actions as those of the Order to avoid that fate." size 25 color "#f3f3f3"
            text "In the chaos of [da]'s summoning ritual at the festival, they were finally able to retrieve [p]. [bella] finally got her long awaited reunion." size 25 color "#f3f3f3"



        vbox:
            spacing 10
            add "gui/menu/everloreEntries/bella.png"
            text "Age: 26" size 22 xpos 0.3
            text "Height: 5'6 | 169cm" size 22 xpos 0.3
            text "Status: Alive" size 22 xpos 0.3
            text "Race: Sorceress" size 22 xpos 0.3

screen laylaLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("laylaLore")]


    text "Layla" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("laylaLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "laylaText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "[fr] is a friendly girl in [m]'s class. She often sits near [m] because she wants to get to know her, but only occasionally does she start conversations. She sees that [m] is a lone wolf and doesn't try to press her too much, she wants to let [m] warm up to her at her own pace. [m] realizes this of course, but doesn't mind too much while they're in class. She just tries to steer clear of her outside of class to avoid getting locked into a conversation." size 25 color "#f3f3f3"
            text "[fr] moved to Walton a year ago, before that, she lived in Montreal. Due to living in a city with a great nightlife, she often went to raves and festivals with her friends. She was the type of girl who would stay sober for the events to be able to make sure everyone else was having a good time. Besides, with how much she loved EDM, she didn't need to be under the influence to have a good time. Her favourite DJs to see live were Illenium and Wooli, the way they blended dubstep and melodic dubstep always made their performances magical for her." size 25 color "#f3f3f3"
            text "Despite living so far from her friends in Montreal, she still stays in contact with them because they've all been friends since pre-school. On her next break from school, she plans to go on a roadtrip and spend some time at a cottage in Mount Orford with them." size 25 color "#f3f3f3"




        vbox:
            spacing 10
            add "gui/menu/everloreEntries/layla.png"
            text "Age: 21" size 22 xpos 0.3
            text "Height: 5'4 | 163cm" size 22 xpos 0.3
            text "Status: Alive" size 22 xpos 0.3
            text "Race: Human" size 22 xpos 0.3

screen lillyLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("lillyLore")]


    text "[lil]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("lillyLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "lillyText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "When [lil] and her twin brother were babies, their parents got into a tragic car accident while coming back from a date night. An old man had a heart attack with his foot on the gas and ran a red light, smashing into their car as they crossed an intersection. The old man and [lil]'s father died on impact, her mother later died in the hospital from collapsed lungs and internal hemorrhaging. [lil]'s grandfather was their only remaining family, and so he took on the responsibility to raise them. " size 25 color "#f3f3f3"
            text "During the Evermore Festival, [lil] took a trip to Walton from out of town to go have fun with all the activities. They were having a blast at the festival, until a soulrender killed her brother and grandfather. Luckliy for [lil], [n] heard her screams and quickly came to her rescue. [n] reassured her to the best of her ability, but there was only so much she could do for a child who had just witnessed her only family being killed before her. Because of her connections in the police force, [n] was able to quickly get temporary custody with the intent to adopt her. [n] is doing her best to keep her distracted by teaching her Karate and letting her play with her new unicorn and thinking of other things than her dead family. Thankfully, [lil] took a liking to [n] quickly. It gives her somebody to comfort her at night when the nightmares come." size 25 color "#f3f3f3"



        vbox:
            spacing 10
            add "gui/menu/everloreEntries/lilly.png"
            text "Age: 5" size 22 xpos 0.3
            text "Height: 3'4 | 104cm" size 22 xpos 0.3
            text "Status: Alive" size 22 xpos 0.3
            text "Race: Human" size 22 xpos 0.3


screen luciLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("luciLore")]


    text "[lu]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("luciLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "luciText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "Said to have suddenly appeared around 50,000 years ago, the nameless archdemon quickly rose to power in Hell's heirarchy. She caught many demons' attention due to her power, and if you know anything about Hell, that's not a good thing." size 25 color "#f3f3f3"
            text "By the time she had conquered Asmodeus' domain for herself, the other lords of Hell had already started rallying their forces for an all-out war in defense of their territory. They prepared for an attack, but it never came, [lu] had turned her attention elsewhere. Now that she had claim over a domain in Hell, she began to consort with the Old Ones." size 25 color "#f3f3f3"
            text "[lu]'s time helping the Old Ones was... weird to say the least. Though she was quick to kill demons, when it came to others, she had a bad habit of playing around with them. This cost [da] dearly when she sent [lu] to kill Baron Samedi, a god aiding the Oathbound, but she toyed with him until he escaped." size 25 color "#f3f3f3"




        vbox:
            spacing 10
            add "gui/menu/everloreEntries/luci.png"
            text "Age: ?" size 22 xpos 0.3
            text "Height: 5'4 | 164cm" size 22 xpos 0.3
            text "Status: Alive" size 22 xpos 0.3
            text "Race: Archdemon" size 22 xpos 0.3



















































screen momLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("momLore")]


    text "Mom" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("momLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "momText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "[p]'s biological mother. She was a kind woman and an exemplary mother, [p] never lacked anything when she was around. Though she was easily distracted and a bit of a klutz, she made up for it with her kindness, determination, and honest nature." size 25 color "#f3f3f3"
            text "When [p] was only 4 years old, she was killed by 2 men who attacked her in their home. She originally tried to run to get [p] out after they killed her husband, but she was grabbed and beaten. In her final moments, she noticed [p] and yelled for him to escape. She was stabbed in the back shortly after but [p] miraculously, and somewhat mysteriously, managed to escape." size 25 color "#f3f3f3"

        vbox:
            spacing 10
            add "gui/menu/everloreEntries/mom.png"
            text "Age: 36" size 22 xpos 0.3
            text "Height: 5'5 | 166cm" size 22 xpos 0.3
            text "Status: Killed" size 22 xpos 0.3
            text "Race: Human" size 22 xpos 0.3

screen reynaLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("reynaLore")]


    text "[reyna]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("reynaLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "reynaText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "[reyna] is a beautiful half-elf woman who has dedicated her life to serve [p]. She is fiercely protective of him and will do anything he asks her to do. Her servitude to him began in the year 30 AD shortly after his previous incarnation saved her and her people from slavery and certain death. While her admiration and appreciation was her original motivation to serve him, she grew to love him so dearly that nothing could shake her dedication." size 25 color "#f3f3f3"
            text "She is one of the founding members of the Oathbound. After his death in 33 AD, she got together with others who had sworn oaths to him, like [dra], and began to form the organization so [p] would have his people ready to aid him in his next life. Her people are also appreciative and would be glad to help [p], but the connection [reyna] has developed to [p] is unique, making her his greatest servant and most dedicated follower." size 25 color "#f3f3f3"
            text "The tattoo on her cheek is to commemorate the moment she was saved by [p]'s previous incarnation. The waves of water represent the tidal wave he parted when he saved her life." size 25 color "#f3f3f3"


        vbox:
            spacing 10
            add "gui/menu/everloreEntries/reyna.png"
            text "Age: 2011" size 22 xpos 0.3
            text "Height: 5'4 | 153cm" size 22 xpos 0.3
            text "Status: Alive" size 22 xpos 0.3
            text "Race: Half-Elf" size 22 xpos 0.3

screen skuldLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("skuldLore")]


    text "[s]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("skuldLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "skuldText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "[s] is one of the three Norns. Her role within the three Norns is unclear. Mythology seems to imply that she is related to what needs to occur, essentially the future, but her exact purpose is unknown." size 25 color "#f3f3f3"
            text "In terms of her personality, she is very caring and affectionate to those she loves." size 25 color "#f3f3f3"

        vbox:
            spacing 10
            add "gui/menu/everloreEntries/skuld.png"
            text "Age: ∞" size 22 xpos 0.3
            text "Height: 5'3 | 160cm" size 22 xpos 0.3
            text "Status: Eternal" size 22 xpos 0.3
            text "Race: Celestial" size 22 xpos 0.3

screen tiaLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("tiaLore")]


    text "[ti]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("tiaLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "tiaText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "[ti], is a goddess of the sea and a member of the First Ones. She is also half of the Tiamat mythos, with her sister Mat ([mad]) being the other half. She had a rough relationship with her mother Ishtar, which has led her to have conflicting feelings about her death." size 25 color "#f3f3f3"
            text "She was originally intended to be the leader of the First Ones after her mother's death, but [ti] didn't want her mother's position out of fear of becoming like her and passed on the opportunity. [mad] had no interest in leadership as well, so the role was taken by [h], one of Ishtar's most trusted subordinates." size 25 color "#f3f3f3"


        vbox:
            spacing 10
            add "gui/menu/everloreEntries/tia.png"
            text "Age: 3347" size 22 xpos 0.3
            text "Height: 5'6 | 168cm" size 22 xpos 0.3
            text "Status: Alive" size 22 xpos 0.3
            text "Race: Goddess" size 22 xpos 0.3

screen urdiLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("urdiLore")]


    text "[u]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("urdiLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "urdiText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "[u] is one of the three Norns. Her main role among the three is to hold the fabric of reality together and reverse time back to the past if something were to happen that threatens to unravel the fabric of the universe." size 25 color "#f3f3f3"
            text "She is the wisest of the Norns and is frequently occupied with the reparation of chronal anomalies." size 25 color "#f3f3f3"


        vbox:
            spacing 10
            add "gui/menu/everloreEntries/urdi.png"
            text "Age: ∞" size 22 xpos 0.3
            text "Height: 5'9 | 176cm" size 22 xpos 0.3
            text "Status: Eternal" size 22 xpos 0.3
            text "Race: Celestial" size 22 xpos 0.3

screen verdandiLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("verdandiLore")]


    text "[v]" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everlorePeople"), Hide("verdandiLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.8


        viewport id "verdandiText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "[v] is one of the three Norns. Her role within the Norns is to be the defender of the timeline in the present. She rarely intervenes however and only does so if the threat is imminent and threatens not only the present, but the past and future as well." size 25 color "#f3f3f3"
            text "She is a very powerful fighter. None know the full extent of her power due to the rarity of her appearances, but no one has been capable of besting her when she does come." size 25 color "#f3f3f3"


        vbox:
            spacing 10
            add "gui/menu/everloreEntries/verdandi.png"
            text "Age: ∞" size 22 xpos 0.3
            text "Height: 5'5 | 166cm" size 22 xpos 0.3
            text "Status: Eternal" size 22 xpos 0.3
            text "Race: Celestial" size 22 xpos 0.3




screen nikeSandalLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("nikeSandalLore")]


    text "Nike's Golden Sandal" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreObjects"), Hide("nikeSandalLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "nikeSandalText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "The goddess of victory Nike was known for wearing golden sandals into battle. Sandals such as these are impractical for battle, but Nike's love for the sandals prevented her from ever taking them off. Aside from her love for the sandals, Nike's arrogance led her to believe that proper footwear wouldn't be necessary for her to achieve victory because her powers had the potential to lead her to victory no matter the situation. Unfortunately for Nike, her arrogance and carelessness proved to be her undoing. " size 25 color "#f3f3f3"
            text "When the Old One Ghatanothoa awoke, he crawled out of his pit and began to wreak havoc across Greece. In an attempt to obtain glory, Nike flew to face him before any other gods could make it. Despite being a young god, she was confident that she could defeat him alone with her powers of victory, though unfortunately for her, her powers were not yet fully developed. With a swipe of his tentacles, Ghatanothoa took down Nike. Winded and confused, Nike struggled to stand up and attempted to fly away but Ghatanothoa slammed her with his tentacle again. The impact of the second crash killed her immediately. Her defeat was so quick and decisive, that she never had a chance to activate her abilties. The two craters caused by her crashes are now filled with water and are known as the Zerelia lakes." size 25 color "#f3f3f3"
            text "As unfortunate as her death was, there is one thing that may have brought her some peace if she had known she was dying. Her loved ones were with her until the end... Her beloved golden sandals." size 25 color "#f3f3f3"


        vbox:
            spacing 10
            add "gui/menu/everloreEntries/nikeSandal.png"
            text "Nike's Golden Sandal." size 25 xalign 0.5
            text "Don't you dare sniff it." size 25 xalign 0.5

screen jadeBookLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("jadeBookLore")]


    text "Jade Book" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreObjects"), Hide("jadeBookLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "jadeBookText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "The Five Jade Books are said to come from the heavens themselves, and have existed since before time was even a concept. If legends are to be believed, they played a role in the creation of the universe and may have been the tools used by the creator to make reality as we know it." size 25 color "#f3f3f3"
            text "The book whose power [p] absorbed was not a Jade Book itself, however, it had been created using fragments of a Jade Book that was fractured in the Aesir-Vanir war. Throughout history, the Jade Books have been used by mortals and gods alike for many reasons, though their primary use has been for war and battle. The books have been lost to time and it is theorized that two of the remaining books may have returned to the heavens. The two others however, are likely to still be on earth somewhere." size 25 color "#f3f3f3"
            text "One of the remaining books is almost certainly with Ziusudra, the last Sumerian king from before the great flood. As a reward for saving people from the flood, the benevolent god Anu gave him a Jade Book, which granted him immortality as long as he kept it with him. It is entirely possible that someone could have taken it from him since then, though Ziusudra is a wise and sneaky man. Anyone searching for him would certainly have a difficult time finding him if he does not want to be found." size 25 color "#f3f3f3"
            text "The second of the remaining books is largely a mystery. Some people think Keanu Reeves could have it, which would explain why he doesn't age and seems to appear in paintings dating back to medieval times. A more likely explanation however, is that he either has breathtaking genetics that transcend time itself, or he's a vampire. The last known location of the book is Chang'an, the capital of the Tang Dynasty. After the sacking of the city by Huang Cho, it is unlikely that the book has remained there." size 25 color "#f3f3f3"


        vbox:
            spacing 10
            add "gui/menu/everloreEntries/jadeBook.png"
            text "The book containing pieces" size 25 xalign 0.5
            text "of a shattered Jade Book." size 25 xalign 0.5

screen waystoneHubLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("waystoneHubLore")]


    text "Waystone Hub" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreObjects"), Hide("waystoneHubLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "waystoneHubText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "The waystone hub is a large magical stone in the middle of Oathwell that connects all of the Oathbounds waystones. The waystones can connect to this stone and use it as a home location to send people to upon activation. It is also possible to send people to other locations, but the stones need to be specifically tuned for it and can only be activated at the hub itself." size 25 color "#f3f3f3"
            text "Waystone Hub's are some of the oldest artifacts in Dwarven Magic Tech. They look outdated and archaic because of this, but the dwarves have never bothered to update the design because it works perfectly as intended and any modification would risk ruining its reliability. Dwarves prefer to foucs their attention elsewhere and develop new technology with other uses because of this." size 25 color "#f3f3f3"


        vbox:
            spacing 10
            add "gui/menu/everloreEntries/waystoneHub.png"
            text "The waystone hub in Oathwell." size 25 xalign 0.5

screen arioMagicPantsLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("arioMagicPantsLore")]


    text "Ario's Magic Pants" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreObjects"), Hide("arioMagicPantsLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "arioMagicPantsText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "These magic pants were created by the legendary Dwarven Smith Ario. He is famous among Dwarves and they often praise him for not only his ingenuity, but for how much of a handsome bastard he is." size 25 color "#f3f3f3"
            text "These pants seem to have a mind of their own at times. They shapeshift into whatever the wearer needs most, but they also at times shapeshift if they see that something interesting and beneficial could happen if they do something." size 25 color "#f3f3f3"
            text "The wearer simply has to touch the pants for them to appear on them and they can be talked to and given orders. You generally don't need to as they seem to know what the wearer is thinking but it is still something that can be done." size 25 color "#f3f3f3"
            text "The pants' shapeshifting ability is not limited to just changing into different types of pants, it can become full body armour and even divide into multiple parts to become a tool while still covering up the wearer." size 25 color "#f3f3f3"


        vbox:
            spacing 10
            add "gui/menu/everloreEntries/arioMagicPants.png"
            text "Ario's magic pants" size 25 xalign 0.5
            text "being worn by [p]." size 25 xalign 0.5

screen bookOfThothLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("bookOfThothLore")]


    text "The Book of Thoth" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreObjects"), Hide("bookOfThothLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "bookOfThothText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "The book of Thoth is the book used by the God Thoth to record the history of the Egyptian Pantheon. Only a chosen few got to read the full truth of the pantheon recorded within the book, and [h] was one of them." size 25 color "#f3f3f3"
            text "Much of it simply contains genealogy trees of the different gods and the pantheon's clashes with other pantheons such as the greek pantheon. It does however contain some details about past events that could flip history on its head. Unfortunately for [p], he did not get to read it and after absorbing the power within, [h] kept it with him." size 25 color "#f3f3f3"



        vbox:
            spacing 10
            add "gui/menu/everloreEntries/bookOfThoth.png"
            text "The book containing pieces" size 25 xalign 0.5
            text "of a shattered Jade Book." size 25 xalign 0.5



screen ichorLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("ichorLore")]


    text "Ichor" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreConcepts"), Hide("ichorLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "ichorText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "Ichor is a primordial energy found everywhere in the universe. Scientists know it as dark energy but have no idea what power it contains. There are two different forms of Ichor in existence: uncorrupted Ichor and corrupted Ichor. These names are not entirely accurate however, as there is no such thing as corruption in Ichor. The difference between the two forms is more of a difference in its state, rather than one being more pure than the other." size 25 color "#f3f3f3"
            text "Uncorrupted Ichor is referred to as such because it is the form of Ichor that the gods are capable of wielding. Because of this, the gods see it as the true form of Ichor and claim the other form is simply a corruption of Ichor. Corrupted Ichor is unwieldable by gods and is used by the Old Ones and monsters instead." size 25 color "#f3f3f3"
            text "The form of Ichor that is most predominant on Earth has changed many times over the course of history, the events that this are known as {i}Great Shifts{/i}. They've occured many times through the course of history and the outcome of a Great Shift changes the balance of power. When uncorrupted Ichor is the dominant type, the world enters an age of the gods, where gods are empowered further, and the Old Ones are weakened. On the other hand, if corrupted Ichor is the dominant type, the world enters a Dark Age, where monsters run rampant and the Old Ones are more powerful than the gods." size 25 color "#f3f3f3"
            text "For the last 200 years, the world has been in a unique age. Both types of Ichor have been repelled from earth, which has weakened both the gods, and the old ones. They are still present but much less powerful than they could be, which has led to an age where the mortal races can thrive as they have been interfered with very little compared to other times in history. One popular example of a Great Shift is the events of Ragnarok, this Great Shift led to an age of the gods." size 25 color "#f3f3f3"



        vbox:
            spacing 10
            add "gui/menu/everloreEntries/ichor.png"
            text "Image representing the flow" size 25 xalign 0.5
            text "of Ichor around the planet." size 25 xalign 0.5


screen objectOfPowerLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("objectOfPowerLore")]


    text "Objects Of Power" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreConcepts"), Hide("objectOfPowerLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "objectOfPowerText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "Objects of Power can vary in nature, but they generally follow the same rules and patterns. When a god dies, they do not go to an afterlife, instead, a portion of their spirit and power attaches itself to an object of great importance to them. These items become known as objects of power and can be wielded by gods and some humans who want to wield some of the dead gods' abilities. While most objects of power are created this way, there are some exceptions to the rule, though they are rare. One such exception is the Jade Books. The Jade Books are objects of power that predate the universe, and their origin is a mystery to even the gods." size 25 color "#f3f3f3"
            text "When [p] absorbs an object of power, the part of the god's spirit permanently becomes part of him. This is an ability unique to him that no one can replicate. It acts as a boost to his overall power and grants him abilities that he would have had a difficult time to master otherwise. At times, it may be unclear what ability he has received, but they always manifest when an applicable situation arises. Due to also acting as a booster shot to his power, some of the power he naturally has may awaken as well which makes it confusing to figure out whether a newfound power originates from the object of power, or from within himself." size 25 color "#f3f3f3"



        vbox:
            spacing 10
            add "gui/menu/everloreEntries/jadeBook.png"
            text "[p]'s first object of power," size 25 xalign 0.5
            text "remnants of a Jade Book." size 25 xalign 0.5

screen spiritLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("spiritLore")]


    text "Spirit" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreConcepts"), Hide("spiritLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "spiritText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "The spirit is the core of every living being including mortals, gods, animals, etc. Everybody's physical body is a manifestation of the spirit, any changes made to the spirit will manifest physically on the being's body and mind." size 25 color "#f3f3f3"
            text "Different beings have varying levels of strength within their spirit, this strength influences how the spirit resists and controls Ichor. Gods have especially powerful spirits and are capable of wielding vast amounts of Ichor while mortal spirits are generally very weak and get eroded by Ichor." size 25 color "#f3f3f3"
            text "Upon death, unless cursed or saved by a powerful entity, the spirit dissipates and is transformed into Ichor and returns into the Eternal Sea of Ichor that flows through the universe. Mysteriously, gods have a slightly different fate. While the vast majority of their spirit returns to the Eternal Sea, a small portion of their spirit remains in an object they hold dear and turns it into an object of power. On extremely rare occasions, rather than an object, a god's spirit may enter a living being they love and empower them. When the god Loki was killed, this is what happened to his pet wolf Fenrir and gave him the strength to kill Odin during Ragnarok." size 25 color "#f3f3f3"




        vbox:
            spacing 10
            add "gui/menu/everloreEntries/spirit.png"
            text "Visual representation of a spirit." size 25 xalign 0.5

screen soulLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("soulLore")]


    text "Soul" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreConcepts"), Hide("soulLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "soulText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "Since mortal spirits are weak and prone to Ichor erosion, the soul is there to protect the spirit. The soul acts as a shell that repels Ichor and keeps it out of the spirit. While this protects mortals, it also prevents them from using the power of Ichor." size 25 color "#f3f3f3"
            text "Despite the presence of the soul, there are ways for mortals to wield Ichor, though they can wield much less than gods and there are many risks and drawbacks. The first and safest way to do so is to wield an artifact that channels Ichor. This method allows the users will to bend Ichor but only in the way the artifact allows them to. The second method isn't so easy." size 25 color "#f3f3f3"
            text "The second method for a mortal to use Ichor, is for them to crack their souls. The process is extremely painful and permanently modifies their physical and spiritual makeup. It allows a small amount of Ichor to pass through their soul and for their soul to reach out and manipulate Ichor, this results in them becoming sorcerors. These cracks in their soul are permanent and get passed on genetically due to the Ichor altering their spirit and therefor altering their genetic makeup, since the body is a reflection of the soul." size 25 color "#f3f3f3"






        vbox:
            spacing 10
            add "gui/menu/everloreEntries/soul.png"
            text "The soul covering a mortal spirit." size 25 xalign 0.5


screen fallOfOldOathwellLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("fallOfOldOathwellLore")]


    text "The Fall of Old Oathwell" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreEvents"), Hide("fallOfOldOathwellLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "fallOfOldOathwellText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "On the night that [p]'s parents were killed, a simultaneous attack on Oathwell was launched by a contingent of the First Ones. The goal of the attack was to exterminate the Oathbound and eliminate the man known as the Stygian Wraith, [dra]. Though their forces were mainly composed of mortals, the Oathbound put up a fierce resistance. Approximately half of the gods who were attacking the Oathbound were killed that night." size 25 color "#f3f3f3"
            text "If civilians and non-combatants had been able to escape, it is highly likely that the Oathbound would have been able to repel the attack. Unfortunately, the First Ones thought ahead and jammed Oathwell's waystone. This limited the Oathbound combatants as they were forced to focus on covering the escape and reducing casualties." size 25 color "#f3f3f3"
            text "Ultimately, the Oathbound were defeated and their members either died, went into hiding, or completely disappeared. The most significant of the disappeared members was Baron Samedi, the god of the dead who had long been an ally of the Oathbound." size 25 color "#f3f3f3"
            text "Significant God Deaths:" size 25 color "#f3f3f3"
            text "Morpheus - Killed by Baron Samedi" size 25 color "#f3f3f3"
            text "Höðr - Killed by Draxus" size 25 color "#f3f3f3"
            text "Karni - Killed by Reyna" size 25 color "#f3f3f3"
            text "Malsumis - Killed by Draxus" size 25 color "#f3f3f3"
            text "Lugh - Killed by Draxus" size 25 color "#f3f3f3"
            text "Cailleach - Killed by Draxus" size 25 color "#f3f3f3"
            text "Whiro - Killed by Draxus and Reyna" size 25 color "#f3f3f3"
            text "Apophis - Killed by Reyna" size 25 color "#f3f3f3"
            text "Erebus - Killed by Baron Samedi, Marianne, Lu Dongbin, and Reyna" size 25 color "#f3f3f3"
            text "Chernobog - Killed by Baron Samedi" size 25 color "#f3f3f3"
            text "Sekhmet - Killed by Draxus and Lu Dongbin" size 25 color "#f3f3f3"





        vbox:
            spacing 10
            add "gui/menu/everloreEntries/fallOfOldOathwell.png"
            text "Draxus protecting Bella during the attack." size 25 xalign 0.5

screen firstFamilyTragedyLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("firstFamilyTragedyLore")]


    text "[p]'s First Family Tragedy" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreEvents"), Hide("firstFamilyTragedyLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "firstFamilyTragedyText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "One night, when [p] was 4 years old, he woke up in the middle of the night to loud noises in his home. He quickly ran to his parents room where he found his father hunched over the bed. Thinking he was asleep, he went over and tapped on his head to wake him up, but the spot he touched was soft and wet. While he didn't understand it, he knew something was wrong and ran out of the room crying." size 25 color "#f3f3f3"
            text "He ran to the living room where he could hear his mother screaming, and came face to face with 2 strange men beating her. She screamed for him to run and was immediately stabbed in the back afterward." size 25 color "#f3f3f3"
            text "[p] managed to escape and went to live with his aunt and uncle. They were thankful that he was safe, but no one understood how he managed to survive that night. To this day, it remains a mystery." size 25 color "#f3f3f3"





        vbox:
            spacing 10
            add "gui/menu/everloreEntries/firstFamilyTragedy.png"
            text "The death of [p]'s mother." size 25 xalign 0.5

screen evermoreFestivalLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("evermoreFestivalLore")]


    text "Evermore Festival" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreEvents"), Hide("evermoreFestivalLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "evermoreFestivalText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "The Evermore Festival is a yearly festival that takes place in Walton. People come from all over the country and even internationally to come take part in the activities. Walton is abnormally big for a town with such a small population, this is due to how popular the festival is. A lot of infrastructure and buildings were built for the purpose of housing and entertaining visitors during the festival to generate more money for the local economy." size 25 color "#f3f3f3"
            text "The festival is said to have began thousands of years ago outside North America. No one remembers it's origins however, nor why it was moved to Walton. Historians that have looked into the subject cannot find any definite answers, though they all believe it used to be much more culturally important than people now perceive it to be. Nowadays, it is mainly used as an excuse for people to dress up in fun costumes, participate in family activities, and get drunk with friends." size 25 color "#f3f3f3"





        vbox:
            spacing 10
            add "gui/menu/everloreEntries/evermoreFestival.png"
            text "Emily at the costume contest." size 25 xalign 0.5



screen firstOnesLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("firstOnesLore")]


    text "First Ones" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreGroups"), Hide("evermoreFestivalLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "firstOnesText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "The First Ones are an organization of gods led by Harpocrates. They were one of the major factions during the war 2000 years ago. For most of the First Ones existence, Ishtar led the organization until her mysterious death a few years ago. [ti] and [mad] were to inherit the leadership position but but both of them turned it down, preferring to let someone else take the role." size 25 color "#f3f3f3"
            text "The First Ones are much fewer in number than they once were, at their peak, the First Ones was comprised of 312 gods. Their numbers have dwindled over the years and they have very few gods in their ranks. The main reasons their ranks have depleted is due to death, diverging interests, and internal conflict." size 25 color "#f3f3f3"





        vbox:
            spacing 10
            add "gui/menu/everloreEntries/firstOnes.png"


screen orderOfDagonLore:
    use everloreEntryTemplate


    imagebutton:
        idle "gui/menu/everloreHomeIdle.png"
        hover "gui/menu/everloreHomeHover.png"
        action [ShowMenu("everloreHome"), Hide("orderOfDagonLore")]


    text "The Order of Dagon" outlines [(2, "#000000", 2, 2)] size 65 xalign 0.5 yalign 0.07


    imagebutton:
        yalign 1.0

        idle "gui/menu/galleryBackPurple.webp"
        hover "gui/menu/galleryBackWhite.webp"
        action [ShowMenu("everloreGroups"), Hide("orderOfDagonLore")]


    grid 2 1:
        spacing 100
        xalign 0.55
        yalign 0.7


        viewport id "orderOfDagonText":
            draggable True
            scrollbars "vertical"
            xmaximum 600
            ymaximum 750


            has vbox
            spacing 20
            text "The Order of Dagon is a cult dedicated to the worship of Dagon. The cult was craeted long ago but had fallen apart shortly after Dagon was sealed away. With the return of Dagon, she has begun to rebuild her following in Quebec and plans to expand worldwide." size 25 color "#f3f3f3"
            text "High rank cultists can be turned into monsters by Dagon to better serve her. The types of monsters vary but the most common ones are vampires, oni, and werewolves. Regular cultists do not get turned into monsters, they do however get a curse of demonic protection placed on them and their family. This is to assure their safety if and when demons are released for soul harvesting." size 25 color "#f3f3f3"





        vbox:
            spacing 10
            add "gui/menu/everloreEntries/orderOfDagon.png"
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
