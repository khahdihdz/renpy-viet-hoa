label meetFairyQueen:
    $ Tita_path = True
    play music "audio/songs/silentForest.mp3"
    show black with fade
    scene meetfairyqueen1 with fade
    p "(Is this the place?)"
    p "(Everything around it is lighting up, I don't see any fairies though...)"
    p "(Are they sleeping?)"
    "Feminine Voice" "Who goes there!?"
    p "Hello? Who are you? Come out!"
    tita "You dare disrespect [tita], {i}Almighty Queen of the Fairies{/i}?!"
    tita "You're gonna get it now!"
    p "(Oh crap, should I run?)"
    tita "You don't even respect me enough to look at me?"
    tita "That's it, get ready for my Titanium Fist!"
    p "I don't even know where you are!"
    p "(Hold on, I feel something approaching... My shin?)"
    play sound "audio/punch.mp3"
    show meetfairyqueen2 with d3
    tita "*Grunt*"
    show meetfairyqueen3 with dis
    tita "Oww!"
    p "Hử..."
    p "(I guess I had nothing to fear.)"
    scene meetfairyqueen4 with fade
    tita "Let me go! I can fly for myself!"
    show meetfairyqueen5 with dis
    tita "First you disrespect me, then you grab me?"
    tita "You're in a lot of trouble, what do you have to say for yourself?"
    show meetfairyqueen6 with d3
    p "I'm sorry, I'm new around here, I didn't mean to disrespect you."
    p "Is there any way I can make it up to you?"
    show meetfairyqueen7 with d3
    tita "Hmph!"
    show meetfairyqueen8 with d3
    tita "..."
    show meetfairyqueen9 with d3
    tita "Maybe there is one way."
    hide meetfairyqueen9 with d3
    p "Tell me, I'll see what I can do."
    show meetfairyqueen9 with d3
    tita "The fairies are getting weak. You're strong."
    hide meetfairyqueen9 with d3
    p "Ok?"
    show meetfairyqueen9 with d3
    tita "My children all hid when they felt you approaching. The new fairies need to be stronger to protect our home."
    hide meetfairyqueen9 with d3
    p "Soooo... How do I help with that?"
    show meetfairyqueen10 with d3
    tita "Do I have to spell it out for you!"
    show meetfairyqueen11 with d3
    tita "{size=-10}I'll give you permission to impregnate me...{/size}"
    show meetfairyqueen12 with d3
    p "You're cute and all, but how would I even fit?"
    show meetfairyqueen13 with d3
    tita "I'll..."
    show meetfairyqueen14 with d3
    tita "I'll make it work!"
    tita "Do you accept my gift?"
    show meetfairyqueen15 with d3
    p "(Sheesh, she needs to chill out a bit.)"
    p "(Do I want to do this though? It could be interesting...)"
    menu:
        "Chấp nhận":
            p "Let's do it."
            show meetfairyqueen17 with d3
            tita "Yay!"
            p "(Yay?)"
            show meetfairyqueen18 with d3
            tita "*Clears throat* I mean good!"
            tita "Lie down and get naked, I can handle this."
        "Từ chối":


            hide meetfairyqueen15 with d3
            tita "Fine! Then leave!"
            show meetfairyqueen16 with d3
            p "(Well, that was something...)"
            stop music fadeout 2.0
            jump afterFairyMeetSleep

label fairyQueenFirstFuck:
    scene meetfairyqueen19 with fade
    tita "..."
    show fairyqueenfirst1 with d3
    tita "It's a little bigger than I expected..."
    show fairyqueenfirst2 with d3
    tita "I can still do this. Get ready."
    show fairyQueenHugjob with dis
    p "(It kind of tickles.)"
    p "(I can't say it feels bad though!)"
    tita "It's so warm... "
    tita "You better thank me later!"
    p "..."
    scene fairyqueenfirst3 with fade
    tita "I'm putting it in."
    p "(There's no way this'll work...)"
    tita "You better make it quick!"
    show fairyQueenFuck1 with dis
    p "(How..?)"
    tita "Ah!"
    p "Holy shit you're tight!"
    tita "Có!"
    p "(By fairy standards though, she must be pretty fucking loose...)"
    p "(Oh well, it works out for me.)"
    p "Does it hurt!"
    tita "N- No! Y- You can't hurt me!"
    tita "*Panting*"
    p "(Is she going to pass out?)"
    p "(There's no way she can breathe properly right now...)"
    tita "Ahhhh!"
    tita "Fuck!"
    p "(I'm not gonna last much longer, she's way too tight.)"
    p "(I'm almost overstimulated.)"
    p "[tita] I'm gonna cum!"
    tita "Not yet!"
    tita "I- I mean make it quick, I'm only doing this for you!"
    tita "{size=-20}Ahhh, it's soooo good...{/size}"
    p "(Why won't she just admit she likes it?)"
    tita "Ahhh!"

    p "Em ra đây!"
    scene fairyqueenfirst4 with flash
    show fairyqueenfirst5 with vpunch
    show fairyqueenfirst6 with dis
    show fairyqueenfirst7 with dis
    tita "*Coughing*"
    play sound "audio/slimeSplat.mp3"
    show fairyqueenfirst8 with vpunch
    p "(Oh fuck!)"
    play sound "audio/wetSlap.mp3"
    show fairyqueenfirst9 with vpunch
    p "(Shit, I hope I didn't just kill the queen of the fairies...)"
    p "(How did it even come out of her mouth? How the fuck does fairy biology work?)"
    scene fairyqueenfirst10 with dis
    tita "*Heavy Breathing*"
    tita "Leave me, my kids will take care of me."
    p "Uhm... Alright."
    p "I could just rinse you off though."
    tita "No..."
    p "Are you sure?"
    tita "I don't need your help..."
    p "Okay then..."
    show fairyqueenfirst11 with dis
    p "Take care."
    tita "*Mumbling*"
    show fairyqueenfirst12 with dis
    p "(That was kind of hot.)"
    p "(Her poor kids though, having to pick up their mother like this...)"
    stop music fadeout 2.0
    stop ambient fadeout 2.0
    show black with fade
    $ renpy.end_replay()
    "Back at [bella]'s house."
    jump afterFairyMeetSleep
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
