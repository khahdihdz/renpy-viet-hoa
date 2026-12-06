label Pool_Changing:

    scene expression ("pc.webp")
    p "(Here goes nothing...)"
    show expression ("pc1.webp")
    play sound "audio/tick.mp3"

    p "Stop."
    hide expression ("pc1.webp")
    with dissolve
    p "(Time to go in!)"
    show expression ("pc2.webp")
    with fade
    play music "audio/songs/uptosomething.mp3" fadein 2.0
    p "(Man I could get used to this!)"
    show expression ("pc3.webp")
    with fade
    p "(I can pretty much peek on anyone I want!)"
    show expression ("pc4.webp")
    p "(They won't even know!)"
    p "(I wonder where Melanie is?)"

    menu:
        "Tìm [m]":
            show expression ("pc8.webp")
            with fade
            p "(Cô ấy kia rồi!)"
            if m_love >= 3:
                p "(Do I even need to stop time to peek on her at this point?)"
                p "(She seems pretty willing to show me her body on her own.)"
                p "(If only I could make time keep going for only her...)"
                p "(Should I try? I don't know the limits of my power yet...)"
                menu:
                    "Thử đi":
                        show expression ("pc9.webp")
                        p "(Why not, what do I have to lose.)"
                        p "(How do I even do this... Would it work if I think of time starting for her?)"
                        p "(Here goes nothing.)"
                        play sound "audio/tick.mp3"
                        p "On."
                        $ Melanie_Fondle = True
                        scene expression ("melf.webp")
                        m "(Why's it so quiet?)"
                        show expression ("melf1.webp")
                        with dissolve
                        m "[p] how did you get here?!"
                        show expression ("melf2.webp")
                        with dissolve
                        p "I can't believe it worked!"
                        hide expression ("melf2.webp")
                        with dissolve
                        m "What worked?"
                        $ m_love += 1

                        show expression ("melf3.webp")
                        with dissolve
                        p "I guess it's time I explained my power to you."
                        show expression ("melf4.webp")
                        with dissolve
                        m "Teleportation, invisibility?"
                        hide expression ("melf4.webp")
                        with dissolve
                        p "Look around you."
                        show expression ("melf5.webp")
                        with dissolve
                        m "..."
                        scene expression ("melf6.webp")
                        with dissolve
                        m "Did you freeze everyone?!"
                        show expression ("melf7.webp")
                        with dissolve
                        p "I stopped time!"
                        show expression ("melf8.webp")
                        with dissolve
                        m "How come time is still on for me?"
                        show expression ("melf9.webp")
                        with dissolve
                        p "Well I just discovered that I can make time turn back on for specific people!"
                        show expression ("melf10.webp")
                        with dissolve
                        m "That's awesome, so that's how you saved [e]?!"
                        show expression ("melf11.webp")
                        with dissolve
                        p "Pretty much!"

                        jump Melanie_Fondling
                    "Vô ích thôi":

                        p "(There's no point in trying, I don't even know how these powers work.)"
                        show expression ("pc10.webp")
                        p "(I'll just get a good look.)"
                        show expression ("pc11.webp")
                        p "(Incredible...)"
        "Tiếp tục nhìn xung quanh":
            show expression ("pc5.webp")
            p "(There are some gorgeous girls in Melanie's class!)"
            p "(I should do this more often!)"
            show expression ("pc6.webp")
            p "(I mean, now that I've already seen them, what's wrong with doing it again?)"
            show expression ("pc7.webp")

            p "(I think I've had enough, I'll get back to class.)"
            stop music fadeout 4.0
    scene expression ("pc.webp")
    with fade
    " "
    show expression ("pc1.webp")
    hide expression ("pc1.webp")
    with dissolve
    p "On."

    jump End_day2


label Melanie_Fondling:

    scene expression ("melf12.webp")
    with dissolve
    m "But wait..."
    m "Does that mean you were spying on me when you came in here?"
    show expression ("melf13.webp")
    with dissolve
    p "Uhh... You and everyone else."
    hide expression ("melf13.webp")
    with dissolve
    m "You horny bastard."
    m "I told you that you'd see these more often, you just have to ask!"
    m "Since seeing them clearly isn't enough for you..."
    m "I guess I'll just have to handle..."
    scene expression ("melf14.webp")
    with dissolve
    m "That."
    show expression ("melf13.webp")
    with dissolve
    p "Wait, for real?"
    show expression ("melf12.webp")
    with dissolve
    m "Yes! Now stop acting like a virgin and whip it out already!"
    hide expression ("melf12.webp")
    with dissolve
    p "O-Ok!"
    scene expression ("melf16.webp")
    " "
    show expression ("melf15.webp")
    with dissolve
    m "[e] did say it was big, but that's gigantic!"
    m "Which makes it all that much more fun!"
    play ambient "audio/handy.mp3"
    stop music fadeout 3.0
    scene Melanie_handy with dis
    m "Let me handle this."



    " "
    p "(Holy shiiiit, I can't believe it!)"
    m "You know, you keep acting surprised but you knew what you were doing."
    m "Freezing time for everyone but us."
    m "While we're around all my naked classmates."
    m "You're smarter than you look."
    p "I swear to god I thought you'd just let me touch them."
    m "Hử..."
    scene expression ("melf17.webp")
    with dissolve

    m "Maybe you are still a dumbass after all."


    stop ambient
    p "I'd be offended if I could think straight."
    m "Stop thinking, just enjoy."
    scene Melanie_blowy with dis
    play ambient "audio/blow.mp3"
    with dissolve

    " "
    p "Ahh..."
    p "(Her mouth feels so good!)"
    p "Ahh!"
    " "
    " "
    p "[m] I'm gonna cum!"
    stop ambient
    scene expression ("melf18.webp") with d5

    p "Oh god!"
    show expression ("melf19.webp")
    with flash
    hide expression ("melf19.webp")
    with flash
    show expression ("melf19.webp")
    with flash
    " "
    scene expression ("melf20.webp")
    with dissolve
    " "
    show expression ("melf21.webp")
    with dissolve
    " "
    show expression ("melf22.webp")
    with dissolve
    p "You swallowed it?"
    scene expression ("melf23.webp")
    with dissolve
    m "Well it's a lot easier."
    m "Besides, that was fun."
    show expression ("melf24.webp")
    with dissolve
    p "So are we ever gonna do this again?"
    show expression ("melf25.webp")
    with dissolve
    m "Hmmm..."
    m "If I feel like it."

    p "(Coming here was the best decision I ever made!)"
    m "Now get out and start time again, I've got a class to take."
    p "Haha good luck with class then!"
    show expression ("pc.webp")
    with fade
    " "
    $ renpy.end_replay()
    jump End_day2

label Melanie_Cunnilingus_ask:

    p "..."
    p "(Why do I feel observed?)"
    scene expression ("melstud14.webp")
    " "
    p "You ok?"
    show expression ("melstud15.webp")
    m "Yeah, I was just thinking."
    show expression ("melstud16.webp")
    with dissolve
    m "What I said at lunch about us girls having our needs is true."
    m "I took care of your needs, you know."
    show expression ("melstud17.webp")
    with dissolve
    m "I think it's my turn."
    menu:
        "Eww không":
            jump Melanie_Cunnilingus_Reject
        "Tất nhiên":

            $ m_love += 2
            jump Melanie_Cunnilingus



label Melanie_Cunnilingus_Reject:
    $ m_love -= 3

    scene expression ("melstud18.webp")
    with dissolve
    p "Eww no, eating pussy is gross!"
    show expression ("melstud19.webp")
    with dissolve
    m "So I swallow your cum and this is how you pay me back?"
    m "Fine, but don't count on getting many more favours..."
    hide expression ("melstud19.webp")
    with dissolve
    p "Come on..."
    p "We won't even have time to finish the book at this rate if I start doing things like that."
    show expression ("melstud19.webp")
    with dissolve
    m "Are you dumb? You can literally stop time! Just stop it and we can get it all over with."
    hide expression ("melstud19.webp")
    with dissolve
    p "I hadn't thought of that."
    p "(Guess I am dumb)"
    show expression ("melstud19.webp")
    with dissolve
    m "I wouldn't expect much from a guy who can't eat pussy anyways..."
    hide expression ("melstud19.webp")
    with dissolve
    p "I'll stop time then, we'll finally be able to get a good chunk of work done."
    show expression ("melstud20.webp")
    with dissolve
    m "Good..."
    show expression ("melstud21.webp")
    play sound "audio/tick.mp3"
    p "Stop."
    show expression ("melstud22.webp")
    with dissolve
    play sound "audio/tick.mp3"
    p "On."
    show expression ("melstud23.webp")
    with dissolve
    m "This is gonna be a long night..."
    stop music fadeout 2.0
    jump Book_Timestop

label Melanie_Cunnilingus:


    scene expression ("melstud24.webp")
    with dissolve
    p "Of course, you really want me to?"
    show expression ("melstud25.webp")
    with dissolve
    m "Duh, why would I swallow your cum and ask you to do this for me if I didn't want to?"
    p "(Finally! I'll get to taste her sweet pussy!)"
    m "Do you know how to do it though?"
    hide expression ("melstud25.webp")
    with dissolve
    p "I uhh..."
    p "I watched a few videos about how to do it a few years ago in case it ever happened..."
    show expression ("melstud25.webp")
    with dissolve
    m "*Sighs* What a loser."
    m "Let's see if those videos were any good then."
    m "Come to the edge of the bed."
    stop music fadeout 2.0
    show expression ("melstud26.webp")
    with fade
    p "(Wow, she's already soaking wet!)"
    show expression ("melstud27.webp")
    with dissolve
    stop music fadeout 2.0
    m "Oh shit, you're actually pretty good!"
    show expression ("melstud28.webp")
    with dissolve

    p "(That's a relief.)"
    play ambient "audio/melanie_cuni.mp3" fadein 1.0

    scene melanie_cuni with dis
    m "Ahhh..."
    m "Oh [p]!"
    m "This is incredible!"
    m "Tiếp tục đi!"
    m "Ahhhh!"
    scene expression ("melstud29.webp")
    with dissolve


    m "Nhanh hơn!"
    show expression ("melstud30.webp")
    with dissolve
    " "
    scene melanie_cuni2 with dis

    m "Holy shit!"
    m "Ahhh!"
    m "I can't hold it much longer!"
    m "Em ra đây!"
    stop ambient fadeout 2.0
    play sound "audio/Mel_orgasm.wav"
    scene expression ("melstud31.webp")
    with flash


    p "(I did it!)"
    scene expression ("melstud32.webp")
    with flash

    m "AHHHH!"
    show expression ("melstud33.webp")
    with flash
    " "


    scene expression ("melstud34.webp")
    with fade
    play ambient "audio/mel_cuni_outside.mp3"
    m "AHHHHH!"
    show expression ("melstud35.webp")
    with dissolve
    e "(Geez can they keep it down?)"
    show expression ("melstud36.webp")
    with dissolve
    e "(It does sound like [m] was having a lot of fun though...)"
    show expression ("melstud37.webp")
    with dissolve
    e "..."
    show expression ("melstud38.webp")
    with dissolve
    e "(No, stop! Don't be a perv!)"
    show expression ("melstud39.webp")
    with dissolve
    e "(They're my brother and sister...)"
    stop ambient fadeout 2.0
    scene expression ("melstud40.webp")
    with fade
    play music "audio/songs/melanie.mp3" fadein 3.0

    m "That was amazing!"
    m "Those videos you watched really paid off."
    m "We should do this more often."
    show expression ("melstud41.webp")
    with dissolve
    p "Definitely."
    p "Can I get my turn now?"
    show expression ("melstud42.webp")
    with dissolve
    m "Heh no."
    m "I have to make you wait a bit so you appreciate it."
    $ renpy.end_replay()

    show expression ("melstud43.webp")
    with dissolve
    p "Aww come on."
    show expression ("melstud44.webp")
    with dissolve
    m "Anyways we need to get back to work."
    show expression ("melstud45.webp")
    with dissolve
    m "Come on, do your time stoppy thingy so we can get this done!"
    show expression ("melstud46.webp")
    with dissolve
    p "Alright..."
    show expression ("melstud47.webp")
    play sound "audio/tick.mp3"
    p "Stop."
    hide expression ("melstud47.webp")
    with dissolve
    play sound "audio/tick.mp3"
    p "On."
    show expression ("melstud48.webp")
    with dissolve
    m "This is gonna be a long night..."
    jump Book_Timestop

label Melanie_Sex_Rejection:
    scene camb37 with fade
    play music "audio/songs/lessThanEndless.mp3" fadein 1.0
    p "What did you think of [cam]?"
    show camb38 with d5
    m "Honestly, I liked her."
    hide camb38 with d5
    p "You said that earlier but you really mean it?"
    show camb38 with d5
    m "Why is that so surprising? She seems like a good person, I'm sure we'll get along."
    show camb39 with d5
    m "Just don't forget about us [p]."
    show camb40 with d5
    p "What?! I wouldn't forget you guys!"
    m "Mhmm."
    show camb41 with d5
    m "Although..."
    scene camb42 with dis
    play sound "audio/clothes2.mp3"
    m "I guess it would be hard to forget the fun we have together."
    show camb43 with d5
    p "You know... There is one way it could become even more unforgettable."
    show camb44 with d5
    m "Oh I know, trust me."
    m "But we can't do that yet."
    hide camb44 with d5
    p "(Shit, I was really hoping she'd want to...)"
    p "Why not?"
    show camb45 with d5
    m "Just go camping and we'll talk about it when you get back."
    show camb46 with d5
    p "We can talk about this right now, though?"
    hide camb46 with d5
    m "No we can't, it would ruin it."
    show camb46 with d5
    p "(Ruin it? But how?)"
    p "But-"
    show camb47 with d5
    m "I don't care if you have super powers, my foot will still find a way up your ass if you don't stop!"
    show camb48 with d5
    p "O-Ok."
    show camb49 with d5
    m "Good."
    show camb50 with d5
    m "I'm doing this for you [p], go get some sleep and we'll talk when we have time for it."
    scene camb46 with d5
    p "(Doing this for me? I'd be way happier if she was doing it WITH me!)"
    p "Được rồi."
    p "(I'll let go for now. There's no stopping [m] once she gets an idea in her head.)"
    show camb50 with d5
    m "Good night, little bro."
    hide camb50 with d5
    p "Goodnight [m]."
    stop music fadeout 2.0
    jump Camp_morning
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
