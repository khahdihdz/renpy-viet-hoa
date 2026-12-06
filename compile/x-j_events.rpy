
label Jessie_Masturbation:
    play sound "audio/door.mp3"
    scene expression ("jm.webp")
    with fade
    j "(Ahhh, I didn't realize having my hair up was putting so much pressure on my scalp.)"
    show expression ("jm1.webp")
    j "(I don't have too much homework, I should be able to get this done quickly.)"
    show expression ("jhs33.webp")
    with flash
    j "(I want you to be mine, I always have...)"
    show expression ("jm2.webp")
    with flash
    play music "audio/songs/nostalgic_sad.mp3" fadein 3.0
    j "(Why can't I focus on anything?)"
    j "(Why does that moment keep popping into my head..?)"
    j "(Why am I warm down there.)"
    j "(Am I?...)"
    j "(No [p] is my brother, that would be wrong.)"
    j "(Besides, he wouldn't want me...)"
    j "(We all know his favourite is Emily...)"
    show expression ("jm3.webp")
    with dissolve
    j "(What do I have that he would even want...)"
    j "(I'm just the little sister, a side character in his life.)"
    scene expression ("jhs31.webp")
    with flash
    p "If I'm being honest, you have one of the best asses I've ever seen."
    show expression ("jm4.webp")
    with flash
    j "(But wait...)"
    j "(Why else would he say that and get hard while hugging me?)"
    show expression ("jm5.webp")
    j "Hah...."
    scene expression ("jm6.webp")
    with dissolve
    j "(I can't take it anymore, I need to do it!)"
    show expression ("jm7.webp")
    j "(He's my brother though is it ok to think of him like that?)"
    show expression ("jm8.webp")
    j "(It's ok, he'll never find out.)"
    scene expression ("jm9.webp")
    j "(It'll be my little secret...)"
    show expression ("jm10.webp")
    j "Ahhh...."
    show expression ("jm11.webp")
    j "Ahhh...."
    scene expression ("jm12.webp")
    j "Ahhh...."
    scene jm1 with d5
    with dissolve
    j "Ahhh...."

    j "more..."
    j "Please..."
    j "[p]..."
    j "Aahh right there..."
    scene expression ("jm13.webp")


    j "Oh god..."
    scene expression ("jm14.webp")
    j "Deeper..."
    scene jm2 with dis
    j "Yes yes yes yes!"


    j "Fuck me ahhh..."
    j "Yes [p]!"
    j "Harder!"
    scene expression ("jm15.webp")

    j "AHHHHH!"
    j "*Heavy breathing*"
    show expression ("jm16.webp")
    j "[p]..."
    stop music fadeout 3.0
    $ renpy.end_replay()
    show expression ("black.webp")
    with fade
    " "

    jump Return_home



label Aria_Jessie_Beach:
    play sound "audio/door.mp3"
    play ambient "audio/outside.mp3" fadein 2.0

    scene expression ("ajb.webp")
    with fade
    j "You'll see, the beach is beautiful!"
    j "Last time we went, no one was there! We had it all to ourselves!"
    show expression ("ajb1.webp")
    with dissolve
    a "It does sound like a nice place. I can't wait to see it for myself."
    show expression ("ajb2.webp")
    with dissolve
    a "Thanks for coming too [p], it'll be a fun way to get to know each other more."
    menu:
        "Đồng ý":
            $ a_love += 1
            $ j_love += 1
            scene expression ("ajb3.webp")
            with dissolve

            p "Yeah, I love going to the beach! It'll be fun!"
            show expression ("ajb4.webp")
            with dissolve
            j "It's great!"
        "Chỉ đi cùng thôi":


            scene expression ("ajb5.webp")
            with dissolve
            p "I'm just coming along to guide you guys there."
            $ j_love -= 1
            $ a_love -= 1

            show expression ("ajb6.webp")
            with dissolve
            j "Come on [p], be nice!"

            show expression ("ajb7.webp")
            with dissolve
            a "..."
    p "The beach should be just up ahead, we're almost there."
    stop ambient fadeout 1.0
    scene expression ("ajb8.webp")
    with fade
    play ambient "audio/waves.mp3" fadein 1.0
    a "Wow you weren't kidding! This place is beautiful!"
    show expression ("ajb9.webp")
    with dissolve
    j "Isn't it?"
    j "It's just like last time! Empty and just for us!"
    j "What should we do first?"

    menu:
        "Làm gì tùy bạn":
            $ a_love -= 1

            $ Aria_path = False
            show expression ("ajb10.webp")
            with dissolve
            p "You girls can do what you want, I'm gonna relax on the beach."
            show expression ("ajb11.webp")
            with dissolve
            j "Well you're boring..."

            jump Aria_Jessie_Beach_Clothed
        "Như lần trước":

            scene expression ("ajb12.webp")
            with dissolve
            p "We could do what we did last time, [j]."
            show expression ("ajb13.webp")
            with dissolve
            a "What did you do last time?"
            show expression ("ajb14.webp")
            with dissolve
            j "That could be fun!"
            j "Only if [a] is comfortable with it though."
            show expression ("ajb15.webp")
            with dissolve
            a "What is it?"
            hide expression ("ajb15.webp")
            with dissolve
            j "We went skinny dipping!"

            if a_love > 2:
                $ a_love += 2
                jump Aria_Jessie_Skinny_Dip
            scene expression ("ajb16.webp")
            with dissolve
            a "That could be fun but I don't feel comfortable doing that yet, I don't know you guys enough."
            a "And it's embarrassing."
            show expression ("ajb17.webp")
            with dissolve
            j "Don't worry, we don't have to if you don't want to!"
            a "Cảm ơn anh."
            scene expression ("ajb47.webp")
            with fade
            " "
            p "(Would she have been willing to go skinny dipping if I had been a little nicer?)"
            show expression ("ajb48.webp")
            with dissolve
            p "(I guess I'll never know.)"
            show expression ("ajb49.webp")
            with dissolve
            p "(Feels like a missed opportunity though.)"
            scene expression ("ajb50.webp")
            with dissolve
            a "Thanks for bringing me here guys!"
            a "It was nice!"
            show expression ("ajb51.webp")
            with dissolve
            j "No problem! That's what friends are for!"
            hide expression ("ajb51.webp")
            with dissolve
            a "Still, you guys have done more for me than anyone else right now, it means a lot."
            show expression ("ajb51.webp")
            with dissolve
            j "Don't worry about it!"
            $ a_love += 1

            show expression ("ajb52.webp")
            with dissolve
            a "And thank you for coming in the water with us [p]!"
            show expression ("ajb53.webp")
            with dissolve
            p "No problem, I couldn't let you guys have all the fun!"
            p "(But I kinda wish we could have had more fun...)"
            jump Jessie_Aria_Going_Home

label Aria_Jessie_Beach_Clothed:
    scene expression ("ajb17.webp")
    with dissolve
    j "Let's go in the water, it'll be refreshing!"
    show expression ("ajb18.webp")
    with dissolve
    a "Alright, I'll follow you."

    scene expression ("ajb54.webp")
    with fade
    p "(Well this is boring.)"
    show expression ("ajb55.webp")
    with fade
    p "(I probably should have gone in with them.)"
    show expression ("ajb56.webp")
    with dissolve
    p "(Oh well, I'll just wait until they're done.)"
    jump Jessie_Aria_Going_Home

label Aria_Jessie_Skinny_Dip:
    scene expression ("ajb13.webp")
    with dissolve
    a "That could be fun!"
    a "I've never tried it before!"
    show expression ("ajb14.webp")
    with dissolve
    j "It's really fun! I never felt as free as when we did it last time!"
    show expression ("ajb12.webp")
    with dissolve
    p "We didn't do IT, but I get what you mean."
    show expression ("ajb19.webp")
    with dissolve
    j "You idiot, don't make weird jokes when we're about to get naked!"
    show expression ("ajb20.webp")
    with dissolve
    p "Hahah sorry it was too easy."
    show expression ("ajb21.webp")
    with dissolve
    a "It's ok, it helps lighten the mood."
    show expression ("ajb22.webp")
    with dissolve
    a "..."
    show expression ("ajb23.webp")
    with dissolve
    a "Vậy..."
    a "Do we just get naked?"
    show expression ("ajb24.webp")
    with dissolve
    j "Yup, pretty much, I can go first if you're shy."
    hide expression ("ajb24.webp")
    with dissolve
    a "I'll just get naked at the same time as you guys, I guess."

    scene expression ("ajb25.webp")
    with fade
    a "You weren't kidding, this really is freeing!"
    show expression ("ajb26.webp")
    with dissolve
    j "See?"
    show expression ("ajb27.webp")
    with dissolve
    a "It's a little embarrassing with your brother though..."
    show expression ("ajb28.webp")
    with dissolve
    p "Don't worry about me, I'm naked in front of two beautiful girls."
    p "If anyone should be embarrassed, it's me."
    show expression ("ajb29.webp")
    j "Oh stop it!"
    show expression ("ajb30.webp")
    a "*Khúc khích*"
    show expression ("ajb31.webp")
    j "Let's go in the water now, I'm getting impatient."
    show expression ("ajb32.webp")
    with dissolve
    a "Ya let's go!"
    scene expression ("ajb33.webp")
    with fade
    " "
    show expression ("ajb34.webp")
    with dissolve
    " "
    show expression ("ajb35.webp")
    with dissolve
    " "
    show expression ("ajb36.webp")
    with dissolve
    " "
    show expression ("ajb37.webp")
    with dissolve
    " "
    scene expression ("ajb38.webp")
    with fade
    a "This was so fun!"
    a "It's getting late though, we should probably go back home before it's dark."
    show expression ("ajb39.webp")
    with dissolve
    j "I'm glad you had fun!"
    show expression ("ajb40.webp")
    with dissolve
    a "Clearly [p] is having fun too."
    p "Gì cơ?"
    show expression ("ajb41.webp")
    p "Oh shit, again?"
    scene expression ("ajb42.webp")
    a "Wait, so this happened last time?"
    show expression ("ajb43.webp")
    with dissolve
    j "Yup...He tends to get a little excited."
    p "Well I-"

    show expression ("ajb44.webp")
    with dissolve
    a "It's ok don't worry, I'll just take it as a compliment."
    p "(As you should...)"
    show expression ("ajb45.webp")
    with dissolve
    j "Don't get weird guys, we gotta go."
    show expression ("ajb46.webp")
    with dissolve
    p "I wasn't getting weird."
    hide expression ("ajb46.webp")
    with dissolve
    j "No but your dick was."
    show expression ("ajb46.webp")
    with dissolve
    p "Fair enough."
    hide expression ("ajb46.webp")
    with dissolve
    j "Come on, lets get dressed and get going."

    scene expression ("ajb44.webp")
    with dissolve
    " "
    $ renpy.end_replay()

label Jessie_Aria_Going_Home:
    stop ambient fadeout 2.0
    scene expression ("ajbbh.webp")
    with fade
    j "Do you think you'll go to school tomorrow [a]?"
    show expression ("ajbbh1.webp")
    with dissolve
    play ambient "audio/outside.mp3" fadein 1.0
    a "I doubt it, you guys have helped me feel better but I don't feel ready to go back yet when this is all still fresh..."
    menu:
        "Đừng nghỉ học nhiều quá":

            show expression ("ajbbh2.webp")
            with dissolve
            $ a_love -= 2

            p "Don't miss too much school, you'll fall behind."
            show expression ("ajbbh3.webp")
            with dissolve
            a "I know but I can't focus like this."
            show expression ("ajbbh4.webp")
            with dissolve
            j "It's ok, take the time you need."
        "Cứ từ từ":
            $ a_love += 2

            show expression ("ajbbh5.webp")
            with dissolve
            p "Take all the time you need, your mental health is more important than a few grades."
            show expression ("ajbbh6.webp")
            with dissolve
            j "I agree!"
            show expression ("ajbbh7.webp")
            with dissolve
            a "Thanks guys, that's probably what I'll do."
    scene expression ("ajbbh8.webp")
    p "What are you guys gonna do when you get back home?"
    show expression ("ajbbh9.webp")
    with dissolve
    a "We were planning on watching a movie, you?"
    hide expression ("ajbbh9.webp")
    with dissolve
    p "I'm gonna study for a bit and go to bed."
    show expression ("ajbbh9.webp")
    with dissolve
    a "You already have tests?"
    hide expression ("ajbbh9.webp")
    with dissolve
    p "Uhh, yeah, our teacher can be rough."
    p "For context, he threatened a student with a pickaxe this morning."
    show expression ("ajbbh10.webp")
    with dissolve
    j "Gì cơ?"
    scene expression ("ajbbh11.webp")
    p "He can be a little wild."
    p "I think I'm on his good side at least so I should be ok."
    show expression ("ajbbh12.webp")
    with dissolve
    j "[e] too I hope?"
    hide expression ("ajbbh12.webp")
    with dissolve
    p "Ya don't worry, he seems to like our family."
    show expression ("ajbbh12.webp")
    with dissolve
    j "At least."
    hide expression ("ajbbh12.webp")
    with dissolve
    j "..."
    show expression ("ajbbh12.webp")
    with dissolve
    j "Are we almost home yet?"
    show expression ("ajbbh13.webp")
    with dissolve
    p "Ya just up the street to the right."
    hide expression ("ajbbh13.webp")
    with dissolve
    j "Alright, well good luck studying tonight!"
    show expression ("ajbbh14.webp")
    a "Good luck!"
    p "Cảm ơn anh."
    stop ambient fadeout 2.0

    jump Melanie_Study_Start

label Jessie_Shower:
    scene jsho3 with fade
    play sound "audio/door.mp3"
    play music "audio/songs/sexysex.mp3"
    p "Oh shit sorry [j]!"
    show jsho4 with d5
    j "It's fine, I told you to come in."
    j "Besides, this is the same as when we go to the beach!"
    show jsho5 with d5
    p "(She's getting really comfortable being naked around me...)"
    p "(Not that it bothers me.)"
    p "I guess you have a point."
    hide jsho5 with d5
    j "I was about to take a shower too so I figured we could take it together to save time... And water!"
    show jsho5 with d5
    p "That's a great idea!"
    p "(I should have thought of that before...)"
    hide jsho5 with d5
    j "Yay! Let's go, get undressed [p]!"
    j "I'll start the shower!"
    show jsho6 with d3
    " "
    show jsho7 with dis
    play ambient "audio/shower.mp3"
    j "You coming?"
    show jsho8 with d5
    p "Yeah, I'm ready!"
    scene jsho10 with fade
    " "
    show jsho9 with d5


    j "Could..."
    j "You..."
    j "Wash my back please..?"
    menu:
        "Tất nhiên!":
            hide jsho9 with d5
            p "Tất nhiên!"
            show jsho9 with d5
            j "Thanks [p]!"

            scene jsho14 with d5
            " "
            show jsho15 with d5
            " "
            show jsho16 with d5
            " "
            show jsho17 with d5
            p "Your skin is so soft [j]."
            show jsho18 with d5
            j "*Khúc khích*"
            show jsho19 with d5
            p "(And she's so squishy, her arms are like marshmallows...)"
            show jsho20 with d5
            p "(Her ass must feel amazing!)"
            p "(She probably wouldn't mind if I touched it... Would she?)"
            menu:
                "Làm đi":
                    jump JessieShowerHandy
                "Không":

                    p "(I shouldn't, that's inappropriate, she's my little sister!)"
                    scene jsho13 with dis
                    j "Thanks [p]!"

                    show jsho9 with fade
                    j "I'm done, I'll go dry off and get changed."
                    show jsho10 with d5
                    hide jsho9
                    p "I'll be done soon, you hogged the soap the entire time!"
                    hide jsho10 with d5
                    j "Ladies first!"

                    jump CamillaIsHere
        "Không":
            show jsho12 with d5
            p "No."
            p "You're full of sweat, that would be nasty."
            scene jsho11 with d5
            j "Ok..."
            show jsho9 with fade
            j "I'm done, I'll go dry off and get changed."
            show jsho10 with d5
            hide jsho9
            p "I'll be done soon, you hogged the soap the entire time!"
            hide jsho10 with d5
            j "Ladies first!"

            jump CamillaIsHere

label JessieShowerHandy:
    p "(If I wash her lower back and continue to her butt, maybe she won't mind?)"
    p "(It's worth a try.)"
    scene jsho21 with d5
    " "
    show jsho24 with d5
    " "
    j "mmmmm..."
    show jsho25 with d5

    " "
    show jsho26 with d5
    " "


    show jsho23 with d5
    p "(It feels incredible!)"
    p "(She has the perfect amount of muscles and fat, it's so satisfying to touch!)"
    scene jsho27 with d5
    j "Does it... feel good?"
    show jsho28 with d5
    p "It doesn't feel good."
    p "It feels incredible!"
    hide jsho28 with d5
    j "*Khúc khích*"
    j "I guess you weren't lying when you told me it was one of the best asses you've ever seen."
    show jsho29 with d5
    p "Why would I lie about that to you?"
    show jsho30 with d5
    j "To make me feel better, maybe?"
    hide jsho30 with d5
    p "I wouldn't lie to make you feel better."
    p "Besides, I don't even have to lie about that."

    show jsho31 with d5
    j "You know [p]..."
    j "Ever since I saw..."
    show jsho32 with d5
    j "...That, at the beach."
    hide jsho32 with d5
    j "I've been really curious about it, it's the first one I've ever seen..."
    scene jsho33 with d5
    p "You've never seen one before?"
    show jsho34 with d5
    j "No, I've always been too shy when guys flirt with me and I rarely ever get interested in anyone..."
    show jsho35 with d5
    j "Can I... touch it?"
    j "You know, for science?"
    show jsho36 with d5
    p "(Did she just ask if she could touch my dick?)"
    p "(Should I let her?)"
    menu:
        "Chắc chắn rồi":
            p "Uhmm, sure."
        "Không":

            p "What the fuck? No!"
            scene jsho11 with d5
            j "Ok..."
            show jsho9 with fade
            j "I'm done, I'll go dry off and get changed."
            show jsho10 with d5
            hide jsho9
            p "I'll be done soon, you hogged the soap the entire time!"
            hide jsho10 with d5
            j "Ladies first!"

            jump CamillaIsHere

    scene jsho37 with d5
    p "You know, for science!"
    p "It'll be a good learning experience for you! Besides, I'm already hard from being naked with you."

label jessieDickTouch:
    show jsho38 with dis
    j "So... how should I touch it?"
    show jsho39 with d5
    p "You can hold onto it like a stick, just make sure to be gentle or it'll hurt."
    show jsho40 with d5
    j "Like this?"
    show jsho41 with d5
    p "That's perfect."
    scene jsho42 with d5
    j "Does it hurt if I touch your balls? I know it hurts to get hit there."
    show jsho43 with d5
    p "No, it's sensitive but as long as you don't yank on them or squeeze them, it's ok."
    show jsho44 with d5
    j "..."
    show jsho45 with d5
    j "It doesn't feel like what I expected."
    j "It feels nice though."
    show jsho46 with d5
    p "For me too..."
    show jsho47 with d5

    " "
    scene jsho48 with d5
    j "Alright *Nervous laughter*, well I'm done showering, I'll see you later, bye [p]!"
    show jsho49 with d5
    p "(Shit, I thought this was going somewhere...)"

    stop ambient fadeout 2.0
    stop music fadeout 2.0
    play sound "audio/door.mp3"
    show jsho50 with d5
    j "(Oh my god oh my god oh my gooood!)"
    show jsho51 with d5
    j "(I- I- I touched it!)"
    show jsho52 with d5
    j "(Maybe...)"
    j "(...)"
    j "(Would he like it..?)"
    $ renpy.end_replay()
    jump CamillaIsHere


label jessieChanging:

    scene black with fade
    pause 1.0
    show jcc10 with fade
    j "Oh, you're here! Umm, tada!"
    j "You should have warned me you were coming in so I could do a proper reveal with all the accessories..."
    show jcc11 with d3
    p "Bah, it amounts to the same thing. The costume looks pretty great though!"
    hide jcc11 with d3
    j "I know right! I just feel like it's a bit generic being a random nameless pirate."
    show jcc11 with d3
    p "That's a good point actually. While the quality of the costume is undeniably great, the costume itself doesn't really stand out much."
    hide jcc11 with d3
    j "I think I know just the right costume to wear if I want to stand out!"
    j "Turn around while I change!"
    if Jessie_path:
        show jcc11 with d3
        p "Come on, aren't we past this?"
        show jcc12 with d3
        j "Well yes, but I just don't want to ruin the surprise!"
    scene black with fade
    p "Alright I'll close my eyes and wait a bit."
    j "Thanks!"
    p "(I wonder what her costume is? She said she would stand out in it, who could it be?)"
    p "(Godzilla? No, that would be strange... Maybe Ranni? The second set of arms could be held by strings.)"
    j "*Grunt* I hope you aren't busy this morning [p], I think this is gonna take a while."
    p "Nah, I didn't have any plans today, it's all good."
    p "(Although I hope I don't spend my entire morning with my eyes closed...)"
    j "I can't wait to see [a]'s costume! She won't tell me what it is but she said I'm gonna love it!"
    show ariasad with fade
    p "How is she by the way? I haven't asked her about it to avoid reminding her of what happened, but is she dealing with her brother's passing well?"
    j "She's doing pretty good all things considered, she's still devastated by his passing but she's starting to move forward a bit more in her grieving."
    j "It's not easy though. I kind of remember how I felt when my dad passed away, I felt like my world was ending but at least I was young so most of my memories are hazy."
    j "I can't imagine what it must be like to lose a brother like this..."
    j "If I was in her shoes and had lost you, I don't know how I'd ever be able to cope..."
    j "Promise me you won't die, [p]."
    p "I won't, you don't have to worry about that. Promise me you'll stay safe too!"
    scene black with fade
    j "Of course! I'm always playing video games anyways, I rarely leave my room to face the dangers of this world hehehe!"
    j "Anyways, you can look now!"
    show jcc13 with fade
    p "Holy shit, no wonder it was taking you forever to get changed!"
    show jcc14 with d3
    j "Do you like it?"
    hide jcc14 with d3
    p "I love it! Where did you even find such a good Mercy costume?"
    show jcc14 with d3
    j "Bed, Bath and Beyond!"
    hide jcc14 with d3
    p "Gì cơ?"
    show jcc14 with d3
    j "Yep! They have all sorts of things in the beyond section, it's kind of crazy. The costume is really comfy too!"
    hide jcc14 with d3
    p "That's good, it sure doesn't look comfy but if it is then that's a plus!"
    p "So far, this is the best one!"
    show jcc14 with d3
    j "Yay! Close your eyes now, I'll try on the next one!"
    scene black with fade
    p "(That one's gonna be hard to beat, it looked amazing on her!)"
    p "The wings on the Mercy costume could become an issue though, you'll probably knock all sorts of stuff o-"
    "*Crash*"
    j "Yeaaah, you might be right about that. The next one won't take up a lot of room, it's a lot simpler!"
    p "Can't wait to see it!"
    j "Shouldn't be much longer now... Alright you can turn around!"
    show jcc15 with fade
    p "Woah is that a Ciri cosplay?"
    show jcc16 with d3
    j "It is! I just beat the Witcher and I knew I had to try out this costume!"
    show jcc17 with d3
    p "You look great in that costume!"
    hide jcc17 with d3
    j "You think so?"
    show jcc17 with d3
    p "I do, personally I find it to be on par with the Mercy costume but it's probably a lot easier to get around in this one!"
    p "Just be careful where you swing that!"
    hide jcc17 with d3
    j "I will, I will."
    j "Turn around now, I'll try on the last costume."
    scene black with fade
    p "Alright."
    j "I think I'm gonna go with the Ciri costume but I'll try this one on anyways just to see!"
    p "What about the Mercy costume?"
    j "I really like it, but there's no way I'll be able to go an entire night without knocking out a kid with those wings."
    p "Fair point."
    p "Have you thought of going as Triss from the Witcher instead? I don't know if you can get the robe on time but if you can, you'd look the part like her than if you're Ciri."
    j "Hmm, that's an interesting idea actually. I might do just that, if I can find it of course! Since you haven't seen me in it yet, it would also keep a bit of surprise for the festival! Hihi"
    p "(Seeing her in Triss' dress would be quite something...)"
    j "This one was really easy to put on! There's a lot less... fabric... than I expected though..."
    p "I can turn around?"
    j "Umm yes, you can take a look!"
    show jcc18 with fade
    j "Look at me! I'm mom! *Giggling*"
    p "(Ahh, the classic slutty police costume, if only [n] dressed like this...)"
    show jcc19 with d3
    p "That's... really nice."
    p "(It's actually pretty hot, it shows off all her curves.)"
    p "(She's always had some really incredible legs)."
    p "It's a little too... sexy to wear casually as a costume, though don't you think?"

    if Jessie_path:
        "The following scene contains roleplay that leans a litle bit into femdom, would you like to allow it to happen?"
        menu:
            "Có":
                $ femdomEnabled = True
                jump JessiePoliceTease
            "Không":
                "Femdom disabled"
    show jcc20 with d3
    j "Yeah I think so too... The packaging didn't seem this skimpy honestly."
    j "I've made up my mind then! If I can find a Triss costume, I'll do that! If I can't, then I'm gonna wear the Ciri costume for the festival! Thanks for helping me figure this out [p]!"
    show jcc21 with d3
    p "No problem! You know I'm here whenever you need anything."
    hide jcc21 with d3
    j "Thank you, I'm gonna get ready for school now though."
    show jcc21 with d3
    p "I should probably do the same."
    jump backToKitchen


label JessiePoliceTease:
    scene jcc20 with d3
    j "Maybe you're right..."
    j "..."
    show jcc22 with d3
    j "Put your hands where I can see them! You're under arrest!"
    show jcc23 with d3
    p "I'm under what now? What's gotten into you?"
    hide jcc23 with d3
    j "You have the right to remain silent! Anything you say can and will be held against you!"
    show jcc23 with d3
    p "What if I said your ass?"
    show jcc24 with d3
    j "*Visibly flustered* I- I ask the questions here!"
    p "(Do I play along with this?)"
    stop music fadeout 3.0 
    menu:
        "Diễn theo":
            play music "audio/songs/sexDrumBeat.mp3"
            p "(Alright let me see where this goes.)"
            j "Hands behind your back young man and turn around!"
        "Đừng":


            p "Bahh, I don't have time for this."
            show jcc25 with d3
            j "Wait!"
            show jcc26 with d3
            j "*Sighs*"


            $ renpy.end_replay()
            jump backToKitchen

    scene jcc27
    p "(She just handcuffed me!)"
    p "(I mean, I can break these in a second but that would ruin the fun. What is she even planning to do?)"
    j "Now get on the bed!"
    show jcc28 with d3
    j "Smart man."
    show jcc29 with d3
    p "Can I at least know why I'm being arrested?"
    show jcc30 with d3
    j "Did I tell you you can speak?!"
    hide jcc30 with d3
    p "..."
    show jcc30 with d3
    j "When I ask you a question, you answer me!"
    hide jcc30 with d3
    p "I-"
    show jcc30 with d3
    j "Shut it, criminal!"
    show jcc31 with d3
    show jcc32 with hpunch

    p "(Jesus fucking Christ she's really getting into this!)"
    show jcc33 with d3
    j "Yes, I've caught the suspect. I don't see any signs of a weapon though, are you su-"
    show jcc34
    j "Oh, oh I see."
    hide jcc33
    j "In his pants you say? If you insist, but I will take no pleasure in this."
    p "(A weapon? Does she mean my dick?)"
    show jcc35
    j "You sick bastard. I'm going to have to remove your pants, we've received reports that you're carry a massive blunt weapon down there."
    show jcc36 with d3
    p "Massive, huh?"
    show jcc37 with d3
    j "Just take them off!"
    hide jcc37 with d3
    p "I'm handcuffed, I'm afraid you'll have to do it yourself."
    show jcc38 with d3
    j "Oh right..."

    scene jcc39
    p "(Looks like she just realized what she'll have to do. This doesn't surprise me after our session in the shower but it's cute to see her like this.)"
    show jcc40 with d3
    p "(So shy yet so consumed by curiosity and desire... Not to mention her strangely intense act that she's been putting on.)"
    show jcc41 with d3
    j "Alright don't move, I'm just going to pull them down slowly..."
    show jcc42 with d3
    p "(And now they're face to face, this is getting interesting.)"
    j "."
    j ".."
    j "..."
    show jcc43 with d3
    p "Well there goes all your confidence."
    show jcc44 with d3
    j "Wha-no uhh, I was sent here to defuse your massive bomb."
    hide jcc44 with d3
    p "You mean blunt weapon?"
    show jcc44 with d3
    j "Oh uh, of course."
    hide jcc44 with d3
    p "Well, your reports are all wrong because this here is actually a gun, and it's fully loaded!"
    scene jcc45 with d3
    j "Woah really?"
    p "You're dropping the act again?"
    show jcc44 with d3
    j "Umm no, I mean, is it really loaded right now? Like it's ready to shoot anytime?"
    show jcc43 with d3
    p "It is, you'll have to unload it or else I'll use it myself!"
    scene jcc45 with d3
    j "No! That would be a waste- I mean dangerous!"
    show jcc46 with d3
    j "I guess I have no choice. Society will be safer after this."
    p "(Is she trying to convince herself this is ok?)"
    scene jHandy1 with dis
    j "This is how we unload it right?"
    p "Yeah that's one way, you're actually really good at this!"
    j "For real?"
    p "You've got the right technique, and you're putting just the right amount of pressure."
    j "Th-thanks."
    p "(God I missed those soft hands.)"
    p "Ahhh"
    p "(Cái gì đã xâm chiếm cô ấy vậy?)"
    p "(She's usually so shy, I never thought she'd be the one to make a move like this.)"
    p "(Not that I'm complaining, this is the best way I could have started my day after last night.)"
    j "You like this?"
    p "No..."
    p "I love it, you're incredible [j]!"
    j "*Khúc khích*"
    j "You really are a sick bastard, what kind of villain enjoys having their plans foiled?"
    p "Maybe you just played right into my hands."
    j "You're enjoying yourself so much that you've already forgotten your hands are in a bind huh?"
    p "Well, maybe I should let myself get caught more often."
    j "You didn't {i}let{/i} anything happen, I'm the one in charge here!"
    play ambient "audio/lickFinger.mp3"
    scene jBlowy1 with dis
    p "Oh fuck you're good!"
    j "Mmmm"
    " "
    p "You're really good for your first time!"
    j "Mmmm"
    " "
    p "(I don't know how long I'll be able to hold myself back from cumming!)"
    p "(I don't want this to end but it just feels so good!)"
    p "Fuck, you're amazing at this [j]!"
    j "Mmmm"
    " "
    j "*Slurping*"
    p "Oh my god keep going!"
    p "*Deep breaths*"
    p "(I'm gonna come, I have to warn her!)"
    p "[j], I'm about to-"
    p "Ahhhhh!" (multiple=2)
    j "MMMMM!" (multiple=2)
    scene jblowcum1 with flash
    show jblowcum2 with flash
    show jblowcum3 with flash
    stop ambient 
    p "(Oh my god that was one of the biggest orgasms I've ever had!)"
    show jblowcum4 with dis
    p "Are you ok [j]? There was a lot more than I expected!"
    p "(Come to think of it, my loads have been unusually large recently... Side effect of the Jade book maybe? Cumming beyond mortal capacity?)"
    show jblowcum5 with d3
    j "I thought I was gonna drown, but it tasted so good!"
    hide jblowcum5 with d3
    p "Do you need any water?"
    show jblowcum5 with d3
    j "I'm fine, I much prefer your taste than water."
    j "I need to go clean up now though, see you in school [p]!"
    hide jblowcum5 with d3
    p "Oh uhh yeah, see you later [j]."
    $ renpy.end_replay()

    jump backToKitchen
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
