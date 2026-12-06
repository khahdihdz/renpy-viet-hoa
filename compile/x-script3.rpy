
label Flashback_One:
    define persistent.p_name = p
    scene expression ("black.webp")
    with flash
    stop music fadeout 3.0
    play ambient "audio/horror.mp3"
    " "
    p "(Not again...)"
    Man "There's a kid on the ground!"
    p "(Everyone...)"
    Man "Somebody help him!"
    p "(Why does this keep happening to me!)"
    "Woman" "I've got him!"
    p "(Maybe everyone is right...)"
    "Woman" "Are you ok?"
    p "(Maybe I am cursed...)"
    "Woman" "I can feel a pulse! He's alive!"
    p "(I wish I was never born...)"
    "Woman" "Open your eyes if you can hear me."
    p "..."
    "Woman" "*In a gentle voice* Please sweetie, I'm here to help."
    scene expression ("fire.webp")
    with dissolve
    " "

    play music "audio/fire.mp3" fadein 2.0
    show expression ("fire1.webp")
    with dissolve
    n "Good boy! Come with me, we need to get back so the firemen can save the day!"
    show expression ("fire2.webp")
    with dissolve
    p "..."
    hide expression ("fire2.webp")
    with dissolve
    n "Don't look, just come with me, everyone here will do everything they can to help!"
    show expression ("fire3.webp")
    with dissolve
    p "..."
    show expression ("fire4.webp")
    with dissolve

    Man "Is he ok?"
    show expression ("fire5.webp")
    with dissolve
    n "Yes, however I think he might have breathed in a bit of Carbon Dioxide on his way out."
    show expression ("fire6.webp")
    with dissolve
    Man "The ambulances are on their way, keep him safe while we wait!"
    show expression ("fire7.webp")
    with dissolve
    " "
    scene expression ("fire8.webp")
    with dissolve
    "Neighbour's daughter" "Is that [p]?"
    "Neighbour's daughter" "But wait! Where is she!?"
    show expression ("fire9.webp")
    with dissolve
    "*Tears start welling up in your eyes*"
    show expression ("black.webp")
    with dissolve
    "Neighbour" "Stay back Sophia! Let them do their job, I'm sure they'll save your friend and her parents!"
    "Neighbour" "..."
    "Neighbour" "I told you he was bad news Maria! Look at this place!"
    show expression ("fire10.webp")
    with dissolve
    n "Hey now, it's ok, just look at me!"

    show expression ("fire11.webp")
    with dissolve
    n "Stay strong for me, this is scary! I'm glad I have a strong boy like you to protect me!"
    show expression ("fire12.webp")
    with dissolve
    p "Camilla..."
    scene expression ("fire13.webp")
    with dissolve
    n "Is that your sister's name?"
    show expression ("fire14.webp")
    with dissolve
    p "..."
    show expression ("fire15.webp")
    with dissolve
    n "The firemen are gonna do everything they can to save her, we just have to wait!"
    n "Can you tell me your name?"
    hide expression ("fire15.webp")
    with dissolve
    p "..."
    show expression ("fire16.webp")
    with dissolve

    " "
    scene expression ("black.webp")
    with fade
    play sound "audio/ambulance.mp3" fadein 2.0
    stop music fadeout 2.0
    stop ambient fadeout 2.0

    " "
    stop sound fadeout 3.0
    play ambient "audio/hospital.mp3" fadein 2.0
    scene expression ("hospital.webp")
    with fade
    n "How's he doing?"
    show expression ("hospital1.webp")
    "Doctor" "He's sleeping right now, but there's nothing to worry about."
    "Doctor" "He breathed in a bit of smoke like you suspected, but we expect him to make a full recovery."
    show expression ("hospital2.webp")
    n "Good, I'm glad to hear it!"
    scene expression ("hospital.webp")
    with dissolve
    n "What about his family?"
    n "I left early to accompany him in the ambulance so I didn't get to see if they made it."
    show expression ("hospital1.webp")
    "Doctor" "To my knowledge, they aren't here..."
    "Doctor" "Based on what I heard about the fire... Well, I'd prepare for the worst. The Sheriff will likely be able to tell you more."
    hide expression ("hospital1.webp")
    n "I was scared you'd say that... I'll stay with him until he wakes up, thank you Dr. Dolion."
    show expression ("hospital3.webp")
    with dissolve
    "Doctor" "My pleasure."


    scene expression ("black.webp")
    with fade
    play sound "audio/1vibe.mp3"
    " "


    n "Yes [m]"

    show expression ("hospital4.webp")
    with dissolve
    n "Yes I'm still at the hospital."
    show expression ("hospital5.webp")
    with dissolve
    n "Oh he's waking up! Go get a frozen pizza from the freezer, I don't know when I'll be back."
    n "*Sighs* Give it to [e]... She'll know what to do."
    n "Gotta go! Love you!"
    show expression ("hospital6.webp")
    with dissolve
    n "Hey sweetie how are you feeling?"
    play sound "audio/reverseRise.mp3"
    stop ambient fadeout 1.0
    play music "audio/songs/notBlue.mp3" fadein 3.0
    scene expression ("reunion.webp")
    with flash


    cam "You remember me?"
    show expression ("reunion1.webp")
    with dissolve
    p "But how..."
    p "The fire..."
    hide expression ("reunion1.webp")
    with dissolve
    cam "I was burned but I'm still alive."
    show expression ("reunion2.webp")
    with dissolve
    cam "I got my tattoos to hide the burn scars."
    cam "The-"
    scene expression ("reunion3.webp")
    with flash
    p "*Sobbing*"
    show expression ("reunion5.webp")
    with dissolve
    cam "*Voice quivering* I was scared you wouldn't remember me."
    show expression ("reunion4.webp")
    with dissolve
    p "How could I forget you."
    p "I was broken when I thought you died."
    hide expresssion ("reunion4.webp")
    with dissolve
    cam "I'm sorry I didn't find you sooner, if it was up to me I'd have gone to look for you right away."
    scene expression ("reunion6.webp")
    with dissolve
    p "I'm just glad you're ok."
    show expression ("reunion7.webp")
    with dissolve
    " "
    show expression ("reunion8.webp")
    with dissolve
    t "I'm sorry to interrupt. [p] I'll let [mf] know you're excused from class, I'm sure your sisters won't mind bringing your things home."
    t "I want to leave you guys some time to catch up."
    show expression ("reunion9.webp")
    with dissolve
    p "Thank you [t]."
    hide expression ("reunion9.webp")
    with dissolve
    t "You're welcome"
    if Tamia_path:
        t "After what you told me about your past, I don't want to keep you from this reunion."
    t "Have a nice day guys."
    show expression ("reunion9.webp")
    with dissolve
    p "Cảm ơn anh!"
    show expression ("reunion10.webp")
    with dissolve
    $ cammet = True
    $ cmet = True
    $ amet = True
    $ tmet = True

    cam "..."
    show expression ("reunion11.webp")
    with dissolve
    p "..."
    scene expression ("reunion12.webp")
    with dissolve
    cam "Where do we even begin..."
    show expression ("reunion13.webp")
    with dissolve
    p "I don't even know..."
    p "Where have you been all this time?"
    hide expression ("reunion13.webp")
    with dissolve
    cam "Come with me to my car, it's just down the road. I'll take you to my place and we can talk more while we head there."
    show expression ("reunion13.webp")
    with dissolve
    p "Yeah, I don't think this is the best place to talk..."
    stop music fadeout 3.0
    play ambient "audio/streets.mp3" fadein 1.0

    scene expression ("reunion14.webp")
    with fade
    " "
    show expression ("reunion15.webp")
    with dissolve

    play sound ("audio/beep.wav")
    show expression ("reunion16.webp")
    with dissolve
    $ cam_love = 0
    menu:
        "Khen xe của cô ấy":
            $ cam_love += 1

            show expression ("reunion17.webp")
            with dissolve
            p "Wait this is your car?"
            show expression ("reunion18.webp")
            with dissolve
            cam "Yes, you like it?"
            show expression ("reunion19.webp")
            with dissolve
            p "It's awesome! How did you even afford this?"
            show expression ("reunion20.webp")
            with dissolve
            cam "Oh uh, I invested a lot into Cryptocurrencies."
            show expression ("reunion21.webp")
            with dissolve
            p "Oh wow! Well good for you!"
            show expression ("reunion22.webp")
            with dissolve
            cam "Thanks."
        "Lên xe":
            " "

    stop ambient fadeout 2.0
    scene expression ("reunion23.webp")
    with fade
    cam "To answer your question from earlier, a family in Walton took me in after the fire."
    play ambient "audio/inCar.mp3" fadein 1.0
    show expression ("reunion24.webp")
    with dissolve
    cam "They weren't the greatest... They basically used me to do their chores all the time."
    show expression ("reunion25.webp")
    with dissolve
    p "That's too bad, I would have hoped you'd get a nice family."
    show expression ("reunion26.webp")
    with dissolve
    cam "Me too."
    cam "How have you been though? I hope you didn't have to keep jumping around to too many families after the fire?"
    show expression ("reunion27.webp")
    with dissolve
    p "No, the curse ran its course I think."
    p "When the fire happened and the first police car arrived, one of the police stations' CSI, [n], happened to be coming back from a crime scene with the Sheriff."
    p "She was the one who found me on the ground outside the building."
    p "I could barely speak, I was in total shock from what was happening... Yet somehow her presence was reassuring."
    show expression ("reunion28.webp")
    with dissolve
    p "She took care of me from the moment she found me and she gave me the best life I could have hoped for all things considered."
    show expression ("reunion29.webp")
    with dissolve
    cam "She sounds like a great woman."
    cam "How different things might have been if I made it out of there with you..."
    scene expression ("reunion30.webp")
    with dissolve
    p "I've wondered about that more times than I can remember."
    p "I'm just glad you made it out alive."
    show expression ("reunion31.webp")
    with dissolve
    p "Do you know how ridiculous it is to reunite with someone you thought was dead?"
    p "The only reason I'm still able to speak is that I still haven't fully processed it."
    show expression ("reunion32.webp")
    with dissolve
    cam "Don't worry about it, this is already going better than I thought it would."
    cam "I didn't know if I'd just blend in with all the other families you've had."
    show expression ("reunion33.webp")
    with dissolve
    p "You really think I'd forget you?"
    p "Your parents always joked that we'd get married one day because we were inseperable!"
    p "For a while I actually thought it would happen."
    scene expression ("reunion34.webp")
    with dissolve
    cam "Hahah yeah I remember that! I thought so too."
    cam "You grew up into a handsome man so that option isn't off the table."
    menu:
        "Cảm ơn bạn":
            scene expression ("reunion35.webp")
            p "Hahah thank you!"
            p "I guess we'll see."
        "Khen lại cô ấy":

            $ cam_love += 1

            show expression ("reunion37.webp")
            with dissolve
            p "That means a lot coming from a beautiful girl like you."
            show expression ("reunion36.webp")
            with dissolve
            cam "I see you're still as corny as ever."
            hide expression ("reunion36.webp")
            p "It's part of my charm."
            cam "Mhmm."


    p "(This traffic light is taking forever...)"
    show expression ("reunion38.webp")
    with dissolve
    cam "I don't know if you know, but I had a huge crush on you back then."
    show expression ("reunion39.webp")
    with dissolve
    p "Well you weren't exactly subtle about it."
    show expression ("reunion40.webp")
    with dissolve
    cam "Ý cậu là sao?"
    show expression ("reunion41.webp")
    with dissolve
    p "You were always hugging and kissing me, if that's not a dead giveaway, I don't know what is!"
    hide expression ("reunion41.webp")
    with dissolve
    cam "Surely I couldn't have been that bad?"
    show expression ("reunion41.webp")
    with dissolve
    p "Don't you remember the time you nearly squeezed the life out of me while saying you wanted to make babies with me one day?"
    scene expression ("reunion42.webp")
    with dissolve
    cam "Oh god I forgot about that..."
    show expression ("reunion43.webp")
    with dissolve
    cam "Well I don't accidentally kill people by squeezing them to death anymore if you were wondering."
    show expression ("reunion44.webp")
    with dissolve
    p "That's a relief!"
    p "I wouldn't want to become another notch in your belt."
    show expression ("reunion45.webp")
    with dissolve
    cam "Hahah yeah..."
    p "(Finally the light turned green!)"
    stop ambient fadeout 2.0

    play sound "audio/beep.wav"
    play music "audio/songs/chillHouse.mp3"
    scene expression ("camarrive.webp")
    with fade
    cam "We're here!"
    p "(This place is nice!)"
    p "(I shouldn't be surprised judging by her car, but still!)"
    show expression ("camarrive1.webp")
    with dissolve
    cam "You can take your shoes off."
    cam "Make yourself at home!"
    show expression ("camarrive2.webp")
    with dissolve
    p "Cảm ơn anh."
    hide expression ("camarrive2.webp")
    with dissolve
    cam "Do you want anything to drink?"
    cam "I have milk, juice and water."
    cam "Or if you want something that packs more of a punch, I also have a variety of alcoholic drinks."
    show expression ("camarrive2.webp")
    with dissolve
    p "As much as I'd love to, I have a project I need to work on later."
    p "I don't think drinking before would be a great idea."
    hide expression ("camarrive2.webp")
    with dissolve
    cam "Another time then."

    scene expression ("camtalk.webp")
    with fade
    p "This place is really nice! Do you live here alone?"
    show expression ("camtalk1.webp")
    with dissolve
    cam "Yes it's just me! I like the peace and quiet, but I have to admit it gets lonely sometimes."
    $ cambiflag = False
    menu:
        "Hỏi về tình trạng mối quan hệ của cô ấy":
            $ cambiflag = True
            hide expression ("camtalk1.webp")
            with dissolve
            p "I'm guessing your single then?"
            show expression ("camtalk2.webp")
            with dissolve
            cam "Yes I don't really date, I've tried but I never had a second date with anyone."
            show expression ("camtalk3.webp")
            with dissolve
            cam "Men suck nowadays anyways and I can't find any women I see any potential with."
            show expression ("camtalk4.webp")
            with dissolve
            p "(She kind of sounds like [m] right now.)"
            show expression ("camtalk5.webp")
            with dissolve
            p "Oh so you like women?"
            show expression ("camtalk6.webp")
            with dissolve
            cam "Oh right, I forgot that we know almost nothing about eachother anymore... Sorry if I gloss over things but yes, I'm bi."
            show expression ("camtalk7.webp")
            with dissolve
            p "Bi yourself? I noticed."
            $ cam_love += 1
            scene expression ("camtalk8.webp")
            with dissolve

            cam "*Sighs* At least I have you and your dumb jokes with me in Walton now."
            show expression ("camtalk9.webp")
            p "With a nice place like this, you bet I'll be hanging around here a lot! Nothing can split us up anymore."
            show expression ("camtalk10.webp")
            with dissolve
            cam "Well, a nice big housefire might to do the job but I'm not planning on reliving that."
            cam "I guess I'll allow you to be my little parasite for now."
            hide expression ("camtalk10.webp")
            with dissolve
            p "I'm at least 40%% sure that I'm more pleasant than a tapeworm."
            show expression ("camtalk11.webp")
            cam "What have I gotten myself into..."
        "Tránh chủ đề":
            show expression ("camtalk1.webp")
            with dissolve
            p "Tôi có thể tưởng tượng."

    " "
    scene expression ("camtalk12.webp")
    with dissolve
    cam "Since we have an entire decade to catch up on, why don't we take turns asking each other questions?"
    show expression ("camtalk13.webp")
    with dissolve
    p "I like that idea!"
    show expression ("camtalk14.webp")
    with dissolve
    cam "Great! You can start!"


label Camilla_Questions:

    menu:
        "Do you go to school?" if not camschool:
            $ camschool = True
            $ camtravel = True
            scene expression ("camtalk15.webp")
            with dissolve
            cam "I used to, but I dropped out a couple years ago."
            show expression ("camtalk16.webp")
            with dissolve
            p "That's too bad, I remember you were really good in school as a kid!"
            hide expression ("camtalk16.webp")
            with dissolve
            cam "I still am but I'm pretty much set for life with all the umm, well the crypto money."
            show expression ("camtalk17.webp")
            with dissolve
            cam "I left school and started traveling around the world instead of sitting around in Walton all the time."
            show expression ("camtalk18.webp")
            with dissolve
            p "Jeez, how much money did you make off of crypto if you're set for life?"
            show expression ("camtalk19.webp")
            with dissolve
            cam "Way too much..."
            show expression ("camtalk20.webp")
            with dissolve
            p "Hmmm..."
            p "Can you buy me a house?"
            scene expression ("camtalk21.webp")
            with dissolve
            cam "No."
            show expression ("camtalk22.webp")
            with dissolve
            p "A car?"
            hide expression ("camtalk22.webp")
            with dissolve
            cam "No."
            show expression ("camtalk22.webp")
            with dissolve
            p "A dog?"
            hide expression ("camtalk22.webp")
            with dissolve
            cam "No."
            show expression ("camtalk22.webp")
            with dissolve
            p "But what if I'm really poor?"
            hide expression ("camtalk22.webp")
            with dissolve
            cam "I missed the part where that's my problem."
            show expression ("camtalk22.webp")
            with dissolve
            p "..."
            cam "..."
            p "I see the Peter Parker quotes stuck around."
            show expression ("camtalk23.webp")
            with dissolve
            cam "They'll be sticking around for evermore."
            show expression ("camtalk17.webp")
            with dissolve
            cam "Seriously though, if ever you're really in need don't be shy, I can lend a hand."
            scene expression ("camtalk22.webp")
            with dissolve
            cam "But I won't be your sugar mommy."
            p "(At least for now.)"
            jump CamillaAsks
        "What places have you travelled to?" if camtravel and not camhastravelled:
            $ camhastravelled = True
            scene expression ("camtalk17.webp")
            with dissolve
            cam "I've been to every continent!"
            cam "My favourite countries were Italy, Canada, Japan and the Netherlands."
            show expression ("camtalk18.webp")
            with dissolve
            p "(She's done a lot in these past 10 years! I'm kind of jealous to be honest.)"
            p "How was Japan? I was supposed to go there with my sisters, well adoptive sisters but you know what I mean."
            p "We had planned it all out a few years ago but then the pandemic began, and we had to cancel the trip."
            show expression ("camtalk24.webp")
            with dissolve
            cam "That almost happened to me with my trip to Mexico, but owning a private jet and having connections came in handy."
            show expression ("camtalk25.webp")
            with dissolve
            p "You have \"connections\" and a private jet? Well at least I know who to talk to if I ever need to hide a body, hahah."
            hide expression ("camtalk25.webp")
            with dissolve
            cam "Hahah of course! I've made so many bodies disappear, it'll be a piece of cake!"
            p "(She's fun to talk to! She goes along with my jokes like the good old days.)"
            p "(I'm glad not too much has changed!)"
            scene expression ("camtalk17.webp")
            with dissolve
            cam "But getting back to the question, Japan was incredible!"
            cam "The food is amazing and the people are so nice."
            cam "There's also plenty of cool anime merchandise if you want some."
            cam "If I see you haven't become a total tool in the last 10 years, I'll probably take you there myself one day!"
            show expression ("camtalk18.webp")
            with dissolve
            p "If you do that, I'm going to have no choice but to kiss you."
            p "It would be a dream come true!"
            if cam_love == 3:

                show expression ("camtalk26.webp")
                with dissolve
                cam "Good to know."
            else:
                hide expression ("camtalk18.webp")
                with dissolve
                cam "We'll see when the time comes."
                jump CamillaAsks
        "Ask about the family she lived with after the fire." if not camfamily:
            $ camfamily = True
            scene expression ("camtalk27.webp")
            with dissolve
            p "You told me the family you lived with in Walton wasn't the greatest, what happened exactly? What were they like?"
            show expression ("camtalk28.webp")
            with dissolve
            cam "I don't like to talk about that much because it brings back a lot of bad memories."
            cam "I'll try to give you a general idea though."
            hide expression ("camtalk28.webp")
            with dissolve
            p "Don't worry, I don't want to make you uncomfortable."
            show expression ("camtalk29.webp")
            with dissolve
            cam "Cảm ơn anh."
            show expression ("camtalk30.webp")
            with dissolve
            cam "Long story short, from the moment they picked me up at the orphanage they treated me terribly."
            cam "My parents had their faults... But at least they treated me well."
            cam "These people on the other hand were abusive and always forced me to do all the hard work around the house under threat of physical punishment."
            cam "I think it's clear from here why I don't like to talk about them."
            scene expression ("camtalk27.webp")
            with dissolve
            p "I'm sorry you went through that [cam], I really wish [n] had found you with me."
            show expression ("camtalk29.webp")
            with dissolve
            cam "It's alright, I'm on bad terms with them but at least I managed to get out."
            show expression ("camtalk18.webp")
            with dissolve
            p "I'm happy you're in a better place now, you deserve it."
            show expression ("camtalk17.webp")
            with dissolve
            cam "Cảm ơn anh."
            jump CamillaAsks

        "How did you handle everything that has happened?" if camfamily and camschool and camhastravelled:
            scene expression ("camtalk31.webp")
            with dissolve
            cam "To be honest, for a long time I couldn't handle it."
            cam "I lost everything in that fire, you, my parents, my childhood..."
            show expression ("camtalk32.webp")
            with dissolve
            cam "I became a pretty troublesome teen as you might have imagined."
            show expression ("camtalk33.webp")
            with dissolve
            p "After everything you lived through, I don't think anyone would blame you."
            show expression ("camtalk34.webp")
            with dissolve
            cam "Yeah... Well I do blame myself for part of it, I'm not proud of who I used to be."
            cam "I could and should have handled things better but instead I was just a rage filled teen and was easily manipulated into doing things I never should have done."
            cam "Things got better in the last few years, though."
            cam "I wised up and managed to find new meaning in my life."
            cam "I've been trying to make up for my past ever since."
            jump CamillaLastQuestion


label CamillaAsks:


    if not panime:
        $ panime = True
        scene expression ("camtalk47.webp")
        with dissolve
        " "
        show expression ("camtalk46.webp")
        with dissolve
        cam "This might be a dumb question but I'm curious."
        hide expression ("camtalk46.webp")
        with dissolve
        p "Cứ hỏi đi."
        show expression ("camtalk46.webp")
        with dissolve
        cam "Do you still like anime?"
        cam "I remember you being obssessed with it when we were little."
        hide expression ("camtalk46.webp")
        with dissolve
        p "Haha well sort of."
        p "I don't have as much time as I used to but I still watch some every now and then."
        show expression ("camtalk46.webp")
        with dissolve
        cam "Oh yeah? I actually started watching anime recently and I finally understand why you loved it so much."
        show expression ("camtalk48.webp")
        with dissolve
        hide expression ("camtalk46.webp")

        cam "There's some incredible stories in anime... And some of the girls are pretty hot, let's be honest."
        show expression ("camtalk49.webp")
        with dissolve
        p "So the great [cam] fell for the charms of anime titties."
        hide expression ("camtalk49.webp")
        with dissolve
        cam "If you tell anyone I'll kill you."
        show expression ("camtalk49.webp")
        with dissolve
        p "I'll keep that in mind."
        jump Camilla_Questions

    if not pfamily:
        $ pfamily = True
        scene expression ("camtalk17.webp")
        with dissolve
        cam "You mentioned that [n] found you at the fire and adopted you, I was wondering what kind of people she and her kids are?"
        show expression ("camtalk18.webp")
        with dissolve
        p "They're amazing, I'm lucky [n] was there when it happened."
        p "After the fire, I was raised by her with her 3 daughters, [m], [e] and [j]."
        p "[m] is the oldest sister, she seems a little cold when you don't know her but she's just very guarded."
        p "She's very protective of her family and I'm pretty sure she'd do anything for us."
        show expression ("camtalk50.webp")
        with dissolve
        cam "Anything, huh?"
        if Melanie_path:
            show expression ("camtalk51.webp")
            with dissolve
            p "Uh pretty much *Nervous laughter*"

            show expression ("camtalk52.webp")
            with dissolve
            cam "She sounds fun."
            scene expression ("camtalk17.webp")
            with dissolve
            cam "What about the others?"
        else:
            show expression ("camtalk51.webp")
            with dissolve
            p "Well not anything, but almost anything."
            show expression ("camtalk52.webp")
            with dissolve
            cam "Maybe if you had played your cards right."
            hide expression ("camtalk51.webp")
            with dissolve
            p "Oh god, I know what your thinking and [m] would never."

            show expression ("camtalk52.webp")
            with dissolve
            cam "Mhmm of course not."
            scene expression ("camtalk17.webp")
            with dissolve
            cam "What about the others?"
        show expression ("camtalk18.webp")
        with dissolve
        p "[e] is our age, she's cute and really nice, I'm sure you'd love her!"
        p "I got along with her pretty quickly when I moved in with them because she was so similar to you as a child."
        p "She felt familiar and it was comforting after what happened."
        p "I got to know her better over the years though and she's stuck by me through thick and thin."
        hide expression ("camtalk18.webp")
        with dissolve
        cam "Sounds like I have some competition."
        show expression ("camtalk18.webp")
        with dissolve
        p "*Shrugs* If you want to see it that way, I'm sure she'd love to meet you though."
        hide expression ("camtalk18.webp")
        with dissolve
        cam "Definitely! I'd love to get to know your family sometime!"
        cam "How about the last girl? [j] was it?"
        show expression ("camtalk18.webp")
        with dissolve
        p "[j] is the youngest of the sisters, she always wanted to please me when we were little, I think she was jealous that I was so close with [e]."
        p "She's adorable though! She's the type of girl who can get along with anyone and everyone seems to love her."
        p "She exudes a particular charm and innocence, I'd be lying if I said I didn't feel slightly over-protective of her."
        p "It made her an easy target for bullying from girls who were jealous of her in Oakbrooke, unfortunately."
        hide expression ("camtalk18.webp")
        with dissolve
        cam "She sounds like an interesting girl, and I'm curious about this charm of hers."
        show expression ("camtalk18.webp")
        with dissolve
        p "You can see for yourself soon."
        hide expression ("camtalk18.webp")
        with dissolve
        cam "Do you think I could meet them tonight?"
        if Natalie_path:
            show expression ("camtalk18.webp")
            with dissolve
            p "Tonight I'm taking [n] out on a kind of date."
            p "She's been feeling lonely recently so I want to help with that if I can."
            p "She deserves to have some fun and it's the least I can do after everything she's done for me."
            p "So tonight won't work, how about tomorrow?"
            hide expression ("camtalk18.webp")
            with dissolve
            cam "Tomorrow is fine, that's very sweet of you though, I hope you have fun."
            show expression ("camtalk18.webp")
            with dissolve
            p "Thank you, I'll let the girls know about tomorrow then!"
        else:
            show expression ("camtalk18.webp")
            with dissolve
            p "I don't think we'd have enough time tonight with the project I have to do and it's a little last minute."
            p "Would tomorrow be good for you?"
            hide expression ("camtalk18.webp")
            with dissolve
            cam "Yeah no problem, tommorrow is fine!"
        jump Camilla_Questions

    if not psingle:
        " "
        scene expression ("camtalk53.webp")
        with dissolve
        cam "We joked about the marriage thing earlier but I was curious since I missed your teenage years, have you ever had a girlfriend?"
        show expression ("camtalk54.webp")
        with dissolve
        p "Not really, for a while I had a fear of losing those close to me, so I didn't go out of my way to get a girlfriend."
        hide expression ("camtalk54.webp")
        with dissolve
        cam "Hmm a virgin? Interesting..."
        if renpy.seen_label("Aria_couch_sex"):
            show expression ("camtalk54.webp")
            with dissolve
            p "Well I wouldn't say that..."
            hide expression ("camtalk54.webp")
            with dissolve
            cam "I see"
            cam "You've had your fun, I won't judge you for it."
            cam "I personally haven't but it's fine."
        else:

            show expression ("camtalk54.webp")
            with dissolve
            p "Uhh yes..."
            hide expression ("camtalk54.webp")
            with dissolve
            cam "There's no shame in that, I am too."
        show expression ("camtalk54.webp")
        with dissolve
        p "For real?"
        hide expression ("camtalk54.webp")
        with dissolve
        cam "I know what you're thinking \"But you're beautiful! How are you still a virgin\"."
        cam "I just haven't found anyone I want to give that part of myself to yet."
        show expression ("camtalk54.webp")
        with dissolve
        p "That's a good enough reason, you shouldn't feel pressured to do it."
        p "(This is kind of awkward, I don't know her too well yet... Well at least not anymore... I should probably change the subject.)"
        jump Camilla_Questions




label CamillaLastQuestion:
    scene expression ("camtalk35.webp")
    with dissolve
    cam "How about you? How did you deal with it?"
    show expression ("camtalk36.webp")
    with dissolve
    p "Well it wasn't easy but the girls helped a lot."
    p "At first, when the fire had just happened, I had mentally regressed a lot."
    p "Psychiatrists said it was a common coping mechanism people had after trauma, but for a while I struggled to speak and developed child-like habits."
    p "The fire had been the last straw for me, I could still think clearly but at times I just couldn't speak."
    p "I felt like a prisoner within my own body."
    hide expression ("camtalk36.webp")
    with dissolve
    cam "That's the first time I heard about something like that, I'm sorry."
    show expression ("camtalk36.webp")
    with dissolve
    p "It's alright, after a year things began to get a lot better."
    p "Since then I've had it relatively easy, I've been lucky."
    show expression ("camtalk37.webp")
    with dissolve
    cam "That's nice to hear, you deserve some peace after everything that happened."
    scene expression ("camtalk38.webp")
    with dissolve
    " "
    show expression ("camtalk39.webp")
    with dissolve
    cam "Do you still go off to [p]land like before?"
    show expression ("camtalk40.webp")
    with dissolve
    p "Not really, that was probably just another coping mechanism I developed."
    hide expression ("camtalk40.webp")
    with dissolve
    cam "That's too bad, you used to love it when you went up there"
    cam "You'd always come see me all excited about how you played with some nice women."
    show expression ("camtalk40.webp")
    with dissolve
    p "It sounds kind of weird when you say it that way... I had forgotten about that part though..."
    p "(Women in another world? It couldn't be...)"
    hide expression ("camtalk40.webp")
    with dissolve
    cam "I'm not surprised, you had a lot going on back then."
    show expression ("camtalk41.webp")
    with dissolve
    p "I guess so..."
    show expression ("camtalk42.webp")
    p "(I almost forgot about that tattoo, it's a little hard to see though...)"
    show expression ("camtalk43.webp")

    " "
    show expression ("camtalk44.webp")
    with dissolve
    cam "Oh, right! You interrupted me when I was talking about my tattoos earlier!"
    show expression ("camtalk45.webp")
    with dissolve
    p "Yeah, that one's a little hard to see though."

    if cam_love > 1:
        jump Camilla_Tattoo
    else:
        $ Camilla_path = False
        scene expression ("camtalk24.webp")
        with dissolve
        cam "You'll see one day if we go to the beach or something."
        show expression ("camtalk17.webp")
        with dissolve
        cam "We should probably get going though, don't you have a project to work on?"
        show expression ("camtalk19.webp")
        with dissolve
        p "Oh right."
        hide expression ("camtalk19.webp")
        with dissolve
        cam "Come on, I'll drive you there."
        show expression ("camtalk19.webp")
        with dissolve
        p "Thanks!"
        stop music fadeout 2.0
        jump Chloe_Project

label Chloe_Project:
    scene expression ("black.webp")
    with fade
    play ambient "audio/inCar.mp3" fadein 2.0
    if renpy.seen_label("Camilla_Tattoo"):
        show expression ("camdrive2.webp")
        with dissolve
        cam "Aaaand we're here."
        show expression ("camdrive3.webp")
        with dissolve
        p "Thanks for the ride [cam]."
        hide expression ("camdrive3.webp")
        with dissolve
        cam "No problem."
        show expression ("camdrive4.webp")
        with dissolve
        p "I think you missed a spot by the way."
        show expression ("camdrive5.webp")
        with dissolve
        " "
        play sound "audio/lickFinger.mp3"
        show expression ("camdrive6.webp")
        with dissolve
        " "
        scene expression ("camdrive.webp")
        with dissolve
        cam "So we'll see each other tomorrow?"
        show expression ("camdrive1.webp")
        with dissolve
        p "..."
        p "Of course! Come by the house around 6."
    else:

        scene expression ("camdrive.webp")
        with fade
        cam "Aaaand we're here."
        show expression ("camdrive1.webp")
        with dissolve
        p "Thanks for the ride [cam]."
        hide expression ("camdrive1.webp")
        with dissolve
        cam "No problem."
        scene expression ("camdrive.webp")
        with dissolve
        cam "So we'll see each other tomorrow?"
        show expression ("camdrive1.webp")
        with dissolve
        p "Of course! Come by the house around 6."

    hide expression ("camdrive1.webp")
    with dissolve
    cam "Will do."
    cam "Good luck on your project."
    show expression ("camdrive1.webp")
    with dissolve
    p "Cảm ơn anh!"
    stop ambient fadeout 3.0
    scene expression ("chp.webp")
    with fade
    play ambient "audio/streets.mp3" fadein 3.0

    " "
    show expression ("chp1.webp")
    with dissolve
    show expression ("chp2.webp")
    with dissolve
    show expression ("chp3.webp")
    with dissolve
    c "Right on time [p]."
    show chp4 with d5
    c "After you left class like that, I didn't think you'd show up..."
    show expression ("chp5.webp")
    with dissolve
    p "Something important came up so I had to leave, but I made plans with you for tonight."
    p "I wasn't gonna leave you hanging."
    show expression ("chp6.webp")
    with dissolve
    hide expression ("chp5.webp")
    c "..."
    hide expression ("chp6.webp")
    with dissolve
    c "Cảm ơn [p]."
    c "We should go in and get started."
    c "We can probably get the project done by tonight if we work hard enough."
    show expression ("chp5.webp")
    with dissolve
    p "Lead the way."
    stop ambient fadeout 3.0

    play sound "audio/door.mp3"
    scene expression ("chp7.webp")
    with fade
    play music "audio/songs/chill_indie.mp3" fadein 1.0
    p "(This is much nicer than I had expected.)"
    p "Your apartment is surprisingly nice [c]! To be honest I wasn't expecting much because you're still a student."
    show expression ("chp8.webp")
    with dissolve
    c "I got a sizable inheritance from my father, he actually owned this building so I pretty much live here for free."
    c "I've been putting all the rent money into investments or renovations and I'm trying to live off of my salary from working at the library."
    show expression ("chp9.webp")
    with dissolve
    hide expression ("chp8.webp")
    c "I guess you could say I'm living pretty comfortably..."
    hide expression ("chp9.webp")
    with dissolve
    p "(Her dad really is dead then, it's not just a rumour...)"
    p "(But how exactly?)"
    p "(She's surprisingly good with her money for a girl her age though.)"
    p "(And she seems more talkative today too, maybe asking her to do the project was a good idea after all.)"
    p "I should probably have done the same with my inheritance money, at least I haven't touched it yet so it's never too late."
    show expression ("chp8.webp")
    with dissolve
    c "Inheritance? Does that mean..?"
    hide expression ("chp8.webp")
    with dissolve
    p "Yeah... It's a long story."
    show expression ("chp8.webp")
    with dissolve
    c "I'm sorry."
    hide expression ("chp8.webp")
    with dissolve
    c "..."
    show expression ("chp8.webp")
    with dissolve
    c "Let's start working on the project now, we can talk after."
    hide expression ("chp8.webp")
    with dissolve
    p "Nghe ổn với em."
    scene expression ("black.webp")
    with fade
    "2 hours later."
    show expression ("chp10.webp")
    with dissolve
    play sound "audio/typing.mp3"
    c "Seems like we've got all the information and the main arguments down."
    show expression ("chp11.webp")
    with dissolve
    c "All that's left is formatting and the finishing touches, I don't mind doing that part later on my own."
    show expression ("chp12.webp")
    with dissolve
    p "Are you sure?"
    show expression ("chp13.webp")
    with dissolve
    c "I'm used to doing these alone, I've gotten pretty fast over the years."
    c "Besides, I appreciate that you offered to do the project with me."
    show expression ("chp14.webp")
    with dissolve
    hide expression ("chp13.webp")
    c "Most people don't even want to look me in the eyes..."
    hide expression ("chp14.webp")
    with dissolve
    p "Good thing I'm not most people, I'd have missed out on meeting a nice girl."
    show expression ("chp15.webp")
    with dissolve
    c "Hmph."

    scene expression ("chp16.webp")
    with dissolve
    play sound "audio/laptop.mp3"
    c "About what you said earlier..."
    show expression ("chp17.webp")
    with dissolve
    p "My inheritance?"
    hide expression ("chp17.webp")
    with dissolve
    c "Yeah, what's that about?"
    show expression ("chp17.webp")
    with dissolve
    p "Well..."

label Chloe_Flashback:

    p "Both of my parents were killed when I was 4."
    p "And for the 7 years that followed, every other family I lived with died as well."
    show expression ("chp18.webp")
    with dissolve
    c "I'm sorry [p]..."
    c "I've lost a few people too, how did you deal with losing everyone like that..."
    hide expression ("chp18.webp")
    with dissolve
    p "I couldn't deal with it for a long time."
    p "For a while I became nonverbal but with enough care and love, my current family saved me."
    p "Funny enough, I didn't actually lose everyone like I thought!"
    show expression ("chp19.webp")
    with dissolve
    c "Ý cậu là sao?"
    hide expression ("chp19.webp")
    with dissolve
    p "The last family I lived with before my current one died in a house fire."
    p "But apparently their daughter, who was my best friend at the time, survived and was living here in Walton."
    stop music fadeout 1.0
    p "She found me somehow and came to reunite with me at school today, that's why I left suddenly."
    play music "audio/songs/persistentShadow.mp3" fadein 2.0
    show expression ("chp20.webp")
    with dissolve
    c "That's great, I'm happy for you..."
    scene expression ("chp21.webp")
    with dissolve
    c "*Heavy and shaky breathing*"

    p "(She looks sad, what's going on?)"
    p "I'm sorry [c], did I say something wrong?"
    show expression ("chp22.webp")
    with dissolve
    c "No you're fine..."
    show expression ("chp23.webp")
    with dissolve
    " "

    show expression ("chp24.webp")
    with dissolve
    p "Woah, what's go-"

    play sound "audio/fireBurst.mp3"
    scene expression ("chp27.webp")
    with flash
    "Woman" "If we can summon one of the Norns, we'll be able to change destiny and this stupid disease won't kill me!"
    show expression ("chp28.webp")
    with dissolve
    "Man" "Do you realize how dangerous this could be?! We don't know if it'll even work!"
    "Man" "*Voice quivering* I know you're scared but the disease is terminal Beth! I'm sorry but it's time you accepted it!"
    show expression ("chp29.webp")
    with dissolve
    "Beth" "I don't care if it's risky, Eric! I'll do anything to see our little girl grow up!"

    scene expression ("dagonsum.webp")
    with flash
    play ambient "audio/strongWind.mp3" fadeout 2.0
    c "Má ơi!"
    show expression ("dagonsum1.webp")
    with dissolve
    "Eric" "Is there any way to stop this?!"
    show expression ("dagonsum2.webp")
    with dissolve
    "Beth" "AHHHHH!!!"
    "Beth" "SOMETHINGS WRONG!"
    "Eric" "Get back [c]! Hide behind that log!"
    show expression ("dagonsum3.webp")
    with fade
    "Entity" "With this... My slumber ends..."
    play sound "audio/darkBurst.mp3"
    "Beth" "AHHHHHHHHHH!!!!"
    show expression ("dagonsum4.webp")
    with flash

    " "
    scene expression ("dagonsum5.webp")
    with dissolve

    "Entity" "*Deep breath in*"
    show expression ("dagonsum6.webp")
    with dissolve
    play sound "audio/inhaleExhaleF.mp3"
    "Entity" "*Exhale*"
    show expression ("dagonsum7.webp")
    with dissolve
    "Entity" "How I missed the smell of this world!"
    scene expression ("dagonsum8.webp")
    with dissolve
    "Eric" "What did you do to my wife?!"
    show expression ("dagonsum9.webp")
    with dissolve
    "Entity" "This vessel?"
    "Entity" "Oh I'm afraid she's no longer yours."
    show expression ("dagonsum10.webp")
    with flash
    play sound "audio/magicCast1.mp3"
    "Eric" "AHHHHH!"
    "Eric" "*Gurgling noises*"
    "Entity" "And your soul either..."
    show expression ("dagonsum11.webp")
    with flash
    show expression ("dagonsum12.webp")
    with dissolve
    "Entity" "I have plans for you, my pawn."
    stop ambient fadeout 2.0

    p "(What the fuck did I just see...?)"
    scene expression ("black.webp")
    with flash
    stop music fadeout 3.0
    c "[p]?"
    p "(Was that...)"
    c "[p]!"
    p "(Her past?!)"
    play music "audio/songs/fayInMist.mp3"
    c "[p] wake up!"

    show expression ("chp25.webp")
    with dissolve
    c "Are you ok?"
    show expression ("chp26.webp")
    with dissolve
    p "What just happened..?"
    c "..."
    p "Do you know what just happened?"
    c "..."
    p "(Has this happened to her before? She looks like she knows something...)"
    p "[c]"
    hide expression ("chp26.webp")
    with dissolve
    c "You saw it didn't you..."
    show expression ("chp26.webp")
    with dissolve
    p "Saw what?"
    hide expression ("chp26.webp")
    with dissolve
    c "My past you idiot!"
    show expression ("chp26.webp")
    with dissolve
    p "(So that's really what it was... What has she been through...)"
    p "I'm sorry, I wasn't trying but it just overtook me."
    hide expression ("chp26.webp")
    with dissolve
    c "I know you weren't trying..."
    c "Please just go home, I need some space."
    c "We'll talk about this another day..."
    show expression ("chp26.webp")
    with dissolve
    p "Are you ok?"
    hide expression ("chp26.webp")
    with dissolve
    c "Just go!"
    show expression ("chp26.webp")
    with dissolve
    p "I'm sorry [c]..."

    play sound "audio/door.mp3"
    play ambient "audio/streets.mp3" fadein 1.0
    scene expression ("chp.webp")
    with fade
    $ chloeApartment = True
    p "(What did I just see...)"
    p "(Her parents were trying to summon the Norns, but how did they know they were real..?)"
    p "(Was that sword in the ground an object of power?)"
    p "(How did they get that and what the fuck happened to her mom?)"
    p "(The symbol on her forehead seemed familiar though, where have I seen it...)"
    stop music fadeout 3.0
    stop ambient fadeout 4.0
    if Natalie_path:

        p "(I should run back home... It might be good to clear my thoughts before I go out with [n] tonight...)"
        p "(If I stop time, not that I really need to now that I run as fast as a car...)"
        p "(I should be able to get home and get ready for our... Date?)"
        p "(Am I going on a date with [n]? Nah that's not it, I'm just taking her out to have a good time!)"
        p "(Just me and her...)"
        p "(Holy shit it is a date!)"
        jump predate
    else:
        p "(I should run back home... It might be good to clear my thoughts.)"
        jump Project_Done



label Project_Done:

    scene expression ("black.webp")
    with fade
    "One quick run later"
    play sound "audio/door.mp3"
    show expression ("ndate.webp")
    with dissolve
    play music "audio/songs/noOneKnows.mp3" fadein 2.0
    p "(What's going on?)"
    p "(Why is [n] all dressed up? Does she have a date planned?)"
    show expression ("ndate1.webp")
    with dissolve
    n "Hey [p], are you busy tonight?"
    show expression ("ndate3.webp")
    with dissolve
    p "No not really, why?"
    show expression ("ndate4.webp")
    with dissolve
    n "Perfect, you're coming with me to the museum!"
    hide expression ("ndate4.webp")
    with dissolve
    p "(Ahh yes, the museum she kept talking about before we came to Walton...)"
    p "The museum, really?"
    show expression ("ndate4.webp")
    with dissolve
    n "Come on, it'll be fun!"
    hide expression ("ndate4.webp")
    with dissolve
    p "*Sighs* Fine."
    show expression ("ndate7.webp")
    with dissolve
    e "Why are you all dressed up mom?"
    show expression ("ndate8.webp")
    with dissolve
    j "Did you finally meet someone?!"
    show expression ("ndate9.webp")
    with dissolve
    n "I'm going out with [p] tonight!"
    scene expression ("ndate10.webp")
    with dissolve
    e "Whaaat!" (multiple=2)
    j "Whaaat!" (multiple=2)
    show expression ("ndate11.webp")
    with dissolve
    m "Like a date?"
    show expression ("ndate12.webp")
    with dissolve
    n "No no, nothing like that!"
    show expression ("ndate10.webp")
    with dissolve
    e "Thank god..." (multiple=2)
    j "I thought he was gonna be our daddy..." (multiple=2)
    show expression ("ndate13.webp")
    with dissolve
    m "What did you guys say?"
    hide expression ("ndate13.webp")
    with dissolve
    e "Gì cơ?" (multiple=2)
    j "Nothing!" (multiple=2)
    scene expression ("ndate14.webp")
    with dissolve
    e "I have to go back to my homework!"

    play sound "audio/pop.mp3"
    show expression ("ndate15.webp")
    with flash
    j "I... I have to call [a] to see how she's feeling!"


    play sound "audio/pop.mp3"
    show expression ("ndate16.webp")
    with flash
    p "(Hold on, were they both jealous?)"
    show expression ("ndate17.webp")
    with dissolve
    m "Go get ready before they start fighting over you."
    p "*Sighs*"
    scene expression ("black.webp")
    with fade
    "Getting ready"
    p "I'm ready!"
    n "You look good sweetie!"
    p "Cảm ơn anh."
    n "Let's go quick! I can't wait to get there!"
    stop music fadeout 3.0


    show ndate18 with fade
    play ambient "audio/museumAmbience.mp3" fadein 2.0
    n "Wow it's just as beautiful as the pictures!"
    p "(And a little empty...)"
    p "(Although it is the middle of the week I guess.)"
    show ndate19 with d3
    p "I'm curious, what's so special about this museum that made you want to visit it so bad?"
    show ndate20 with d5
    n "Come on! I'll show you!"
    show ndate21 with d3
    n "This huge statue is the Winged Victory of Samothrace!"
    n "Not the original of course but that's not what matters! In and of itself, it's a brilliantly made copy of it!"
    n "It's a statue of the Greek goddess Nike, the goddess of victory."
    p "(Nike... I wonder if she actually exists?)"
    show ndate22 with d3
    n "The statue isn't why I wanted to visit though, look at this!"
    show ndate23 with d5
    p "A sandal?"
    hide ndate23 with d5
    n "A golden sandal!"
    show ndate23 with d5
    p "..."
    p "(Girls and their shoes...)"
    hide ndate23 with d5
    n "This shoe was dug up in Greece in perfect shape! But they Carbon dated it to 3500 years ago!"
    n "500 years before goldsmithing was even invented!"
    n "Some people say they were the sandals worn by Nike herself, the ones in the legends."
    show ndate23 with d5
    p "Oh that makes more sense, I thought you were just obssessing over some shiny sandals!"
    p "That is kind of cool I have to admit!"
    hide ndate23 with d5
    n "See! Museums can be cool too!"
    p "(Could this be an object of power then?)"
    p "(If Nike herself really wore these sandals...)"
    scene ndate24 with d3
    p "(It's worth a shot, I've got nothing to lose!)"

    play sound "audio/tick.mp3"
    stop ambient
    show ndate25
    hide ndate25 with dis
    p "Stop."
    p "Nothing?"

    show ndate26 with flash
    p "Oh crap!"
    show ndate27 with flash
    show ndate28 with flash
    show ndate29 with flash
    scene ndate24 with flash
    $ nikeSandal = True
    p "..."
    p "(I'm still conscious?)"
    p "(Where are the Norns?)"
    v "There's no use in being summoned every time you find an object of power you idiot."
    v "...Good job finding Nike's sandal, kid."
    v "I'll never understand why she was so obssessed with her sandals, but it served its purpose."
    p "Wait so what power did I get?"
    "..."
    p "Hello?"
    "..."
    p "(Damn she's gone already...)"
    p "([s] was so nice, why is [v] such a bitch?)"
    show ndate30 with flash

    v "I heard that!"
    p "I'm sorry!"
    show ndate31 with d3
    p "(I guess I'll figure it out eventually...)"
    show ndate32
    hide ndate32 with dis
    p "On."
    scene ndate22 with d5
    n "Let's go check the paintings!"
    show ndate33 with d3
    n "Look at this one! So much effort clearly went into this!"
    p "Definitely."
    p "(It's also kind of creepy.)"
    show ndate34 with d3
    n "Ah yes, the classic move of putting bushes and trees everywhere to hide the fact that a location is empty!"
    p "Gì cơ?"
    show ndate35 with d3
    p "This one is pretty nice actually!"
    n "I agree, it feels very peaceful!"
    show ndate33 with d3
    n "Look at this one! So much effort clearly went into this!"
    p "Definitely."
    p "(It's also kind of creepy.)"
    show ndate34 with d3
    n "Ah yes, the classic move of putting bushes and trees everywhere to hide the fact that a location is empty!"
    p "Gì cơ?"
    show ndate35 with d3
    p "This one is pretty nice actually!"
    n "I agree, it feels very peaceful!"

    show ndate36 with d3
    n "Thanks for coming sweetie, I had a lot of fun!"
    n "It's always nice spending time with you!"
    show ndate37 with d5
    p "I had fun too, we should do something together again some time soon!"
    hide ndate37 with d5
    n "We should go to the bar across the street!"
    n "It's still pretty early!"
    show ndate37 with d5
    p "Sure, why not?"
    show ndate47 with fade
    n "I wanted to talk to you about what happened at school today, I completely forgot to ask you because I was too excited though..."
    n "Why were you excused from class exactly?"
    show ndate48 with d5
    p "(I'm honestly surprised she forgot to ask about that.)"
    p "(She must have been way more excited than I expected.)"
    p "Well it's a long story..."
    hide ndate48 with d5
    p "Someone came to visit me at school today."
    show ndate48 with d5
    n "The girls told me that much, but who was it?"
    show ndate53 with d5
    p "[cam]"
    show ndate54 with d5
    n "[cam]?"
    show ndate55 with d5
    n "Wait... the [cam]!?"
    show ndate56 with d5
    p "Yep"
    hide ndate56 with d5
    n "But she's dead! How is this possible?"
    show ndate56 with d5
    p "I thought the same thing but I can guarantee it's her."
    p "She's the same yet a little different from before..."
    scene ndate57 with d5
    n "Sweetie... I saw the police reports from the incident..."
    n "[cam] didn't make it out of the house..."
    show ndate58 with d5
    p "Ý cậu là sao?"
    hide ndate58 with d5
    n "You probably don't remember this because you were in quite a state when this was going on..."
    n "But I had looked into adopting her if she was still alive, I couldn't adopt you and just leave her to fend for herself."
    n "She had lost everything, I didn't want to take you away from her too..."
    n "And seeing how you weren't able to speak, I thought maybe her presence would help."
    n "But in the hospital... they hadn't received any more patients from the fire."
    n "The remains of 3 people were found at the fire, they were unrecognizable, mostly ash and bone remnants. One of them was in what was left of [cam]'s room, the other 2 were in her parents' room."
    show ndate58 with d5
    p "(3 people? How is that possible if [cam] survived?)"
    p "But I saw her with my own eyes..."
    p "[cam] survived the fire and was adopted by a family in Walton, she's been here all along..."
    n "..."
    hide ndate58 with d5
    n "Something's strange about all this."
    scene ndate59 with d5
    n "I'm happy you guys were able to reconnect though, how did it go?"
    show ndate60 with d5
    p "It was great! It's weird though, we've been apart for so long and yet talking to her still felt natural, as if we were never really apart."
    hide ndate60 with d5
    n "I'm not surprised, you guys seem to have been very close back then."
    show ndate60 with d5
    p "I wanted to ask you though, do you mind of [cam] comes over to meet you guys tomorrow?"
    hide ndate60 with d5
    n "I'd like to meet her too!"
    show ndate60 with d5
    p "Perfect!"
    hide ndate60 with d5
    n "Well it's getting late, we should head back now."
    n "Let me finish up my wine real quick and we'll get going."
    jump SleepAlone
label DreamFlashback:
    scene black with fade
    cam "Come [p]! Let's go to the park!"
    play sound "audio/songs/dream.mp3"
    show camflash2 with fade
    p "Right now? But I wanted to watch Spongebob!"
    show camflash3 with d5
    cam "Come on..."
    show camflash4 with d5
    cam "Will you come if I give you a kiss?"
    show camflash5 with d5
    cd "[cam] relax, you can kiss each other all you want when you're adults."
    show camflash6 with d5
    cm "*Giggling* Vinny they're just kids, let them have fun."
    cm "Anyways at this rate they'll probably get married *Giggling*."
    scene camflash1 with d5
    cam "Yes! Can we [p]?"
    show camflash2 with d5
    p "Stop embarrassing me [cam]..."
    hide camflash2 with d5
    cam "Hahahah"

    show camflash7 with d5
    cm "*Whispering* I knew they'd hit it off."
    show camflash8 with d5
    cd "*Whispering* I didn't think it would work this well..."
    show camflash9 with d5
    cd "I really hope this doesn't backfire though."
    scene black with flash
    stop music fadeout 2.0

label WakeUp:
    if Nblown:
        show nbed46 with fade
        p "..."
        p "(Wait where am I?)"
        p "(Oh right... Well, looks like she's up already.)"
        p "(I better get up before the girls realize where I slept!)"
    else:
        scene morning with fade
        p "..."
        show morningb with d5
        p "(It's always nice waking up to sunshine.)"
        p "(I should probably get up and start my day.)"
    play sound "audio/door.mp3"
    play music "audio/songs/chill_indie.mp3" fadein 2.0
    scene dmorn1 with fade
    m "Oh look everyone, our new stepdad is up!"
    show dmorn2 with d5
    p "Gì cơ?"
    hide dmorn2 with d5
    m "Had fun on your little date?"
    show dmorn2 with d5
    p "I was just spending time with her, nothing more."
    m "Mhmm."
    hide dmorn2 with d5
    m "Mom told us everything."
    show dmorn2 with d5
    p "Gì cơ?"
    show dmorn3 with d5
    e "Stop making everything weird [m]!"
    show dmorn4 with d5
    e "Mom told us who your visitor was."
    show dmorn5 with d5
    j "I'm sorry we forgot to ask last night, we were too distracted by your umm, date..?"
    show dmorn6 with d5
    p "Like I said, not a date. But don't worry about it, it's alright."
    show dmorn7 with d5
    e "Mom had already told us a bit about the story of how she found you. And how [cam]'s name was the first word you ever said to her."
    e "And the last word for a while..."
    scene dmorn8 with d5
    e "I'm happy you guys reconnected though, and I'm happy I'll get to meet her tonight!"
    show dmorn9 with d5
    j "Me too! I bet she's really cool!"
    show dmorn10 with d5
    p "She's awesome! We used to be really close as kids."
    p "I still can't quite believe she actually made it out somehow."
    show dmorn11 with d5
    m "Let me guess, dark hair? Funky eyes?"
    hide dmorn11 with d5
    p "How'd you know?"

    show dmorn12 with d5
    " "
    show dmorn13 with d5

    m "Buddy... You've always had a type."
    hide dmorn13 with d5
    e "..."
    show dmorn13 with d5
    m "Anyways, mom already left, she got us pizza for lunch today."
    m "Grab yourself a slice for school before you go."
    scene dmorn16 with d5
    p "I think I'll eat that for breakfast too."
    show dmorn14 with d5
    j "*Khúc khích*"
    show dmorn15 with d5
    m "Weirdo..."
    m "[j] and I are leaving for school early, you two can walk together I guess."
    show dmorn17 with d5
    j "Bye guys!"
    show dmorn18 with d5
    e "Bye!" (multiple=2)
    p "Cya!" (multiple=2)
    scene dmorn19 with d3
    e "..."
    show dmorn20 with d5
    e "So what's she like?"
    show dmorn21 with d5
    p "Huh?"
    hide dmorn21 with d5
    e "[cam], what kind of girl is she?"
    show dmorn21 with d5
    p "Oh! To be honest, I don't know her too well anymore."
    p "Back when we were kids though, she was very friendly and a happy-go-lucky kind of girl."
    p "She was very outgoing and wouldn't hurt a fly!"
    p "She seems a little different now, but she's still very similar to how she used to be."
    p "She's little less overtly cheerful now but she still seems positive enough."
    hide dmorn21 with d5
    e "It's to be expected, with the death of her parents and losing you."
    e "I don't know how I would have managed in her place..."
    show dmorn21 with d5
    p "Yeah... She's also kind of rich now!"
    show dmorn22 with d5
    e "What? How?"
    show dmorn23 with d5
    p "Cryptocurrencies!"
    show dmorn24 with d5
    e "Maybe she'll get you to finally invest your inheritance somewhere!"
    show dmorn25 with d5
    p "I'm not opposed to it!"
    show dmorn26 with d5
    e "Well I'm gonna get changed then I'm ready to go, are you coming with me?"
    hide dmorn26 with d5
    p "Yeah, I'm not that hungry anyways so I'll just grab a few slices to have a big lunch later."

    stop music fadeout 3.0
    play sound "audio/door.mp3"
    play ambient "audio/forestfield.mp3" fadein 2.0
    scene dmorn27 with fade
    e "[p], I've been meaning to talk to you for a while..."
    show dmorn28 with d5
    p "What's wrong?"
    show dmorn29 with d5
    e "I miss you [p]..."
    show dmorn30 with d5
    p "What do you mean? We see each other all the time."
    hide dmorn30 with d5
    e "Yes but not like before..."
    e "We used to spend so much time together, you're my best friend!"
    show dmorn31 with d5
    e "But ever since we moved here, it feels like your off in your own world doing things without me..."
    hide dmorn31 with d5
    e "I really miss how we used to be [p]..."
    scene dmorn30 with d5
    p "(I have to admit, this past week has been so eventful that I haven't been spending much time with her anymore...)"
    p "I'm sorry, I've just been so busy, I didn't realize how I was making you feel."
    p "I don't take you for granted and you're my best friend too, I'm sorry if I've been rather closed off recently..."
    show dmorn32 with d5
    e "It's ok, it's nice to hear that."
    e "You've just been spending so much time away from me that I was starting to wonder if I was boring to you."
    show dmorn31 with d5
    e "Or if you were forgetting about me..."
    show dmorn29 with d5
    e "Now you have [cam] back in your life too... I couldn't keep this in, I had to talk to you."
    scene dmorn30 with d5
    p "No [e]! I could never forget about you!"
    show dmorn33 with d5
    p "I understand where you're coming from for sure but you don't have to worry, I'll never find you boring."
    p "Sure [cam] is back in my life but she's not here to replace you, I have enough room in my heart for everyone I care about."
    p "And you'll always have a special place."
    e "..."
    show dmorn32 with d5
    e "Cảm ơn [p]"
    e "Would you want to do something with me this weekend then?"
    show dmorn34 with d5
    hide dmorn32 with d5
    e "I was thinking we could go camping togther since Walton is kind of in the middle of nowhere."
    hide dmorn34 with d5
    p "(Even if I wanted to say no, I couldn't do it in good conscience after that...)"
    p "Of course! I don't have any plans saturday, we could do it then!"
    show dmorn35 with d5
    e "That's perfect!"
    e "I'm glad we had this talk [p]."
    show dmorn36 with d5
    p "Me too, and if you ever feel like that again, just talk to me like you did today."
    hide dmorn37 with d5
    e "I will!"
    stop ambient fadeout 2.0

    scene fica1 with fade
    play sound "audio/door.mp3"
    play music "audio/songs/school.mp3"
    mf "Good morning you two!"
    show fica2 with d5
    mf "[p], [c] sent me your project last night and since you were the first 2 to finish, I decided to grade them right away."
    mf "Great work by the way! I was impressed by it!"
    show fica3 with d5
    p "Thank you! We did our best!"
    show fica4 with d5
    e "Wow you guys were fast!"
    show fica5 with d5
    mf "[c] is one of this school's best students, and from what I've seen so far, I'd say [p] rivals her academic ability!"
    mf "Them working together is almost unfair to other students."
    hide fica5 with d5
    e "Good work [p]!"
    show fica6 with d5
    p "Haha thank you!"
    p "(Oh shit, her eye again!)"
    scene fica2 with d5
    mf "I'd like to congratulate [c] as well, but it seems she's sick today."
    mf "If you see her by chance, could you extend my congratulations?"
    show fica3 with d5
    p "Yes no problem [mf]."
    hide fica3 with d5
    mf "Oh and also, could you come by the class at lunch? I'd like to discuss something with you."
    mf "Don't worry it's noting bad! In fact, it could be great for you."
    show fica3 with d5
    p "Oh alri-"
    stop music
    scene fica7 with flash
    stop music
    play sound "audio/impact.wav"
    mf "IM GONNA RIP THAT FUCKING GUM OUT OF YOUR GULLET IF YOU DON'T SPIT IT OUT THIS INSTANT SIMON!"
    show fica8 with d3

    mf "*Deep breath in*"
    show fica9 with d5
    mf "*Exhales*"
    show fica2 with d5
    mf "You were saying?"
    show fica3 with d5
    p "*Sigh* (What's up with him and gum..?)"
    p "I'll be there, I'll eat my lunch quickly and go straight to you afterwards."
    hide fica3 with d5
    mf "Thank you, now sit down, class is about to start."

    scene black with fade
    play ambient "audio/caf.ogg" fadein 3.0
    "Lunch time"
    show fica10 with d5
    e "What do you think [mf] wants to talk about?"
    show fica11 with d5
    p "Honestly I have no clue, he's pretty unpredictable..."
    show fica12 with d5
    e "Poor Simon..."
    e "I'm kind of scared [mf] will lower my projects grade because I'm working with him."
    show fica13 with d5
    p "I doubt it, [mf] seems to like you well enough."
    p "Besides, I think he hates the gum more than he hates Simon, he's always friendly with him after he spits it out."
    hide fica13 with d5
    e "Ya..."
    show fica14 with d5
    e "Where does he even get that pickaxe from?"
    show fica15 with d5
    p "Hell if I know. It just seems to come out of his back pocket."
    hide fica15 with d5
    e "Right..."
    show fica16 with d5
    e "You should get going though, don't keep him waiting!"
    show fica17 with d5
    p "Right, see you later [e]!"
    stop ambient fadeout 2.0
    play sound "audio/door.mp3"
    scene fica18 with fade
    play music "audio/songs/north.mp3"
    mf "Man of the hour!"
    mf "Come on over!"
    show fica19 with d5
    p "What was it you wanted to talk about [mf]?"
    show fica20 with d5
    mf "You know, you remind me a lot of myself."
    mf "When I was in school a few years ago, I was a lot like you!"
    p "(He has a pretty loose definition of a few years...)"
    show fica21 with d5
    hide fica20 with d5
    mf "There's an organization that's helped me quite a lot in the past."
    mf "They're always looking for new people to support with scholarships and bursaries."
    mf "Since I was one of those who got their support, I'm allowed to recommend any young men who I think would be a good fit."
    mf "As you might have guessed, I believe you would be a perfect fit!"
    hide fica21 with d5
    p "For real? Thank you!"
    p "(This is kind of weird though, why me?)"
    p "Are there any requirements? Things I need to do to earn it?"
    show fica21 with d5
    mf "Oh no it's nothing like that."
    mf "I just need to recommend you to the company and have you meet them."
    show fica20 with d5
    hide fica21 with d5
    mf "If they like you, you're in!"
    hide fica20 with d5
    p "(I don't really have anything to lose from this I guess)"
    p "Alright, count me in!"
    show fica21 with d5
    mf "I knew you'd be in."
    mf "I'll organize a meeting on monday, come to my house after school that night around 8pm and you'll be able to meet them."
    mf "I'll give you the address some time before then."
    mf "I recommend you dress nice, it's always good to make a great first impression!"
    mf "My wife will cook us all a nice supper so don't worry about eating before coming!"
    hide fica21 with d5
    p "Oh you're married?"
    show fica21 with d5
    mf "Yes sir, I've been with her since I was 16 and we've been married for about 5 years now!"
    hide fica21 with d5
    p "(They got married pretty late? After being together so long, what's even the point?)"
    p "Oh wow congratulations!"
    show fica21 with d5
    mf "Cảm ơn anh!"
    mf "I'm sure you two will get along, she's a great girl!"
    p "(I mean, most old ladies are pretty friendly but I don't see what we'd have in common...)"
    mf "Anyways, I've got to get back to correcting some homework, see you later [p]."
    hide fica21 with d5
    p "Have a nice lunch [mf] and thank you for this!"
    stop music fadeout 2.0

    scene fica22 with fade
    play ambient "audio/caf.ogg" fadein 2.0
    e "How did it go!"
    menu:
        "Đùa":
            show fica23 with d5
            p "He tried to attack me with a pickaxe and I got kicked out of the school..."
            show fica24 with d5
            e "WHAT!"
            e "Are you kidding me that's insane!"
            e "Did you go see Tamia? She might be able to help!"
            hide fica24 with d5
            p "I'm kidding!"
            show fica25 with d5
            e "I should have known..."
            show fica27 with d5
        "Nghiêm túc":

            show fica26 with d5
            p "It went really well!"


    p "He wanted to talk to me about an organization that could give me a scholarship!"
    show fica28 with d5
    e "Huh? But this is our first week here, why is he talking about getting you a scholarship already?"
    show fica29 with d5
    p "I don't know, he said I reminded him of himself when he was younger or something and since he thinks the organization might like me."
    show fica30 with d5
    e "That's kind of strange but it's great news, I guess."
    e "I'm happy for you!"
    show fica31 with d5
    p "Thank you! I'm going to [mf]'s house monday night for a fancy dinner to give them a good first impression."
    hide fica31 with d5
    e "Make sure he doesn't attack you with a pickaxe!"
    show fica31 with d5
    p "I'll be alright, I'll just be careful not to bring gum hahah!"
    hide fica31 with d5
    e "*Giggles* Good, it would be sad for that to be how you die!"
    show fica31 with d5
    p "Could be worse, I could be stabbed for unwanted sexual advances or have a hole punched through my chest!"
    scene fica24 with d5
    e "Huh?"
    show fica23 with d5
    p "Sorry, that was weird."

    play sound "audio/school_bell.wav"
    show fica32 with d5
    e "We should head back to class, let's see if Simon has his gum again..."
    stop ambient fadeout 2.0

    show fica33 with d5
    play sound "audio/scream1.wav"
    "*Muffled screaming*"

    show fica34 with d5
    play sound "audio/scream2.wav"
    "*Muffled screaming*"
    e "*Sigh*" (Multiple=2)
    p "*Sigh*" (Multiple=2)
    play sound "audio/door.mp3"
    show fica35 with d5

    mf "Oh welcome!"

    scene black with fade
    "Back home"

    show fica36 with d5
    play ambient "audio/cook.mp3"
    if Nblown:
        p "([n] is home! I should probably try to talk to her about last night soon...)"
        p "(For now let's just act normally while the girls are around.)"
    else:
        p "(I love the smell of her cooking!)"
    show fica37 with d5
    e "Hey mom!"
    e "What are you making? It smells really good!"
    show fica38 with d5
    n "Oh hey! I'm just making supper for when [cam] comes over!"
    n "Gotta show her that [p]'s been in good hands!"
    hide fica38 with d5
    e "Oh right."
    e "When is she getting here?"
    show fica39 with d5
    p "In about an hour and a half."
    show fica40 with d5
    e "Good, that'll give you time to take a shower, I don't know what you did today but you don't smell too great."
    hide fica40 with d5
    p "Wait really?"
    show fica40 with d5
    e "Yup, you probably went noseblind to it."
    hide fica40 with d5
    p "Thanks for letting me know, I'll go take a shower before she arrives."
    stop ambient fadeout 2.0

    scene jsho with fade
    p "(The door is closed, I think someone's in there.)"
    show jsho1 with d5
    play sound "audio/knocking.wav"
    p "Hey it's me, I need to take a shower."
    if Jessie_path:
        show jsho2 with d5
        $ JessieShowerOffered = True
        j "Oh! Come in [p]!"
        jump Jessie_Shower
    else:
        show jsho2 with d3
        j "Sorry [p]! I'm gonna take a quick shower too, I had gym class today so I'm all sweaty!"
        p "Oh ok I'll just wait a bit then, but don't take too long."
        j "I won't!"

    scene black with fade
    "You wait until she finishes and you take a shower."

label CamillaIsHere:
    stop music fadeout 2.0
    scene camv1 with fade
    p "(That shower was refreshing! When is [cam] arriving though?)"

    play sound "audio/doorbell.mp3"
    show camv2 with d5
    p "(Speak of the devil.)"
    m "[p]! Your girlfriend's here!"
    play sound "audio/door.mp3"
    show camv3 with d5
    play music "audio/songs/chillHouse.mp3"
    n "It's so nice to meet you [cam]! How are you?"
    show camv4 with d5
    cam "I'm good thanks! You?"
    hide camv4 with d5
    n "I'm doing pretty good!"
    scene camv5 with d5
    p "Hey [cam], what's up?"
    show camv6 with d5
    cam "Nothing much, I took it easy today and got ready to meet everyone!"
    show camv7 with d5
    cam "You must be [j]?"
    show camv8 with d5

    j "Yes, it's nice to meet you!"
    hide camv8 with d5
    cam "You too!"
    hide camv7 with d5
    cam "You were right [p], she's adorable."
    hide camv6 with d5
    p "Oh boy..."
    show camv9 with d5
    m "Of course he said that."
    m "I'm [m] by the way."
    show camv10 with d5
    cam "Nice to meet you!"
    scene camv11 with d5
    cam "That means you must be [e]!"
    cam "[p] told me a lot about you!"
    cam "Well he told me a lot about all of you!"
    show camv12 with d5
    e "He hasn't talked all that much about you, for understandable reasons though..."
    e "I hope we can all get along, though."
    hide camv12 with d5
    cam "Likewise."
    show camv13 with d5
    n "Let's talk over dinner!"
    n "You arrived right on time, it's ready!"
    show camv14 with d5
    cam "Oh dinner?"
    show camv15 with d5
    n "Ya I figured you'd be hungry because of the time and I want you to feel welcome here."
    show camv16 with d5
    cam "Oh *nervous laughter*, thank you."
    cam "I ate not too long ago but I'll eat what I can."
    hide camv16 with d5
    n "No worries!"
    scene camv17 with d5
    j "Yes! My favourite! Thanks mom!"
    show camv18 with fade
    j "So [cam], what do you like to do?"
    j "Do you have any hobbies?"
    show camv19 with d5
    cam "Oh hahah I don't know, I watch a lot of TV and travel whenever I can."
    scene black with fade
    "The girls get to know each other and talk about girl things."
    show camv20 with d5
    p "(She's barely touched her plate... She must really not be hungry.)"
    show camv21 with d5
    e "You should try the burger [cam], it's really good."
    show camv22 with d5
    cam "I took a bite of the burger earlier and it was really good but I'm not too hungry."
    show camv23 with d5
    cam "I'm sorry [n]."
    scene camv24 with d5
    n "It's ok! Eat what you want, I won't be offended."
    n "Anyways [cam], I had a couple questions I wanted to ask you..."
    show camv25 with d5
    cam "Go for it."
    hide camv25 with d5
    n "Back when I adopted [p], I looked into adopting you too."
    n "Your name was the first word he ever told me before he went silent, so I knew you were important to him."
    show camv26 with d5
    p "(Ahh this is embarrassing...)"
    show camv27 with d5
    cam "Really? *Giggles*"
    scene camv28 with d5
    n "Yes and I also couldn't bear the thought of leaving a little girl who lost her parents alone..."
    n "The thing is... I worked on the police force and from all the reports I saw..."
    show camv29 with d5
    n "You died in the fire, [cam]. How are you here and alive?"
    show camv30 with d5
    cam "..."
    show camv31 with d5
    cam "The reports said I was dead?"
    scene camv29 with d5
    n "They did."
    show camv30 with d5
    cam "..."
    show camv31 with d5
    cam "I don't know why they said that, I was young and remember finding a way to get out of the house, but it's mostly a big blur for a while after that..."
    cam "Next thing I knew, I was adopted by a family here in Walton..."
    show camv32 with d5
    e "Why didn't you try to find [p] sooner? You knew his name and everything, why didn't you at least try to contact him on FaceGram?"
    show camv33 with d5
    cam "I-"
    stop music fadeout 3.0
    play sound "audio/stomach.mp3"

    show camv34 with d5
    " "
    show camv35 with d5
    cam "I'm sorry, I need to go to the bathroom..."
    scene camv29 with d5
    n "Oh boy, that sounds pretty bad, go ahead, it's down the hall to the left."
    show camv31 with d5
    cam "Cảm ơn anh."

    play sound "audio/chair.mp3"
    show camv36 with dis
    " "
    show camv37 with d5
    j "I kind of feel bad for her..."
    show camv38 with d5
    p "Can you guys please not interrogate her right now?"
    p "I know you guys probably have a lot of questions but those were dark times for her, she'll explain everything in detail eventually."
    p "For now let's just get to know her..."
    show camv39 with d5
    e "Em xin lỗi..."
    show camv40 with d5
    n "I didn't mean to interrogate her, it's just been bothering me..."
    n "I'll avoid the subject for now."
    scene camv41 with d5
    m "Good, we wouldn't want to scare off [p]'s girlfriend now would we?"
    show camv42 with d5
    p "*Sighs*"
    hide camv42 with d5
    m "Oh lighten up [p], it might surprise you to hear this but I actually like her."
    m "Anyways I trust your judgement, if you want her in your life, then she must be a decent enough person."
    show camv42 with d5
    p "Thank you [m]."
    p "(I'm glad to hear that, she was the one I was most nervous about for this meeting.)"
    p "(Melanie can be pretty unpredictable when it comes to liking or hating people...)"
    show camv43 with d5
    p "."
    p ".."
    p "..."
    scene camv43 with fade
    p "(She's taking a while, I wonder if she's ok?)"
    show camv44 with d5
    p "I'll go check on [cam]."
    show camv45 with d5
    j "She's been in the bathroom for kind of a long time."
    show camv40 with d5
    n "I hope she's ok."
    show camv38 with d5
    p "I'm sure she's ok."
    play sound "audio/chair.mp3"

    scene camv46 with fade
    play sound "audio/gag.mp3"
    cam "*Puking noises*" (multiple=2)
    p "(I'm not sure she's ok.)" (multiple=2)
    p "Hey [cam]! Are you ok?"
    cam "Ya sorry! I ate some... gas station sushi earlier today... That was a mistake..."
    p "Oh shit! [j] ate some once too, she was comatose for 2 weeks."
    p "You're not gonna die are you?"
    cam "Ha! There's no way I'm letting gas station sushi be the thing that kills me!"
    p "Tạ ơn trời!"
    cam "..."
    play sound "audio/flush.mp3"
    cam "I'll clean up and come back to the table soon [p]!"
    p "Alright, there's mouthwash under the sink if you need some."
    cam "Cảm ơn anh."

    show camv40 with fade
    n "Was she ok?"
    show camv38 with d5
    p "Yes she'll be alright, she had some gas station sushi."
    show camv39 with d5
    e "Oh boy... Hopefully she doesn't end up like you [j]!"
    scene camv47 with d5
    j "..."
    show camv48 with d5
    e "[j]?"
    show camv49 with d5

    play ambient "audio/scaryVoices.mp3"
    " "
    show camv50 with d5
    stop ambient
    $ gasStationSushi = True
    m "You guys just gave her gas station sushi flashbacks, just give her a while."
    show camv51 with d5
    n "She gets these? Why didn't you tell me?!"
    hide camv51 with d5
    m "I talked about the incident once and she ended up like this, it didn't last too long so I wasn't worried."
    m "She just snaps out of it and forgets it ever happened."
    play sound "audio/inhaleExhaleF.mp3"
    n "*Sighs*"
    show camv52 with d5
    play music "audio/songs/chillHouse.mp3"
    j "[cam] is back!"
    scene camv53 with d5
    cam "Hey guys, sorry about that!"
    show camv54 with d5
    m "Don't worry, [p] explained everything. Looks like you're built tougher than [j]!"
    show camv55 with d5
    j "Whaaat?"
    show camv56 with d5
    m "Don't act all offended, black pepper is spicy to you and burritos take you out for a week..."
    show camv57 with d5
    cam "*Giggles* I'm gonna be ok, I'll just stick to drinking water for the rest of the night though."
    show camv58 with d5
    cam "No offense to your cooking [n]."
    show camv59 with d5
    n "None taken, I'll go get you a glass right away!"
    hide camv59 with d5
    cam "Cảm ơn anh!"

    scene camv60 with fade
    e "Thanks for the supper, mom!"
    show camv61 with d5
    e "It was nice meeting you [cam]!"
    show camv62 with d5
    cam "You too [e]!"
    hide camv62 with d5
    e "Sorry I have to go so early, I need to finish a project since I won't have any time this weekend."
    p "(Oh right, the camping trip is tomorrow!)"
    show camv62 with d5
    cam "No worries, I have a feeling we'll see eachother again!"
    show camv63 with d5
    n "So what are you guys going to do now?"
    show camv64 with d5
    p "I don't really know..."
    show camv65 with d5
    j "We should go to the beach!"
    show camv66 with d5
    cam "That could be fun!"
    scene camv67 with d5
    n "At night?"
    show camv68 with d5
    j "Ya we'll be fine!"
    show camv69 with d5
    hide camv68
    j "We have [p]!"
    hide camv69 with d5
    n "Alright then, be careful you three!"
    show camv70 with d5
    p "We will!"
    show camv71 with d5
    p "(This could be fun!)"
    show camv72 with d5
    j "You'll love it [cam]!"
    j "No one ever goes there! It's like our private little beach!"
    j "I'll go get ready! I can lend you a bikini if you need one!"
    show camv73 with d5
    cam "Yes! Thanks [j]!"
    stop music fadeout 2.0
    scene camb1 with fade
    play ambient "audio/night.mp3" fadein 1.0
    cam "So where is this beach exactly?"
    show camb2 with d5
    j "Somewhere over there!"
    show camb3 with d5
    p "The forest is that way [j], the beach is the other way."
    show camb4 with d5
    j "Ồ..."
    show camb5 with d5
    cam "I'm guessing that's why you're here."
    scene camb6 with d5
    p "She's clueless as a goldfish."
    show camb7 with d5
    j "Hey!"
    show camb8 with d5
    j "Oh wait, goldfish are cute, that's fine!"
    p "(What is even going on inside her head...)"
    show camb9 with d5
    cam "Wait you said the beach is that way?"
    show camb10 with d5
    p "Yes, why?"
    cam "..."
    show camb11 with d5
    cam "Oh nothing..."
    stop ambient fadeout 1.0

    scene camb12 with fade
    play ambient "audio/waves.mp3" fadein 2.0
    j "We're here!"
    show camb13 with d5
    play music "audio/songs/crystalGloom.mp3" fadein 1.0
    j "Wait there's pe-"
    show camb14 with d3

    p "(Oh crap what's going on?)"
    show camb15 with d5
    p "(We need to leave?)"
    stop ambient fadeout 1.0
    scene camb16 with fade
    play ambient "audio/night.mp3" fadein 1.0
    cam "We should be far enough now..."
    show camb17 with d5
    p "What's going on [cam]? Who were those people?"
    show camb18 with d5
    cam "..."
    show camb19 with d5
    cam "They're..."
    cam "They're bad people..."
    show camb20 with d5
    cam "I had a feeling we were coming here but I didn't want to scare you guys if it wasn't the beach I thought it was..."
    cam "I didn't remember the exact path but I've ben here before so I recognized it on sight."
    show camb21 with d5
    p "That doesn't answer my question."
    p "And anyways, how do you know about this?"
    scene camb20 with d5
    cam "They're criminals, all kinds of shady deals happen there."
    cam "To answer your second question..."
    cam "A friend of mine was killed there a few years ago."
    show camb22 with d5
    j "I'm so sorry [cam]..."
    show camb23 with d5
    cam "It's ok, it's not your fault."
    cam "How many times have you come here?"
    hide camb23 with d5
    j "I've come here a few times."
    show camb23 with d5
    cam "And you've never seen anyone?"
    hide camb23 with d5
    j "Never."
    show camb24 with d5
    cam "..."
    show camb23 with d5
    hide camb24
    cam "You're incredibly lucky [j], you should stay away though from now on."
    scene camb25 with d5
    p "You should tell [a] right away so she doesn't come here anymore either."
    show camb26 with d5
    j "I will!"
    show camb27 with d5
    cam "We should head back, I'm starting to feel queasy again anyways. I'll probably head home."
    show camb28 with d5
    j "Aww alright, get well soon [cam]!"
    show camb29 with d5
    p "Yeah, I hope you feel better soon."
    show camb30 with d5
    cam "Thanks."
    scene camb22 with d5
    j "Wait, do the police know about this place?"
    show camb23 with d5
    cam "Some of them do, but not for the right reasons."
    cam "The organization seems to have eyes and ears everywhere, don't even think of telling your mom."
    cam "It'll only put her in needless danger."
    show camb21 with d5
    p "(How does she even have all this information?)"
    p "..."
    stop ambient fadeout 1.0

    scene camb31 with fade
    play sound "audio/door.mp3"
    j "It's too bad [cam] had to leave so soon..."
    j "Good thing she was there though, that could have gone bad."
    show camb32 with d5
    p "I wonder why her friend was killed though..."
    show camb33 with d5
    hide camb32
    j "You don't think..."
    hide camb33 with d5
    j "Aria's brother, could it be the same people who killed him?"
    show camb32 with d5
    p "I hadn't thought of that..."
    p "It's a possibility but there's no real way to know."
    p "I really hope that investigation doesn't put mom at risk though."
    hide camb32 with d5
    j "Yeah..."

    scene camb34 with fade
    cam "[ha], they've started again."
    show camb35 with d5
    ha "I know, I was there."
    ha "You were being watched and almost blew my cover, they went on high alert when their scouts spotted you."
    ha "I took down two of the scouts but the third one slipped through my fingers."
    ha "I'll ask Amarok if she can keep watch of any movements in and around the base, they know your faces now and know you've seen them."
    show camb36 with d5
    cam "..."
    ha "Don't worry, she'll notify us if anything happens."
    ha "Has she ever let us down?"
    hide camb36 with d5
    cam "..."
    hide camb35 with d5
    cam "Tell her to notify me if they bring in a small girl around my age who has red hair."
    show camb35 with d5
    ha "His younger sister?"
    hide camb35 with d5
    cam "Yes."
    stop music fadeout 2.0

    if not Melanie_Fondle:
        $ Melanie_path = False
    if Melanie_path:
        jump Melanie_Sex_Rejection
label Camp_morning:

    scene camp1a with fade
    e "[p] wake up! It's sunrise!"
    show camp1 with d5
    play music "audio/songs/in-the-forest-ambient-acoustic-guitar-instrumental-background-music-for-videos-5718.mp3" fadein 2.0
    e "I made us breakfast and packed everything for the camping trip!"
    show camp2 with d5
    p "*Yawns*"
    p "Already? That was fast!"
    hide camp2 with d5
    e "Well, I was so excited to go that I kept busy until it was time to wake you up!"
    p "(She really has been looking forward to this.)"
    e "Get ready before breakfast is cold."
    show camp2 with d5
    p "(Thank God she did everything, I was dreading packing everything.)"

    play sound "audio/door.mp3"
    scene camp3 with fade

    p "Did you decide where we're gonna camp?"
    show camp4 with d5
    e "I haven't, I thought it would be fun if we just walked around the forest and fields to find a cool spot!"
    hide camp4 with d5
    p "That's fine by me."
    show camp4 with d5
    e "Come on! Let's get going so we don't lose out on our entire day!"
    hide camp4 with d5
    p "It's only 7am..."

    scene camp5 with fade
    play ambient "audio/forestfield.mp3"
    e "Walton's outskirts really are beautiful!"
    show camp6 with d5
    e "I'm glad we finally live somewhere like this, far from the hustle and bustle of big cities."
    show camp7 with d5
    p "Me too, it's refreshing to have nice clean air for once."
    show camp8 with d5
    e "Exactly! Being around too many people all the time is pretty draining too."
    show camp9 with d5
    e "That's why I'm glad we're going to spend so much time just the two of us!"
    menu:
        "Tôi cũng vậy":
            $ e_love += 1
            scene camp10 with d5
            p "Anh cũng vậy!"
            show camp11 with d5
            e "I'm happy to hear it!"
        "Tôi chỉ muốn thư giãn cuối tuần này":

            $ Emily_path = False
            scene camp12 with d5
            p "I don't know... I just wanted to take it easy this weekend."
            show camp13 with d5
            e "Well you're stuck her with me now..."
    play sound "audio/gunshot.wav"
    show camp14 with hpunch
    e "EEEEEK!"
    show camp15 with d5
    e "What was that?"
    show camp16 with d5
    p "Probably someone hunting, apparently there's a hunting ground south of here."
    show camp17 with d5
    e "Poor animals..."
    show camp18 with d5
    e "..."
    show camp19 with d5
    e "What about here?"
    e "This seems like a good spot!"
    show camp20 with d5
    p "This is pretty good!"
    hide camp20 with d5
    e "Great! Let's set up our campsite!"

    scene camp21 with d5
    p "(It's already noon, time is flying by too fast...)"
    show camp22 with d5
    e "Now that the campsite is set up, let's lay down some ground rules!"
    show camp23 with d5
    p "Rules?"
    hide camp23 with d5
    e "Ya like where to pee and poo and things like that!"
    show camp23 with d5
    p "Ohhh ok, makes sense."
    hide camp23 with d5
    e "Good so if you wanna take a dump, it'll be far away from camp so that the wind doesn't push the smell to the campsite."
    show camp24 with d5
    e "Especially if it's one of your rancid logs!"
    show camp23 with d5
    hide camp24
    p "Why are you talking like your shit doesn't stink?"
    show camp25 with d5
    hide camp23
    e "Secondly! We can set up a pee corner near camp since that won't stink."
    hide camp25 with d5
    e "I know men love peeing in nature so I'll let you pick a spot."
    scene camp23 with d5
    menu:
        "Cái cây đó":
            show camp26 with d5
            p "Alright, that'll be the pee tree!"
            show camp27 with d5
            e "Of course you picked a tree..."
            show camp28 with d5
            e "I'm sorry mr. tree."
        "Miệng của bạn":


            p "Miệng của bạn"
            show camp29 with d3
            play sound "audio/slap.mp3"
            show camp30 with hpunch
            " "

            show camp31 with d3
            e "Keep your pee out of my fucking mouth!"
            p "(Where did that strength come from?)"
            p "(My consciousness... It's fading...)"
            show black with fade
            stop music
            stop ambient
            play sound "audio/you_died.mp3"
            "You died"
            "(Roll back from here or you'll be sent to the main menu)"
            "(I warned you)"
            return
    scene camp32 with d5
    e "Thirdly, don't hurt any animals and don't break branches off trees!"
    show camp33 with d5
    p "What do you think I am?"
    p "A barbarian?"
    show camp34 with d5
    e "No but just in case!"

    play sound "audio/wasp1.mp3"
    show camp35 with d5
    e "EEEEEK!"
    play sound "audio/wasp2.mp3"
    show camp36 with d5
    e "YOU CAN KILL WASPS THOUGH!"
    show camp37 with d5
    play sound "audio/wasp3.mp3"
    "Wasp" "Fuck you bitch!"
    scene camp38 with dis
    p "What the fuck, did you just hear that?"
    show camp39 with d5
    e "Obviously, a wasp just flew right by my face, it's hard not to hear it buzzing!"
    hide camp39 with d5
    p "No no there was a voice!"
    show camp40 with d5
    e "..?"
    show camp41 with d5
    e "You must be going crazy. I might have woken you up too early, get some sleep tonight."
    hide camp41 with d5
    p "(So she didn't hear it... Was it the wasp?)"
    p "(Wasps do seem to be angry all the time so it would make sense...)"
    p "(Is this the power I got from Nike's sandal?)"
    p "(It's cool but not all that useful... And why would an artifact from the goddess of victory give me the power to talk to animals?"
    p "(It doesn't make sense... Like most things in these past couple of weeks...)"
    scene camp42 with d5
    e "As I was saying..."
    e "Don't break branches off of trees for the fire tonight."
    e "We can scavenge for fallen branches, it hasn't rained since we've come to Walton so they should be relatively dry."
    show camp43 with d5
    p "Sounds good to me!"
    p "We should probably start gathering some right now so that we're free later and don't have to fumble around in the dark tonight trying to find some."
    hide camp43 with d5
    e "Good thinking. I'll look behind the tent, you go look somewhere else."

    scene camp44 with fade
    p "(This could actually be pretty fun.)"
    show camp45 with dis
    p "([e] seems pretty happy today and I haven't had a normal day like this in a while.)"
    show camp46 with dis
    p "(It's been non-stop action since I moved to Walton)"
    show camp47 with dis
    stop music fadeout 3.0
    p "(I would have thought life would be more eventful in a larger city but clearly not...)"
    e "[p] help!"
    show camp48 with dis
    play music "audio/songs/walkOfDestiny.mp3"
    e "There's a wolf!"
    p "I'm coming!"
    p "(Crap how am I going to save her..? Whatever power I use, I'll have some explaining to do...)"
    p "(This isn't time to hold back!)"
    scene camp49 with flash
    "Wolf" "You'll pay for what you did to my son!"
    p "(Wait... Is the Wolf talking too?)"
    p "(I need to get between them!)"

    show Bear with flash

    play sound "audio/wolfGrowl.mp3"
    "Wolf" "I know you killed him with your firesticks!"
    "Wolf" "You'll pay for it with blood!"
    p "(Firesticks? Wait, maybe guns?)"
    p "(Was that the gunshot we heard earlier?)"
    p "We didn't kill your child!"
    "Wolf" "Liar!"
    p "It's not a lie, I swear!"
    p "Look around our campsite! We don't have your son or... firesticks!"
    scene camp50
    p "..."
    p "(It stopped attacking...)"

    show camp52 with d3
    p "I'm sorry about what happened, if I could help you in any way I would."
    "Wolf" "..."
    show camp53 with d5
    " "
    show camp54 with d5
    " "
    stop music fadeout 2.0
    show camp55 with d5
    play sound "audio/wolfHowl.mp3"
    " "




    scene camp56 with d5
    e "What just happened?!"
    e "Your shirt is torn to shreds but you don't have a single scratch..."
    e "You were just growling like an actual wolf..."
    p "(She couldn't hear what I was saying? Is that what it sounds like to others?)"
    show camp57 with d5
    e "How did you get here so fast..."
    show camp58 with d5
    e "..."
    hide camp58 with d5
    e "I have to be dreaming."
    show camp59 with d5
    p "You're not dreaming..."
    e "..."
    show camp60 with d5
    e "So when you saved me from the shooter..."
    hide camp60 with d5
    p "(Shit, she's starting to make connections...)"
    e "..."
    show camp60 with d5
    e "You actually have powers don't you?"
    hide camp60 with d5
    menu:
        "Nói sự thật với cô ấy":
            $ e_love += 1

            p "This isn't how I wanted you to find out..."
            p "But I guess there's no point in hiding it anymore..."
        "Che lại":
            $ e_love -= 3

            $ Emily_path = False
            p "You must have hit your head when you fe-"
            show camp61 with d5
            e "Do you really think I'd fall for that twice?"
            hide camp61 with d5
            p "Alright, it's time I told you..."
    scene camp62 with fade
    play music "audio/songs/notBlue.mp3" fadein 2.0
    e "That's..."
    e "Unbelievable..."
    show camp63 with d5
    e "Why didn't you and [m] tell me sooner though?"
    show camp64 with d5
    p "Believe me, I wanted to but I wanted to figure some things out before telling you so that you wouldn't worry."
    show camp65 with d5
    e "Ý cậu là sao?"
    hide camp65 with d5
    p "The first time I met Norns... They didn't only talk about me and the powers I have."
    p "They mentioned you."
    show camp66 with d5
    e "What? Why?"
    show camp67 with d5
    p "That's what I've been trying to figure out."
    p "I could only hear half of what they were saying that time and they haven't given me much more to go off of since then."
    hide camp67 with d5
    e "I get that but what did they say about me?"
    show camp67 with d5
    p "All I heard them say was \"[e]'s eye\", the explanation surrounding that statement was lost to me."
    scene camp68 with d5
    e "..."
    show camp69 with d5
    e "...Do you know which one?"
    show camp70 with d5
    p "I didn't at first, but now I assume it's your blue eye."
    hide camp70 with d5
    e "Why do you assume that one?"
    show camp70 with d5
    p "Please don't get too worried, but it's happened a few times recently that your blue eye lost it's colour for a while..."
    show camp71 with d5
    e "What!?"
    e "When!?"
    show camp72 with d5
    p "When we were at school and you first confronted us about hearing us mention my powers."
    p "I didn't notice it, but [m] did."
    scene camp73 with d5
    p "Then I noticed it when we were talking to [mf] yesterday."
    show camp74 with d5
    e "How does that even work? What's happening to me?"
    hide camp74 with d5
    p "I really don't know, that's why I didn't want to tell you, I didn't want you to start stressing out about it."
    p "Whatever it is, we'll figure it out and you'll be ok!"
    p "I promise."
    show camp75 with d5
    e "..."
    show camp76 with d5
    e "Thanks for telling me [p]. I get why you didn't want to worry me but I deserved to know."
    show camp77 with d5
    p "You did, that's why I told you about your eye even though I could have avoided the subject."
    hide camp77 with d5
    e "...I need some time to process all this."
    e "Can you give me a bit of time alone in the tent?"
    e "Just keep gathering firewood or something..."
    show camp77 with d5
    p "That's fine by me."
    p "If you need anything, I'll be right here."
    hide camp77 with d5
    e "Thanks [p]."
    scene camp78 with d5
    p "(That went better than expected, all things considered...)"
    p "(I hope she doesn't stay in the tent too long though.)"
    p "(The sun is setting soon, I don't want her to waste the rest of her day alone.)"
    p "(For now I'll just gather some firewood and start making us some food.)"
    scene camp79 with d5
    stop ambient fadeout 2.0

    play ambient "audio/campFire.mp3" fadein 2.0
    p "(Finally, she's out!)"
    show camp80 with d5
    p "Right on time for sunset and dinner!"
    show camp81 with d5
    e "Yep, I took a nap. That was a lot to take in."
    show camp82 with d5
    p "How are you feeling?"
    hide camp82 with d5
    e "Alright."
    e "I don't want to talk about it right now though."
    show camp83 with d5
    e "From everything you told me, I'm guessing life is about to get a whole lot more complicated."
    hide camp83 with d5
    e "Let's just have one last night of simplicity."
    hide camp82 with d5
    p "Like old times?"
    show camp82 with d5
    e "Exactly."
    hide camp82 with d5
    p "I'd like that too."
    p "Who knows what tomorrow holds."
    show camp84 with d5
    e "The Norns know apparently."
    hide camp84 with d5
    p "Hahah if only they'd tell us!"
    show camp85 with d5
    e "*Khúc khích*"
    scene camp86 with d5
    e "Thanks for making dinner [p]!"
    show camp87 with d5
    e "It actually doesn't look terrible!"
    show camp88 with d5
    hide camp86
    p "I did my best with what I had!"
    show camp86 with d5
    e "Well, for once I actually want to eat your food!"
    show camp89 with d5
    e "I guess cooking with fire and sticks is more suitable for a neanderthal such as yourself."
    show camp90 with d5
    p "*Sighs*"
    p "Just eat and watch the sunset..."
    stop music fadeout 3.0



    scene camp91 with fade
    " "
    play music "audio/songs/haloInstru.mp3" fadein 2.0
    show camp92 with d5
    e "The night sky really is incredible out in the countryside..."
    show camp93 with d5
    p "It's a shame to think how many people miss out on this because of all the city lights."
    hide camp93 with d5
    e "I'm really glad mom took the job here in Walton."
    show camp94 with d5
    e "If she hadn't we'd have missed out on days like this."
    hide camp94 with d5
    e "You might not have met [cam] again for a long time and we'd still be stuck dealing with assholes in school."
    show camp93 with d5
    p "Walton really has been amazing so far..."
    show camp94 with d5
    e "Thật sự là vậy."
    e "..."
    if Emily_path:
        scene camp95 with d5
        e "Do you mind if I... Get closer?"
        show camp96 with d5
        e "It's getting a bit chilly."
        show camp97 with d5
        p "(What does she mean? The fire is hot and tonight is pretty comfortable.)"
        menu:
            "Ghé qua":
                show camp100 with d5
                p "Sure, come over here."
                show camp101 with d5
                e "Thanks [p]."
                jump emily_night_camp
            "Đâu có lạnh đến thế":

                $ Emily_path = False
                show camp98 with d5
                e "I'm gonna go warm up in the tent and go to bed soon then, goodnight [p]."
                show camp99 with d5
                p "Already? Well alright then, goodnight [e]."
                jump ecamp2

label ecamp2:
    scene black with fade
    play ambient "audio/forestfield.mp3" fadein 2.0
    " "
    show emm1a with dis
    e "Wake up sleepyhead!"
    show emm1 with dis
    e "You must have been really tired! It's 1pm!"
    e "I started packing a bit while you were getting some beauty sleep."
    show emm2 with d5
    p "Oh right, we need to get back before it gets late."
    hide emm2 with d5
    e "You need to rest up tonight, you'll have a big day tomorrow with that scholarship meeting!"
    e "You better not forget about it!"
    show emm2 with d5
    p "Don't worry, there's no way I'll forget about it."
    p "[mf] will probably remind me anyways."
    hide emm2 with d5
    e "Good boy."
    e "Now get ready quick!"
    if Emily_path:
        jump Efucked
    else:
        jump Enofuck

label Camp_done:
    stop ambient fadeout 2.0
    play music "audio/songs/chillhouse.mp3" fadein 2.0
    scene emm17 with fade
    e "Home sweet home."
    show emm18 with d5
    e "I'll go unpack my things, see you later [p]!"
    show emm19 with d5
    p "See you later!"
    play sound "audio/door.mp3"
    scene emm20 with fade
    m "Well well well... Look who's back!"
    show emm21 with d5
    p "Were you waiting for me here?"
    show emm22 with d5
    hide emm21
    m "No, I wanted to steal a hoodie, this meeting was just a happy accident."
    hide emm22 with d5
    m "So, did you do it?"
    show emm21 with d5
    p "Did I do what?"
    hide emm21 with d5
    m "Seal the deal."
    show emm21 with d5
    p "Gì cơ?"
    show emm23 with d5
    m "Ram the gates."
    hide emm23 with d5
    p "*Visible confusion*"
    show emm24 with d5
    m "Pound the kitty."
    hide emm24 with d5
    p "..."
    scene emm25 with d5
    m "*Sighs*"
    show emm26 with d5
    m "Did you fuck and admit your feelings to each other?!"
    show emm27 with d5
    p "Shhh keep it down."
    show emm28 with d5
    m "Well did you?"
    if Emily_path == True:
        show emm29 with d5
        p "We did."
        p "[e] and I were gonna tell you."
        show emm30 with d5
        m "Interesting..."
        m "I'm gonna go have a little chat with her, see you later [p]."
        show emm31 with d5
        play sound "audio/door.mp3"
        p "(What was that?)"
    else:

        show emm29 with d5
        p "We didn't."
        show emm32 with d5
        m "You dissapoint me..."
        p "But..."
        play sound "audio/door.mp3"
        show emm31 with d3
        p "(And she's gone...)"

    p "(Whatever, I need to unpack my things and take a shower, I'm starting to reek.)"
    stop music fadeout 3.0

label Day_of_revelation:

    if Tamia_path == True:
        play ambient "audio/caf.ogg"
        scene tlunch1a with fade
        e "Simon's work is complete trash, I looked at his part of the project and it's garbage!"
        show tlunch1 with d5
        e "We're doing it on the story of David and Goliath and he wrote, and I quote, \"So then David yeeted the rock into Goliaths fuckin head!\""
        show tlunch2 with d5
        m "What the fuck, that's horrible!"
        show tlunch3 with d5
        j "Yeah! We all know the past tense of yeet is yote!"
        show tlunch4 with d5
        a "Yeah!"
        show tlunch5 with d5
        t "Hey sorry to bother you guys! Can I borrow [p] for a second?"
        show tlunch6 with d5
        m "Another visitor?"
        show tlunch7 with d5
        t "Oh no nothing like that!"
        p "(What's this about?)"
        show tlunch8 with d5
        p "Sure I've got time."
        scene tlunch5 with d5
        t "Thank you. Come with me!"
        show tlunch9 with fade
        t "So the heads of the school are coming together for a meeting in 5 minutes and we need someone to take notes."
        t "We usually have someone who does this but they called in sick today, do you think you could fill in for them?"
        show tlunch10 with d5
        t "I'll find a way to pay you back."
        show tlunch11 with d5
        p "Why me though?"
        show tlunch12 with d5
        t "Why not? I like you and I believe you'd do a good job."
        menu:
            "Có":
                hide tlunch12 with d5
                p "Alright, I'll do it."
                show tlunch12 with d5
                t "Thank you [p]! Head to the office, I'll let the girls know that I'll be borrowing you for a moment."
                stop ambient fadeout 2.0
                jump Tamia_school_meeting
            "Không":
                $ Tamia_path = False
                hide tlunch12 with d5
                p "No that sounds horribly boring."
                show tlunch13 with d5
                t "*Sighs* Fine, I'll find someone else..."
                stop ambient fadeout 2.0


label rev_meeting:
    play music "audio/songs/noRivalInstru.mp3"
    show black with fade

    "7:50pm"
    scene revm1 with fade
    p "(Alright I'm here!)"
    show revm2 with d5
    p "(Hopefully I make a good first impression!)"

    play sound "audio/knocking.wav"
    " "
    play sound "audio/door.mp3"
    show revm3 with d5
    mf "You made it! Looking good [p]!"
    show revm4 with d5
    mf "I see you took my advice about first impressions!"
    show revm5 with d5
    p "Of course! I've been looking forward to today!"
    hide revm5 with d5
    mf "Good good, come on in, I'll introduce you to everyone."
    mf "Although, you've met one of them before."
    show revm5 with d5
    p "Huh?"
    hide revm5 with d5
    mf "You'll see."


    show revm6 with fade
    " "
    show revm7 with d5
    cam "He's in [ha]."
    show revm8 with d5
    ha "Good, shouldn't be long now."


    scene revm9 with fade
    mf "[ti]! [p] is here!"
    show revm10 with d5
    p "(I wonder what she looks like? She most be a patient old woman if she can handle [mf]'s temper.)"
    show revm11 with d5
    p "(...Is that her?)"
    show revm12 with d5
    mf "[p], this is my wife, [ti]"
    show revm13 with d5
    p "(Holy shit, wife?! How?!)"
    show revm14 with d5
    ti "Nice to finally meet you [p]."
    hide revm14 with d5
    p "Uh nice to meet you too!"
    scene revm15 with d5
    ti "Come on in!"
    show revm16 with d5
    ""

    show revm17 with d5
    mf "I know that look."
    show revm18 with d5
    p "Uhhmm..."
    show revm19 with d5
    mf "Don't worry, I get it all the time."
    mf "Believe it or not, I used to be quite handsome."
    hide revm19 with d5
    p "Uh... Alright!"
    show revm19 with d5
    mf "Come on, I'll introduce you to the rest of the people attending this meeting."
    show revm20 with d5
    mf "[p], meet the most important man in all of Walton, Harpocrates!"
    stop music
    play sound "audio/boom_drama.wav"
    show black with fade


    scene end031 with fade
    play music "audio/songs/pathOfTheAbyss.mp3"
    Man "We're here!"
    show end032 with d5
    "Cultist" "That was a close one..."
    show end033 with d5
    Man "We've gotta be more careful next time... Thank god we made it out though."
    hide end033 with d5
    "Cultist" "Ya..."
    show end033 with d5
    " "
    "Cultist" "it's being awfully quiet..."
    play sound "audio/howl.mp3"
    "*Wolf howling*"
    show end034 with d5
    "Cultist" "Was that a..?"
    scene Amarokintro with d5
    " "
    am "That looks heavy boys, I'll be taking it off your hands."
    Man "Gì cơ?"
    "Cultist" "You think we'll just give it to you?"
    am "I'm sorry."
    am "Did I give you the impression you had a choice?"

    stop music
    play sound "audio/growl.wav"
    scene black with flash
    " "
    jump start4
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
