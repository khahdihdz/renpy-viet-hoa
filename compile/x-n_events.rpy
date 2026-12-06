label predate:
    play sound "audio/tick.mp3"
    scene expression ("black.webp")
    with fade
    "One quick run later"
    show expression ("ndate2.webp")
    with dissolve
    play music "audio/songs/noOneKnows.mp3" fadein 2.0
    p "(Looks like [n] is already waiting for me.)"
    p "(She looks amazing!)"
    p "(Should I peek..?)"
    p "(No, I can't... I wouldn't be able to look her in the eye at all during the date...)"
    p "(But maybe after... Heh.)"
    p "(I should go shower quickly while everyone is frozen.)"

    scene eshower1 with fade
    p "(...)"
    show eshower2 with d5
    p "(Oh crap, Emily is in here!)"
    p "(Wait a minute... Emily is in here...)"
    menu:
        "Ngắm cô ấy":
            show eshower3 with d5
            p "(I could stare at her forever.)"
            show eshower4 with d5
            p "(Quite literally now that I can freeze time.)"
            show eshower5 with d5
            p "(God, I wish we could be more...)"
        "Đừng":
            p "Nah, I shouldn't. It wouldn't be right."
            " "
    scene eshower2 with d5
    p "(...)"
    p "(I'm a dumbass... Water doesn't flow when time is stopped...)"
    p "(I can't shower like this.)"
    p "(I guess I need to restart time... I should probably get back to the front door to avoid any weird questions.)"

    play sound "audio/tick.mp3"
    scene expression ("ndate.webp")
    with fade
    p "On."
    p "I'm home!"
    show expression ("ndate1.webp")
    with dissolve
    n "Right on time! I just finished getting ready!"

    menu:
        "Khen":
            $ n_love += 1

            show expression ("ndate3.webp")
            with dissolve
            p "You look incredible, mom!"
            show expression ("ndate5.webp")
            with dissolve
            n "Oh, you don't mean it!"
            show expression ("ndate6.webp")
            with dissolve
            m "Are you kidding me? He looks giddy as a 6 year-old on Christmas eve."
        "Đi chuẩn bị đây":
            show expression ("ndate3.webp")
            with dissolve
            p "I'll get ready and be back quick!"

    scene expression ("ndate7.webp")
    with dissolve
    e "What's going on? Why are you all dressed up, mom?"
    show expression ("ndate8.webp")
    with dissolve
    j "Did you finally meet someone?!"
    show expression ("ndate9.webp")
    with dissolve
    n "I'm going out with [p] tonight!"
    show expression ("ndate10.webp")
    with dissolve
    e "Whaaat!" (multiple=2)
    j "Whaaat!" (multiple=2)
    show expression ("ndate11.webp")
    with dissolve
    m "Like a date?"
    show expression ("ndate12.webp")
    with dissolve
    hide expression ("ndate11.webp")
    with dissolve
    n "I guess so!"
    hide expression ("ndate12.webp")
    with dissolve
    e "Whaaaaaaaat!" (multiple=2)
    j "Whaaaaaaaat!" (multiple=2)
    show expression ("ndate13.webp")
    with dissolve
    m "Jealous? You girls need to learn to share..."
    hide expression ("ndate13.webp")
    with dissolve
    e "Share?" (multiple=2)
    j "Jealous?" (multiple=2)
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
    " "
    p "(Hold on, were they both jealous?)"
    show expression ("ndate17.webp")
    with dissolve
    m "Go get ready before they start fighting over you."
    n "Someone's in high demand."
    scene expression ("black.webp")
    with fade
    "Getting ready"
    scene n1 with fade
    p "I'm ready!"
    show n2 with d5
    n "You look good sweetie!"
    n "It'll be nice to be able to go out with a handsome gentleman again."
    show n3 with d5
    p "Please, the good looking one here is clearly you."
    show n4 with d5
    n "*Giggle* You're too nice!"
    n "Where were you planning on taking me tonight?"
    hide n4 with d5
    p "(Crap I hadn't thought of that! What do I do...?)"
    p "(...)"
    p "(Right! [n] kept on talking about the art museum before coming to Walton! I should take her there!)"
    p "Well, I wanted to finally take you to Walton's Art and History museum!"
    show n4 with d5
    n "Really?! I thought you hated those types of places!"
    hide n4 with d5
    p "I'll be alright, if it makes you happy then I'm sure I'll have a good time too!"
    show n4 with d5
    n "Thank you [p]!"
    n "Let's go quick! I can't wait!"
    stop music fadeout 3.0

    show ndate18 with fade
    play ambient "audio/museumAmbience.mp3" fadein 2.0
    n "Wow it's just as beautiful as the pictures!"
    p "(And a little empty...)"
    p "(Although it is the middle of the week, I guess)"
    show ndate19 with d3
    p "I'm curious, what's so special about this museum that made you want to visit it so bad?"
    show ndate20 with d5
    n "Come on! I'll show you!"
    show ndate21 with d3
    n "This huge statue is the Winged Victory of Samothrace!"
    n "Not the original of course but that's not what matters, in and of itself it's a brilliantly made copy of it!"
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
    n "This shoe was dug up in Greece in perfect shape, but they carbon dated it to 3500 years ago!"
    n "500 years before goldsmithing was even invented!"
    n "Some people say they were the sandals worn by Nike herself, the ones in the legends."
    show ndate23 with d5
    p "Oh that makes more sense, I thought you were just obssessing over some shiny sandals!"
    p "That is kind of cool, I have to admit!"
    hide ndate23 with d5
    n "See! Museums can be cool too!"
    p "(Could this be an object of power then?)"
    p "(If Nike herself really wore these sandals...)"
    scene ndate24 with d3
    p "(It's worth a shot, I've got nothing to lose!)"
    stop ambient
    play sound "audio/tick.mp3"
    show ndate25
    hide ndate25 with dis
    p "Stop."
    p "Nothing?"

    play sound "audio/intenseMoment.mp3"
    show ndate26 with flash
    p "Oh crap!"
    show ndate27 with flash
    show ndate28 with flash
    show ndate29 with flash
    scene ndate24 with flash
    $ nikeSandalAbsorbed = True
    p "..."
    p "(I'm still conscious?)"
    p "(Where are the Norns?)"
    v "There's no use in being summoned every time you find an object of power you idiot."
    v "...Good job finding Nike's sandal kid."
    v "I'll never understand why she was so obssessed with her sandals, but it served its purpose."
    p "Wait so what power did I get?"
    "..."
    p "Hello?"
    "..."
    p "(Damn she's gone already...)"
    p "([s] was so nice, why is [v] such a bitch?)"
    show ndate30 with flash
    play sound "audio/thunder.mp3"

    v "I heard that!"
    p "I'm sorry!"
    show ndate31 with d3
    p "(I guess I'll figure it out eventually...)"
    show ndate32
    hide ndate32 with dis
    play ambient "audio/museumAmbience.mp3"
    play sound "audio/tick.mp3"
    p "On."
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


    scene ndate36 with d3
    n "Thanks for bringing me here sweetie, I had a lot of fun!"
    n "Let's go get some drinks and talk, it's been a while since we've had time for that."
    n "Well the talking part I mean, I've still never seen you drink yet."
    show ndate37 with d5
    p "Don't get too wasted, I don't want to have to carry you home like a sack of potatoes."
    show ndate38 with d5
    n "I should be telling you that!"
    show ndate39 with d5
    p "Is there a bar near here, though?"
    show ndate40 with d5
    n "Yeah, I saw a fancy looking place across the street from here."
    hide ndate40 with d5
    p "Perfect!"
    p "Ladies first."
    show ndate41 with d5
    n "How chivalrous, my little knight."
    stop ambient fadeout 2.0

    scene ndate42 with fade
    play music "audio/songs/IgotU.mp3"
    n "This lounge looks great!"
    n "How does a place like this even stay in business in such a small town?"
    show ndate43 with d5
    p "I don't know, this town has a lot of strangely big places for a place with so few people."
    show ndate44 with d5
    n "Maybe the Evermore festival is the reason why?"
    $ festivalTalk = True
    n "They must need a lot of place to house and entertain all the visitors they get."
    hide ndate44 with d5
    p "How have I never heard of this?"
    show ndate44 with d5
    n "You haven't?"
    hide ndate44 with d5
    p "Nope, not once."
    show ndate44 with d5
    n "You're often in your own world, or [p]land as you used to call it, you probably just didn't notice people talking about it."
    n "Or the giant billboard off the side of the road before you get to the countryside on your walk to school..."
    hide ndate44 with d5
    p "(I must be blind...)"
    show ndate45 with flash
    wai "Hi there!"
    p "Uhh..."
    wai "What can I get the lovely couple?"
    show ndate46 with d5
    n "Can you bring us a bottle of Grand Rouge?"
    p "(She didn't correct her?)"
    hide ndate46 with d5
    wai "Tất nhiên!"
    wai "I'll be back with a bottle and 2 glasses for you."
    hide ndate45 with flash
    p "(Why did she have a spotlight on her..?)"
    show ndate47 with d5
    n "I wanted to talk to you about what happened at school today, I completely forgot to ask you because I was too excited though..."
    n "Why were you excused from class, exactly?"
    show ndate48 with d5
    p "(I'm honestly surprised she forgot to ask about that.)"
    p "(She must have been way more excited than I expected.)"
    p "Well it's a long story..."
    hide ndate48 with d5
    n "Don't worry, we've got plenty of time."
    show ndate49 with flash
    show ndate50 with d3
    n "And wine!"
    n "Cảm ơn anh!"
    show ndate51 with d5
    wai "You're most welcome! If you need anything else, feel free to flag me down."
    scene ndate52 with dis
    n "You were saying?"
    show ndate53 with d3
    p "Someone came to visit me at school today."
    hide ndate53 with d3
    n "The girls told me that much, but who was it?"
    show ndate53 with d3
    p "[cam]."
    show ndate54 with d3
    n "[cam]?"
    show ndate55 with d3
    n "Wait... the [cam]!?"
    show ndate56 with d3
    p "Yep."
    hide ndate56 with d3
    n "But she's dead? How is this possible?!"
    show ndate56 with d3
    p "I thought the same thing, but I can guarantee it's her."
    p "She's the same yet a little different from before..."
    scene ndate57 with d3
    n "Sweetie... I saw the police reports from the incident..."
    n "[cam] didn't make it out of the house..."
    show ndate58 with d3
    p "Ý cậu là sao?"
    hide ndate58 with d3
    n "You probably don't remember this because you were in quite a state when this was going on..."
    n "But I had looked into adopting her if she was still alive, I couldn't adopt you and just leave her to fend for herself."
    n "She had lost everything, I didn't want to take you away from her too..."
    n "And seeing how you weren't able to speak, I thought maybe her presence would help"
    n "But in the hospital... they hadn't received any more patients from the fire."
    n "The remains of 3 people were found at the fire, they were unrecognizable, mostly ash and bone remnants, but one of them was in what was left of [cam]'s room, the other 2 were in her parents room"
    show ndate58 with d3
    p "(3 people? How is that possible if [cam] survived?)"
    p "But I saw her with my own eyes..."
    p "[cam] survived the fire and was adopted by a family in Walton, she's been here all along..."
    n "..."
    hide ndate58 with d3
    n "Something's strange about all this."
    scene ndate59 with d3
    n "I'm happy you guys were able to reconnect though, how did it go?"
    show ndate60 with d3
    p "It was great! It's weird though, we've been apart for so long and yet talking to her still felt natural, as if we were never really apart."
    hide ndate60 with d3
    n "I'm not surprised, you guys seem to have been very close back then."
    show ndate60 with d3
    p "I wanted to ask you though, do you mind if [cam] comes over to meet you guys tomorrow?"
    hide ndate60 with d3
    n "I'd like to meet her too!"
    show ndate60 with d3
    p "Perfect!"
    p "That's enough talking about me though, how are you doing?"
    scene ndate61 with d3
    n "Oh you know, same as usual."
    show ndate62 with d3
    p "Have you been sleeping well at night? Your situation really seems to be weighing on you, I'm worried for you."
    show ndate63 with d3
    n "Oh don't worry about that, I actually slept great last night because of you!"
    hide ndate63 with d3
    p "Ý cậu là sao?"
    show ndate63 with d3
    n "I rarely ever get to go out anymore and I don't get as many compliments as when I was younger."
    n "But somehow you still manage to make me feel beautiful and special."
    n "I've been looking forward to this all day."
    hide ndate63 with d3
    p "(I always thought she wrote off my compliments and thought I just said what she wanted to hear.)"
    p "I'm glad I could make you feel that way, [n]."

    menu:
        "Khen":
            p "I was looking forward to this too!"
            $ ndatec = True
            $ n_love += 2

            p "It's the first time I get to go on a date with a girl as beautiful as you."
            p "(Crap did I just call this a date?)"
            p "(I hope she doesn't think that's weird...)"
            show ndate64 with d3
            n "I- Uh-"
            n "Sorry..."
            n "I don't know why I'm so shy all of a sudden."
            n "This is some strong wine. *giggles*"
            show ndate65 with d3
            n "Yeah it's just the wine..."
            p "(It's nice to see her like this, it's kind of adorable actually.)"
        "Đừng đi quá xa":

            " "
    stop music fadeout 1.0
    scene black with fade
    play music "audio/songs/IgotUV.mp3"
    "[p] and [n] spend the rest of the night talking and enjoying each other's company."
    show ndate66 with dis
    n "So that's when I said \"pet the wall\" hahahah!"
    show ndate67 with dis
    p "\"Pet the wall\" hahaha, brilliant!"
    hide ndate67 with dis
    n "I know right!"
    show ndate68 with flash
    wai "Sorry to interrupt you guys but we're closing in 5 minutes, should I split the check for you two?"

    menu:
        "Tự trả đi":
            $ payed = True
            $ n_love += 2
            show ndate70 with d5
            p "Oh no, tonight is on me!"
            p "I can't have my lovely date pay for this."
            show ndate69 with d5
            n "Oh stop it with the cheesy talk... *Giggles*"
        "Để [n] trả":


            show ndate69 with d5
            n "I'll pay, don't worry!"

    scene ndate70 with d5
    p "We shouldn't drive like this, I'll call us a taxi."
    show ndate71 with d5
    n "Good boy, looks like I raised you right."
    show ndate72 with d5
    wai "Wait, what?"
    scene expression ("black.webp")
    with fade
    stop music fadeout 3.0
    " "
    play ambient "audio/inCar.mp3"
    show ndateend1 with fade
    stop ambient fadeout 3.0
    n "I didn't want this night to end, it was- it was a lot of fun [p]"
    show ndateend2 with d5
    p "Me too, it was nice spending some time alone with you."
    if payed and ndatec:
        jump NatalieSleep
    else:
        hide ndateend2 with d5
        n "It's getting late though..."
        n "G-Goodnight [p]!"
        show ndateend2 with d5
        p "Goodnight [n]!"
        jump SleepAlone


label NatalieSleep:
    n "..."
    scene ndateend3 with d5
    n "Pizza!"
    n "I need pizza, in me, now!"
    show ndateend4 with d5
    n "I need- I'm ordering- Shit!.. I'm getting pizza!"
    show ndateend5 with d5
    p "(I don't think I've ever seen her drunk, it's kind of funny.)"
    p "(I'm in no position to judge her anyways, I'm barely keeping my shit together.)"
    hide ndateend5 with d5
    n "I ordered on TuberFeasts, it'll be here soon!"
    show ndateend5 with d5
    p "Great!"
    show ndateend6 with d5
    play music "audio/songs/wasted.mp3"
    n "Make your way to my room big boy, we're watching a movie."
    show ndateend7 with d5
    p "Oh uh, ok!"
    p "(Watching a movie in bed together?)"
    p "(This night is getting interesting.)"

    scene nbed1 with fade
    n "Ahhh finally I can get out of this dress!"
    show nbed2 with d5
    p "In front of me? Are you sure?"
    show nbed3 with d5
    n "It's fine."

    show nbed4 with d5
    n "Besides, I like the way you look at me."
    show nbed5 with d5
    p "(So she noticed.)"
    p "I tried not to stare too hard tonight, but your dress really complimented your figure."

    hide nbed5 with d5
    n "It's alright, I like making things hard."
    p "(So that's where [m] gets it from...)"
    n "Well what are you waiting for? Get comfortable and join me!"
    p "(I never thought [n] of all people would ask me to get undressed.)"
    play sound "audio/clothes2.mp3"

    scene nbed6 with fade

    n "..."

    show nbed7 with d3
    n "..."
    p "(And she's shy again... How can she be such a perfect mix of [m] and [j]?)"
    p "(She really does look incredible though!)"

    show nbed9 with d3
    p "(I wonder if any of the girls will have them grow as big as hers.)"

label Natalie_Preblow:
    scene nbed10 with d3
    n "You... You can touch if you want."
    show nbed11 with d5
    p "Gì cơ?"
    show nbed12 with d5
    n "I've seen how you look at them. If it'll make you happy, you can touch them."

    menu:
        "Chạm vào chúng":
            $ ntouch = True
            $ n_love += 1

            show nbed13 with d5
            p "O-okay!"
            p "(Holy shit! How is this happening!)"
            scene nbed15 with d5
            n "*Soft moan*"
            n "Do you want to... see them?"
            menu:
                "Có!":
                    show nbed17 with d5
                    p "Có!"
                    jump Ntits
                "Không":


                    $ Natalie_Path = False
                    show nbed16 with d5
                    n "Ok..."
                    jump PizzaIsHere
        "Đừng chạm":
            $ Natalie_Path = False
            hide nbed12 with d5
            p "I don't think that's such a good idea, we're pretty drunk right now."
            show nbed12 with d5
            n "Alright..."
            jump PizzaIsHere
label Ntits:
    show nbed18 with d5
    n "Don't be shy."
    show nbed19 with d5
    show nbed20 with d5
    hide nbed20 with d5
    show nbed20 with d5
    hide nbed20 with d5
    show nbed20 with d5
    p "(This is a dream come true!)"
    hide nbed20 with d5
    show nbed20 with d5
    hide nbed20 with d5
    show nbed20 with d5
    p "You're beautiful [n]!"
    hide nbed20 with d5
    show nbed20 with d5
    p "I wish I could do this every day."
    hide nbed20 with d5
    show nbed20 with d5
    hide nbed20 with d5
    show nbed20 with d5
    show nbed21 with d3
    n "*Moaning*"
    hide nbed21 with d3
    hide nbed20 with d5
    show nbed20 with d5
    hide nbed20 with d5
    show nbed20 with d5
    show nbed21 with d3
    n "mmmmhmm."
    hide nbed 21 with d3
    hide nbed20 with d5
    show nbed20 with d5
    hide nbed20 with d5
    show nbed20 with d5
    p "(She really likes having her breasts played with!)"
    p "(Maybe I could push it a little further, she did say to do what I want...)"
    play sound "audio/cellPhone.mp3"
    scene nbed18 with flash
    n "The pizza is here."
    p "(Shit! Why now!)"

    show nbed25 with d3
    n "I'm not too hungry anymore though so I'll put it in the fridge for tomorrow."
    p "Oh ok, are you sure?"
    show nbed45 with d5
    n "Ya I'm pretty tired, you should head to bed, I think we've done enough tonight."
    n "Thank you for coming out with me though, I don't know why I was ever looking for a man when I already have you."
    n "Goodnight sweetie."
    $ renpy.end_replay()
    p "I'm glad you had a good time too, goodnight [n]."
    p "(Maybe there's potential for the future then?)"
    jump SleepAlone

















































































































label PizzaIsHere:
    play sound "audio/cellPhone.mp3"

    scene nbed44 with d5
    n "Oh the pizza is here."
    n "I'm not too hungry anymore though so I'll put it in the fridge for tomorrow."
    p "Oh ok, are you sure?"
    show nbed45 with d5
    n "Ya I'm pretty tired, you should head to bed, goodnight sweetie!"
    p "Goodnight [n]!"

label SleepAlone:
    play sound "audio/door.mp3"
    stop music fadeout 1.0
    scene anig with fade
    play sound "audio/clothes2.mp3"
    " "
    p "(Tonight was interesting, I'm glad I could make [n] feel better though!)"
    play sound "audio/snore.mp3"
    p "(I'm exhausted, I should- *Snoring*)"
    scene expression ("black.webp")
    with fade
    jump DreamFlashback


label widowKeptWalking:
    scene natcostume5
    n "[p]?"
    show natcostume6
    p "Huh?"
    p "I thought you were working today?"
    jump natalieFestival


label widowCheckHerOut:
    scene natcostume4
    $ n_love += 1
    p "(Her ass is huge!)"
    p "(And those tits! I wish I could just grab them!)"
    p "(They look a little familiar...)"
    show natcostume10 with hpunch
    n "[p]?"
    show natcostume9 with d3
    p "Huh? Mom?"

    if Natalie_path:
        show natcostume12
        n "Hmm, is my little boy checking out his mommy?"

        menu:
            "Có":
                $ n_love += 1
                show natcostume11 with d5
                p "How could I not, I hope you don't mind."
                hide natcostume11 with d3
                n "I don't mind, you can check me out all you want, it makes me happy."
                show natcostume11 with d3
                p "Well, I guess you'll never have a sad day in your life again then."
                hide natcostume11 with d3

                n "*Khúc khích*"
            "Gì? Không!":

                show natcostume11 with d3
                p "I definitely wasn't, I was just curious what the costume was made of."
                hide natcostume11 with d3
                n "Sure you were. That's too bad though, It would have made me happy if you were."
                show natcostume11 with d3
                p "(Maybe I should be more direct in my approach to her from now on.)"
    else:

        show natcostume12 with d5
        n "Were you checking me out?"
        show natcostume11 with d3
        p "What? Uhh, I-"
        hide natcostume11 with d3
        n "I understand that you're a young man full of desires but you can't check me out like that [p]!"
        n "It's innapropriate."
        show natcostume11 with d3
        p "Right, I'm sorry mom. Thanks for being so understanding though."
        hide natcostume11 with d3
        n "Don't worry about it sweety."
    scene natcostume11 with d3
    p "What are you doing here though? I thought you were working today?"
    jump natalieFestival

label widowSpanked:
    scene natcostume7
    p "(This is a terrible idea... Well fuck it, worst case I'll just freeze time and run away.)"
    p "(I just can't resist that ass anymore.)"

    show natcostume8 with hpunch
    play sound "audio/slap.mp3"
    "Woman" "AAAAH!"
    show natcostume9

    p "(Oh shit! It's [n]! I have to play it cool.)"
    p "Hey mom!"
    show natcostume10 with d3
    n "[p]? You scared me! What was that for?"

    if Natalie_path:
        show natcostume11 with d3
        p "(Things have been going well in my relationship with mom, I can probably just act like I knew it was her.)"
        p "I saw you standing there and wanted to give you a little suprise."
        show natcostume12 with d3
        n "That was more than a little surprise it still stings!"
        $ n_love += 3
        n "But... It did feel kind of good."
        hide natcostume12 with d3
        p "You liked it? So you wouldn't mind if I did it again?"
        show natcostume12 with d3
        n "I wouldn't mind, but maybe not right now... I'm still sore."
        n "(I can't believe my little boy is so strong now, his slap was surprisingly strong.)"
        hide natcostume12 with d3
    else:
        show natcostume11 with d3
        p "I just wanted to surprise you a little."
        p "You're a cop, so I gotta do my part in keeping the police force on their toes."
        p "(Yes, that's a perfectly reasonable explanation.)"
        show natcostume12 with d3
        n "Mhmm, let's just pretend this never happened."
        hide natcostume12 with d3
        p "Probably a good idea."

    p "Anyways what are you doing here? I thought you were working today?"

    jump natalieFestival
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
