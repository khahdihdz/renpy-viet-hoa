label update5start:
    $ agarthaFound = True
    $ marianneMet = True
    $ reynaMet = True
    $ immortalsDiscovered = True
    $ elvesDiscovered = True

    if oldSave:
        $ nornFirstMeeting = True
        $ melanieBeatDownStory = True
        $ ariaMet = True
        $ ariaBrotherDead = True
        $ emilyEyeChange = True
        $ jadeBookExplained = True
        $ chloeApartment = True
        $ nikeSandalAbsorbed = True
        $ gasStationSushi = True
        $ chloeTrueStory = True
        $ camillaRitual = True
        $ luciMet = True
        $ agarthaFound = True
        $ festivalTalk = True
        $ chloeMet = True
        $ camillaMet = True
        $ laylaMet = True
        $ nornsMet = True
        $ tiaMet = True
        $ ichorLearned = True
        $ objectOfPowerLearned = True
        $ firstOnesDiscovered= True
        $ orderOfDagonDiscovered = True
        $ soulrendersDiscovered = True
        $ demonsCategoryActivate = True
        $ humanoidCategoryActivate = True
        $ godsDiscovered = True
        $ immortalsDiscovered = True

    hide 4end12 with dis
    p "What are you doing here?!"
    show 4end12 with d3
    t "It's a very long story."
    t "Follow us to the meeting hall, there's a lot you have to learn."
    t "We've waited a long time for this day to come."
    hide 4end12 with d3
    p "Ý cậu là sao?"
    show 4end12 with d3
    t "Come with me [p], you'll see."
    show update5start2 with dis
    reyna "Emily will have to wait with everyone else but [sieg] will make sure they have everything they need."
    show update5start4 with d3
    sieg "You can count on me my lord."
    p "(Lord?)"
    show update5start3 with d3
    e "Oh... Ok..."
    scene update5start2 with d3
    reyna "Don't worry [e], [p] will be free to tell you anything he wants. We just need him focused right now."
    show update5start3 with d3
    e "Alright, I get it. I'll go help mom with [j]."
    hide update5start3 with d3
    reyna "Cảm ơn anh."
    show update5start5 with dis
    mari "It's just up the hill, there's someone there you need to meet."
    show update5start6 with d3
    p "Is this someone else I know?"
    hide update5start6 with d3
    mari "You once knew them, though you likely don't remember them much. If at all..."
    mari "Shortly after your birth, they were sent into hiding for their own safety."
    show update5start6 with d3
    p "Wait, what? Was I somehow a danger to them? Did I do something bad?"
    hide update5start6 with d3
    mari "Not exactly, it'll be easier for you to see for yourself... Come."
    stop music fadeout 4.0

label meetBella:
    scene black with fade
    show act2 with fade
    pause 2.0
    scene black with fade
    play sound "audio/medievalDoor.mp3"
    scene meetbella1 with fade
    p "(This place is impressive, I feel like I'm walking into some sort of medieval castle!)"
    show meetbella2 with d3
    mari "That's her over there."
    p "(Wow, she's beautiful!)"
    p "(What does she want to talk about though, and why are the girls making it seem so serious?)"
    cam "They didn't tell me what it was all about, but it sounded pretty serious."
    reyna "If you guys need anything, we'll be right outside. If all goes well, she'll show you to your lodgings."
    p "..."
    cam "Come on [p], get over there!"
    p "Oh, uh... Alright."
    play music "audio/songs/iWillRememberEverythingForever.mp3" fadein 1.0
    show meetbella3 with dis
    p "Hey umm, I'm sorry to bother you but I was told you needed to speak to me..."
    show meetbella4 with d3
    "Girl" "Are... Are you [p]?"
    show meetbella5 with d3
    p "Anh sẵn sàng."
    show meetbella7 with d3
    "Girl" "Please sit, this is gonna be a lot to take in..."
    scene meetbella8 with fade
    "Girl" "..."
    p "(She seems tense, it's starting to worry me...)"
    show meetbella9 with d7
    bella "My name is [bella]... Does that name ring a bell?"
    show meetbella10 with d3
    p "Uhmm maybe a little? I can't say I know who you are though, to be honest."
    scene meetbella11 with d3
    p "(Is she crying? Did I do something wrong?)"
    p "I'm sorry if I offended you, are you okay?"
    show meetbella12 with d3
    bella "Don't worry, you're alright."
    show meetbella13 with d3
    bella "It's just... You look just like him..."
    bella "I knew this would be hard, but finally seeing you in front of me is making it harder than I thought."
    show meetbella14 with d3
    p "What do you mean? Who do I look like?"
    hide meetbella14 with d3
    if patch:
        bella "Like Dad..."
    else:
        bella "Like your Dad..."
    scene meetbella15 with d7
    p "Dad?"
    p "(Hold on...)"
    p "(Is she implying...?)"
    if patch:
        p "(Is she my sister?!)"
        p "Are you saying... How is this possible? I was an only child!"
    show meetbella16 with dis
    if not patch:
        bella "I'm not your sister if that's what you were wondering..."
        bella "I was adopted by your parents and raised as if I was their child, though."

    bella "It'll be easier if I show you."
    play sound "audio/woosh.mp3"
    scene black with flash

label bellaFlashback:
    "19 Years Ago."
    scene bellaflashback1 with fade
    "Young [bella]" "When can I see him! I want to play!"
    show bellaflashback2 with d3
    mom "The nurses are doing tests right now to see if he's healthy. You'll have to wait just a bit, sweetie!"
    show bellaflashback3 with d3
    "Young [bella]" "Awww but I wanted to play!"
    show bellaflashback4 with d3
    mom "Sweetie... It won't be long, just be a little more patient for me."
    p "(Mom...)"
    hide bellaflashback4 with d3
    "Young [bella]" "Okay..."
    show bellaflashback6 with dis
    "Young [bella]" "..."
    show bellaflashback5 with d3
    if patch:
        "Young [bella]" "Mom..."
    "Young [bella]" "Can I ask a silly question?"
    hide bellaflashback5 with d3
    mom "You forgot his name again, didn't you?"
    show bellaflashback5 with d3
    "Young [bella]" "Yes."
    hide bellaflashback5 with d3
    mom "Hahaha, it's ok sweetie."
    bella "{i}I wish I could have left that part out...{/i}"
    mom "Don't you remember? We used your idea!"
    scene bellaflashback1 with d3
    "Young [bella]" "[p]!"
    show black with fade

    play sound "audio/woosh.mp3"
    show bellaflashback8 with flash
    p "So you're the one who named me?"
    show bellaflashback7 with d3
    bella "I did."
    hide bellaflashback7 with d3
    p "How come I don't remember you though...?"
    show bellaflashback9 with d3
    bella "Look..."

    play sound "audio/woosh.mp3"
    scene black with flash
    bella "This happened 6 months after the first memory..."
    show bellaflashback10 with fade

    if patch:
        mom "I'm sorry sweetie, I promise I'll come visit you at Uncle Draxus' house as often as I can."
        show bellaflashback11
        "Young [bella]" "But I don't want to go!"
        hide bellaflashback11
        mom "I know you don't, but don't you like going to Uncle Draxus' house?"
        show bellaflashback11
        "Young [bella]" "I do, but I want to stay with you, daddy and [p]!"
    else:
        mom "I'm sorry sweetie, I promise I'll come visit you at Draxus' house as often as I can."
        show bellaflashback11
        "Young [bella]" "But I don't want to go!"
        hide bellaflashback11
        mom "I know you don't, but don't you like going to Draxus' house?"
        show bellaflashback11
        "Young [bella]" "I do, but I want to stay with you!"


    hide bellaflashback11
    mom "I understand, this will only be temporary, okay?"
    mom "He will keep you safe and we'll be able to live together again soon!"
    play sound "audio/woosh.mp3"
    scene bellaflashback12 with flash
    p "They never came to bring you back home did they...?"
    show bellaflashback13 with d3
    bella "They didn't."
    bella "I've been waiting 19 years to finally see you again."
    show bellaflashback14 with d3

    if patch:
        bella "Now I finally have my little brother back."
    else:
        bella "Now I'll finally get to know you like I've always wanted."

    play sound "audio/clothes1.mp3"
    pause 0.1
    show bellaflashback15 with hpunch

    if patch:
        p "(I have a sister... Well another one...)"
        p "(A biological one though...)"
    p "(This is... This is a lot to take in...)"
    p "(I still have so many questions.)"

label bellaHug:
    scene bellaflashback16 with dis
    bella "I'm sorry if that was too much for you, I've just dreamed of this reunion for so long."
    bella "You can't imagine how happy it's made me to see you again."
    $ bellaMet = True

    menu:
        "Tôi vui vì được biết bạn":
            show bellaflashback17 with d3
            p "I'm glad I'll get a chance to know you!"
            stop music fadeout 1.0
        "Mắng cô ấy":

            stop music fadeout 1.0

            play sound "audio/memeBoom.wav"
            p "Fuck you, you inbred piece of shit. You look like a fucking turtle that got thrown out of a truck window and into a pile of tar with all those gross ass tattoos."

            play sound "audio/explosionPunch.mp3"
            show black with flash

            v "That'll teach you to respect women!"
            "You died"
            jump bellaHug
    play music "audio/songs/moonrise.mp3"
    p "That being said, I still have a lot of questions about all this..."
    scene bellaflashback18 with d3
    bella "That's understandable, I'll answer any questions you have."


label bellaQuestions:
    scene bellaflashback19 with d3
    menu:
        "Why didn't you come find me sooner?" if not bellaFind:
            jump bellaFindMe

        "Question her reaction to your mention of [da]" if bellaFind and not bellaEnemies:
            jump bellaTrueEnemies

        "Why didn't Mom and Dad come here for protection?" if bellaEnemies and not holyGrailTalk:
            jump bellaProtection

        "{i}Why are [cam] and [t] here?{/i}" if not camTam:
            jump bellaCamTamia

        "{i}Where are we?{/i}" if not agarthaTalk:
            jump bellaAgartha

        "Continue" if holyGrailTalk:
            jump bellaEndQuestions


label bellaFindMe:
    $ bellaFind = True
    show bellaquestions1 with d3
    p "Why didn't you guys come find me sooner?"
    p "So many people died because I didn't have proper protection from [da]."
    show bellaquestions2 with d3
    bella "[da] huh... So that's what they told you."
    if patch:
        bella "To answer your question, I wish we could have but Draxus and I lived on the run for most of the years after our parents' death."
    else:
        bella "To answer your question, I wish we could have but Draxus and I lived on the run for most of the years after your parents' death."

    bella "By the time they lost track of us, your presence vanished and even [mari]'s scrying couldn't locate you anywhere."
    hide bellaquestions2 with d3
    p "Ý cậu là sao?"
    show bellaquestions2 with d3
    $ emilyConnection = True
    bella "Well, I'm not entirely sure... We think it might have to do with [e]."
    if patch:
        bella "When [t] first met you and suspected you might be my missing brother, our scouts began investigating you to confirm your identity and whether you were safe."
    else:
        bella "When [t] first met you and suspected your identity, our scouts began investigating you to confirm whther you were truly the [p] we thought you were, and whether you were safe."
    bella "That's why [cam] was sent to reunite with you."
    bella "They noticed that the closer you were to [e], the harder it was to sense your presence and power."
    bella "We aren't sure what the cause is exactly but we do know that it's somehow tied to her."
    bella "We were about to come and get you to ease you into all this, but [da]'s ritual came much quicker than we had hoped."
    p "(That explains why the Norns tried to talk to me about [e] during our first meeting. It must have something to do with her eye. Then there's the matter of [lu]...)"
    p "(I need to find a way to contact the Norns again.)"
    jump bellaQuestions

label bellaTrueEnemies:
    $ bellaEnemies = True
    p "Why'd you react that way when I mentioned [da]?"
    show bellaquestions3 with d3
    bella "Did [h] tell you she was responsible?"
    show bellaquestions4 with d3
    p "He did."
    show bellaquestions5 with d3
    bella "I figured."
    bella "[da] wasn't the one who hunted you down for so long."
    bella "It was Thoth and [h]."
    hide bellaquestions5 with d3
    p "What?! You're sure about that?!"
    show bellaquestions5 with d3
    bella "Yes, they were the ones chasing [dra] and I as well."
    bella "They only stopped after [dra] killed Thoth..."
    bella "Think about it, where was [h] when everything went to shit during the festival?"
    show bellaquestions6 with d3
    bella "I wasn't there to see what happened, but I sure as hell know he was nowhere in sight to help you guys stop the ritual."
    scene bellaquestions4 with d3
    p "What about [ti]? Does that mean she also took part in it? She seemed so nice..."
    show bellaquestions5 with d3
    bella "I don't know... [dra] seems to think we might be able to get her on our side."
    bella "She apparently used to be a fearsome warrior, she single handedly killed dozens of gods."
    hide bellaquestions5 with d3
    p "[ti]?!"
    show bellaquestions5 with d3
    bella "Yes, I'm not too familiar with that war, but [dra] said his fight with her was one of the hardest fights he's ever fought."
    show bellaquestions7 with d3
    bella "Though, when all is said and done, the Stygian Wraith never loses."
    show bellaquestions8 with d3
    p "[dra] is the Stygian Wraith!?"
    hide bellaquestions8 with d3
    bella "Hehehe so you've heard the name! That's him, the man who strikes fear into the hearts of gods!"
    show bellaquestions8 with d3
    p "Incredible..."
    jump bellaQuestions



label bellaProtection:
    $ holyGrailTalk = True
    show bellaquestions4 with d3
    if patch:
        p "Why didn't our parents come here for protection like you did?"
        show bellaquestions3 with d3
        bella "Our parents were spies in the Order of Dagon."
    else:
        p "Why didn't my parents come here for protection like you did?"
        show bellaquestions3 with d3
        bella "Your parents were spies in the Order of Dagon."

    bella "The reason I was sent into hiding was because I would be needlessly in danger if I had stayed."
    bella "You, however... You had the protection of the Norns."
    bella "They rarely intervene in the course of events, but for you, they would twist fate to protect your life until you came into your powers."
    show bellaquestions5 with d3
    bella "It's all because of the Holy Grail."
    if patch:
        bella "Mom and Dad managed to get a hold of it through the Order, then Mom drank from it while pregnant with you."
    else:
        bella "Your parents managed to get a hold of it through the Order, then your Mom drank from it while pregnant with you."
    bella "It was all to ensure the Order didn't get a hold of your abilities."
    bella "They thought they only had to protect themselves from the Order, little did they know that the gods were on their tail as well."
    p "(The Holy Grail huh... How does that relate to the Norns?)"
    jump bellaQuestions


label bellaCamTamia:
    $ camTam = True
    show bellaquestions1 with d3
    p "Why are [cam] and [t] here, and why are they so strong?"
    show bellaquestions2 with d3
    bella "That's a big question with a long answer. I know [cam] wanted to tell you everything, you should ask her tomorrow as soon as she's free."
    jump bellaQuestions

label bellaAgartha:
    $ agarthaTalk = True
    p "Where are we exactly?"
    show bellaquestions9 with d3
    bella "Ever heard of Agartha?"
    show bellaquestions10 with d3
    p "You mean that place underground in Call of Duty Black Ops?"
    if patch:
        show bellaquestions11 with d3
        bella "Hmm, we really are related."
    hide bellaquestions10 with d3

    if patch:
        hide bellaquestions11 with d3

    bella "We're in Agartha right now, the world beneath the world."
    bella "We'll show you around so save the questions for when you see more!"
    jump bellaQuestions

label bellaEndQuestions:
    scene bellaendquestions1 with dis
    bella "I think I've overwhelmed you enough for one day."
    show bellaendquestions2 with d3
    bella "There's so much more I want to talk about with you, but you've been through a lot today."
    show bellaendquestions3 with d3
    p "We have nearly twenty years of catching up to do, but I don't think tonight is the night for it."
    p "Thank you for telling me right away."
    p "So many people have been keeping things from me, it's refreshing for someone to be upfront with everything right away."
    hide bellaendquestions3 with d3
    bella "Please, if I had tried to keep all that in, I'd have exploded."
    bella "I'll bring you over to my house, where the girls are staying."
    bella "I had plenty of room, and I wanted to be able to help you guys while you get your bearings around here."
    menu:
        "Cảm ơn cô ấy":
            $ bella_love += 1
            show bellaendquestions3 with d3
            p "Thank you [bella], that's sweet of you."
            show bellaendquestions4 with d3
            bella "I'm glad you appreciate it."
        "Ôm cô ấy":

            $ bella_love += 4
            play sound "audio/clothes1.mp3"
            show bellaendquestions5 with d3
            p "Thank you [bella], that's sweet of you."
            p "(This is all still a shock to me, but somehow, she feels familiar.)"
            p "(I can only imagine what it was like for her...)"
            show bellaendquestions6
            bella "I'm glad you appreciate it."

    bella "I'll lead you home, [p]. It's getting late and you had a long day, I don't want to keep you up longer than necessary."
    stop music fadeout 2.0

label agarthaLodgings:
    show black with fade
    scene agarthalodgings1 with fade
    bella "Here we are!"
    play music "audio/songs/primitiveTraces.mp3"
    p "Is this..."
    p "It can't be..."
    show agarthalodgings2 with fade
    p "..."
    mom "[p]! RUN!"
    play sound "audio/stabLeak.mp3"
    show agarthalodgings3 with vpunch
    p "(Mom...)"
    scene agarthalodgings1 with fade
    bella "I modeled it after our childhood home! Isn't it nice!"
    p "..."
    show agarthalodgings4 with dis
    bella "What's wrong? You look pale..."
    show agarthalodgings5 with d3
    p "..."
    hide agarthalodgings5 with d3
    stop music fadeout 2.0
    bella "Oh right it happened at home, didn't it...?"
    bella "Em xin lỗi..."
    show agarthalodgings6 with d3
    play music "audio/songs/nostalgicMoments.mp3" fadein 1.0

    bella "Stay with me for the night."
    bella "I wasn't there that night, but I lost them too."
    bella "I'm probably not the first person you'd want to go to for comfort."
    bella "You've just met me after all..."
    bella "I also know I can't force myself into your life, but I still want to be there for you."
    if patch:
        bella "Like the big sister I should've been..."
    else:
        bella "Like I should have been..."
    show agarthalodgings7 with d3
    p "Cảm ơn anh..."
    show agarthalodgings8 with d3
    p "It's time I faced my demons anyways... You and the girls being here should make this a little easier."
    show agarthalodgings9 with d3
    bella "Come, the sun's starting to rise. We should get some rest."
    scene agarthalodgings10 with fade
    bella "This is my room! Make yourself at home!"
    show agarthalodgings11 with d5
    p "You don't mind if I sleep in my boxers do you?"
    play sound "audio/clothes1.mp3"
    show agarthalodgings12 with d5
    bella "Come on, I saw you naked when you were little. While I'm not asking to see that again, boxers are the last thing that'll bother me."
    show agarthalodgings13 with d5
    if patch:
        bella "Besides, you're my little brother, and I sleep in my underwear most of the time too."
    else:
        bella "Besides, I sleep in my underwear most of the time too."
    show agarthalodgings14 with d5
    if patch:
        p "(I need to be careful... She's gorgeous but she's still my sister.)"
    p "Alright then, I'll get comfortable."

    scene agarthalodgings16 with fade
    bella "Em..."
    bella "I usually sleep on the right side of the bed, you can take the left."
    bella "You can go ahead, I just have to take off my skirt and jewelry."
    show agarthalodgings15 with d3
    p "Cảm ơn anh."
    play sound "audio/cloth2hits.mp3"
    show agarthalodgings17 with fade
    p "(I hadn't realized, I'm exhausted. Not only physically but mentally...)"
    show agarthalodgings18 with d3
    p "(I wonder what else they have to tell me, I still don't know exactly what I am...)"
    play sound "audio/bedsheet.mp3"
    show agarthalodgings19 with d3
    bella "Chúc ngủ ngon [p]!"
    show agarthalodgings20 with d3
    p "Goodnight [bella]."
    stop music fadeout 1.0
    show black with fade

label bellaMorning:
    pause 1.0
    play music "audio/songs/hangingOn.mp3" 
    bella "Wake up sleepyhead."
    scene bellamorning1 with fade
    bella "Sorry to wake you up so soon, but the girls wanted to talk."
    show bellamorning2 with d3
    p "No worries, I think I've slept enough anyways."
    hide bellamorning2 with d3
    bella "Good, no nightmares I hope?"
    play sound "audio/cloth2hits.mp3"
    show bellamorning3 with dis
    p "None that I remember, at least."
    show bellamorning4 with d3
    bella "That's good. It's a relief to hear you say that."
    bella "I'll let them know you're coming, okay?"
    bella "I didn't tell them what we talked about yet."
    bella "I didn't know how much you wanted to tell them or how you wanted to say it, so I waited for you to wake up."
    hide bellamorning4 with d3
    p "Good thinking, I'll get dressed and go talk to them."

label groupConvoBella:
    play sound "audio/door.mp3"
    scene groupconvobella1 with fade
    p "(They're all here, let's get this started!)"
    p "You're probably wondering why I gathered you all here today."
    show groupconvobella2 with d3
    m "No."
    if patch:
        m "We were the ones who had your sister drag you out of bed."
        show groupconvobella3 with d3
        e "Sister!?" (multiple=2)
        j "{size=-20}I'm dying...{/size}" (multiple=2)
        p "Ý cậu là sao?"
        show groupconvobella4 with d3
        m "It's pretty obvious..."
        m "Mom recognized the house design from when she looked into your case file after she adopted you."
        m "I was confused as to why it was so similar, but when I saw [bella], something clicked."
        show groupconvobella5
        m "If you erased the tattoos, cut her hair, dyed her hair, removed the makeup, flattened her chest, gave her a manly bone structure, added some muscle, and turned her into a dumbass..."
        m "She'd look just like you."
        menu:
            "Hử...":
                p "Huh... You have good eyes."
            "Tôi mà làm con gái cũng dễ thương đấy":

                show groupconvobella6 with d3
                $ bella_love += 2
                p "I never realized I'd be so beautiful if I was born a girl."
                m "As I said... Dumbass..."

        scene groupconvobella7
        e "How is that possible though? I thought you were an only child?"
        show groupconvobella8 with d3
        p "That's gonna take a while to explain..."
    else:
        m "We were the ones who had her drag you out of bed."
        show groupconvobella8 with d3
        p "True..."
        p "I'll get right to it then."

    scene black with fade
    "[p] and [bella] explain everything to the girls."

    show groupconvobella9 with fade
    n "But I thought [da] was the one who hunted you down as a kid?"
    show groupconvobella7
    e "That's what we thought when we told you..."
    p "..."
    p "(Why isn't [j] speaking up? I had hoped she'd be able to raise their mood by getting all excited about the magic part...)"
    show groupconvobella10
    p "Ummm..."
    p "Is [j] okay?"
    show groupconvobella11 with d3
    j "{size=-10}I'm dying... If you have any last words for me... Now's the time...{/size}"
    hide groupconvobella11 with d3
    n "She just has a really bad hangover. She'll be okay."
    show groupconvobella11 with d3
    j "{size=-10}Mom... Stay with me until the reaper comes...{/size}"

    play sound "audio/door.mp3"
    p "(I think I just heard someone coming in...)"
    scene groupconvobella12
    p "([bella] doesn't seem worried... She was probably expecting someone, maybe [cam]?)"
    p "(I need to talk to her soon.)"
    show groupconvobella9
    n "I don't like this [p]..."
    n "When we thought it was human threats, I could have protected you..."
    n "Now with gods and monsters in the mix, how are we supposed to fight back or protect you?"
    show groupconvobella13
    dra "That's why I'm here."
    e "AAAAAA!" (multiple=2)
    c "EEEK!" (multiple=2)
    dra "We're going to train you to fight. All of you."
    dra "We can protect you all, if you can handle yourselves."
    show groupconvobella15
    dra "That includes you, little girl."
    show groupconvobella16
    bella "Don't worry, he's great with kids."
    show groupconvobella18
    lil "I want Grandpa..."
    show groupconvobella17
    dra "And miss out on riding a unicorn?"
    lil "Unicorns! Yay!"
    scene groupconvobella16 with d3
    bella "See? Unicorns are great at helping people escape danger. When they share a bond with someone, they'll stop at nothing to keep them safe."
    bella "Plus, what little girl doesn't love unicorns?"
    show groupconvobella17 with d3
    p "(Huh... Maybe training with him won't be so bad.)"
    show groupconvobella13 with d3
    dra "Girls. My subordinates and I will be performing aptitude tests on all of you."
    dra "Wherever your skills lie, we will begin training you to hold your own against monsters."
    dra "Boy. I will be training you personally."
    dra "You have a long road ahead of you if you want to even have a shot at defeating gods or the Old Ones."
    dra "The next time you enter this home, you will either be carrying yourself like a god, or you will be mush beneath my boot."
    p "(Fuck.)"
    dra "Training starts now, get yourselves over to the meeting hall so we can get you sorted."
    show groupconvobella9
    n "I'm sorry [dra], but can [j] and I wait for tomorrow before we start our training?"
    n "She drank for the first time last night and is still recovering..."
    show groupconvobella3
    dra "Hm."
    play sound "audio/cloth2hits.mp3"
    scene groupconvobella19 with fade
    pause 0.5

    show groupconvobella20 with dis
    j "Huh?"
    play sound "audio/clothes1.mp3"
    show groupconvobella21 with vpunch
    j "The reaper!"
    show groupconvobella22 with dis
    play sound "audio/rainbow.mp3"
    show groupconvobella23 with dis
    dra "Hm."
    dra "She can stay here."
    show groupconvobella24
    bella "Don't worry about [j], I've already been training with magic for a long time, so I'll stay with [n] to take care of her."
    bella "Make sure you come back in one piece!"
    stop music fadeout 1.0
    show black with fade

label preTrainingMeeting:
    play music "audio/songs/orchestralTune.mp3"
    scene pretrainingmeeting1 with fade
    reyna "Good morning my lord! I trust you slept well?"
    p "(Lord again...)"
    show pretrainingmeeting2 with d3
    p "I did. Yesterday was crazy but I'm getting by well enough."
    hide pretrainingmeeting2 with d3
    reyna "Good. We have a lot of work to do today."
    show pretrainingmeeting3 with d3
    mari "I'll have to help train the girls in case any of them are adept at magic, but [reyna] will be sticking with you and [dra]."
    show pretrainingmeeting4 with d3
    reyna "If you need any tips, tricks, massages, or anything else, I'm your girl!"
    show pretrainingmeeting5 with d3
    p "(With how she was talking to me yesterday and now this, she's making it sound like she's my servant...)"
    p "Why are-"
    show pretrainingmeeting6 with d3
    cam "[p]."
    cam "I really want to talk to you, but I need to meet the Krsnik brothers in Walton to assess the situation."
    cam "I'll come get you when I get back so we can talk, is that alright with you?"
    show pretrainingmeeting7 with d3
    p "Yeah, sounds good to me."
    show pretrainingmeeting8 with d3
    cam "Good, I'll see you then. Good luck with your training."
    scene pretrainingmeeting4 with dis
    reyna "Let's go to a private room with [dra] before we start training, [cam]'s informed him of how things went down at the ritual but there's some questions she said only you'd be able to answer."
    p "(This'll probably be about [lu]... I need to be careful what I say so he doesn't start seeing [e] as a threat.)"

label draxusQuestionsAndOverview:
    scene draxusquestionsandoverview1 with fade
    stop music fadeout 2.0
    dra "Before I start training you, it's important that we have this conversation. We have a lot of enemies and will be fighting a war on many fronts. We need to discuss our targets."
    dra "I also have some questions for you, but we'll get to those soon."
    play music "audio/songs/signalToNoise.mp3"
    dra "We're fighting against two different groups. The First Ones, and the Order of Dagon."
    show draxusharpo1 with fade
    dra "The First Ones are currently being led by Harpocrates, his goal isn't entirely clear, but he seems to be trying to bring back a golden age for the gods."
    dra "He took on the role after Ishtar died and her daughters had no interest in leadership."
    show draxustiamaddie with fade
    p "[ti] and [mad] right? I met [ti], to me she seemed like a friendly and reasonable woman. Couldn't I talk to her and have her see reason?"
    dra "You could do that relatively easily, given the right circumstances."
    dra "The issue is that her position as Ishtar's daughter no longer holds much weight."
    dra "Harpocrates has consolidated his power within the organization. [ti] and [mad]'s positions are mostly symbolic at this point."
    dra "I've long been thinking of how we could have them join us, and you are our best shot at doing it."
    p "You want them to abandon the First Ones?"
    p "I can't speak for [mad], but wouldn't [ti] be hesitant to start fighting against fellow gods?"
    show draxustia with fade
    dra "She would be hesitant, but not as much as you might think. Her mother was a tyrant."
    dra "She frequently dominated her mind, forcing her to follow the First Ones' orders."
    dra "She has seen the dark side of the gods."
    dra "Her mother was a prime example of it."
    p "That's horrible..."
    scene draxusquestionsandoverview2 with d3
    dra "It is. A parent should be there to guide their child, not use them for their own gain."
    dra "This will be one of your first goals."
    dra "Wait for the right moment and turn her to our side."
    scene draxusquestionsandoverview1 with d3
    p "..."
    p "What exactly is our side?"
    p "I appreciate you saving everyone and offering us training, but what are your goals?"
    p "More importantly, why should I trust you?"
    p "I'm tired of not knowing anything and having all these {i}grand revelations{/i} about literally everything."
    p "I need a concrete and honest answer if you're expecting me to become part of this."
    p "(I hope that doesn't piss him off, but I need to know what I'd be helping them accomplish.)"
    dra "..."
    dra "Good, you're not a complete idiot."
    show draxusquestionsandoverview3 with d3
    reyna "[dra]!"
    show draxusquestionsandoverview4 with d3
    dra "You aren't blindly trusting us, which is a good thing. It means you're thinking this through, as you should."
    scene draxusquestionsandoverview2 with d3
    dra "We all have our individual motivations. Our common goal however, is the peaceful co-existence of mortals and gods."
    dra "As long as gods like Harpocrates are around, that goal will remain out of reach."
    dra "He seeks the dominance of gods, and cares little for the value of a life."
    show draxusquestionsandoverview1 with d3
    dra "As for why you should trust us, that's for you to decide. Look around town, talk to our people, and see for yourself what we're all about."
    dra "[reyna], [mari], and [bella] would be more than happy to answer any and all of your questions."
    p "(If this is all true, I just might be able to trust them.)"
    p "(While words are great, their actions are what I'll have to actually look out for.)"
    dra "Now, this brings us to our other enemy, the Order of Dagon."
    dra "The Order's goals are fairly simple."
    dra "They seek the complete corruption of all of creation and to eliminate any force opposing them."
    dra "Their leader, as you already know, is [da]. [da] is an Old One who requires a vessel to stay in the physical realm."
    dra "Our best chance of defeating her is to empower you enough that you can exorcise her from her current vessel."
    p "I can perform exorcisms?"
    dra "There is a high likelyhood that you can, though [mari] is still researching ways to speed up the development of that ability."
    p "If I exorcise [da], is there any chance the vessel will still be alive?"
    dra "It's highly unlikely, the person who used to inhabit that body is likely long dead by now. Why does this concern you?"
    show draxusquestionsandoverview5 with d3
    p "The {i}vessel{/i} [da] is in, is [c]'s mother..."
    dra "The purple haired girl?"
    p "Yes. I haven't told her that it's [da] though, so please don't talk to her about it yet."
    dra "I understand, I'll talk to [mari] and see what can be done."
    dra "We have a lot of time, before we get to that point though. We have to deal with her horsemen first."
    dra "Thanks to you, we only have 3 of the 4 horsemen to contend with for now."
    show draxusklaas with fade
    dra "First we have Klaas, the horseman of war. He is a former saint who was once one of us."
    p "Wait a minute... Saint Klaas..? Fucking Santa Claus?!"
    dra "Essentially. The Santa Claus myth is based on him and his actions."
    p "Does he know if I'm sleeping?"
    dra "Yes."
    p "He knows when I'm awake?"
    dra "Yes. He knows if you've been bad or good as well."
    dra "Every saint receives an ability upon reaching sainthood. His ability put him in touch with the state of mind of every living being."
    dra "With the worsening mental state of society and the increase in catastrophic wars, this ability eventually led him down a dark path."
    dra "World War 2 was his breaking point. The mass genocide of the Jewish people and the nukes that were dropped on Japan became too much for him to handle."
    p "(Damn, I didn't know being Santa Claus could be so rough...)"
    p "Does he have an army of elves as well?"
    dra "Yes."
    p "(Well shit... I mostly said that as a joke...)"
    show draxusdrow with fade
    reyna "The Voidlight Drow to the north have followed Klaas through thick and thin for a long time."
    reyna "We've tried talking to them. They've made it clear that if he was to come back, they would follow his command."
    reyna "As much as we would like to stop them, the only way to do so would be to kill Klaas, or commit genocide against an entire Elven clan."

    dra "We do not tolerate genocide, many of our people were victims of one, and it would go against our values."
    show draxusquestionsandoverview6 with d3
    reyna "We will have to eliminate him while limiting Drow casualties."
    show draxuscernunnos with fade
    dra "The second horseman is [ce], Lord of the Wilds and the new horseman of death."
    p "New? What happened to the previous one?"
    show draxushadessword with fade
    dra "Hades?"
    dra "I killed him. Regretfully, I couldn't retrieve his sword, but you accomplished that during the ritual."
    p "That was Hades' sword?!"
    dra "It was."
    show draxuscernunnos2 with fade
    dra "Hades aside, what you need to know about [ce] is that he's the leader of the Wild Hunt. I've heard the Wild Hunt has gained some popularity in pop culture recently."
    dra "I trust you're familiar with the basic concepts of the Wild Hunt?"
    p "Yeah, the Witcher 3 was an amazing game."
    dra "Good, then you know he can come at any time with his Wild Hunt and attack."
    dra "The element of surprise is his biggest strength, you'll need to stay on your toes no matter where you are."
    p "That... Sounds like a pain in the ass."
    scene draxusquestionsandoverview5 with d3
    dra "It is. We'll need to take care of him quickly."
    dra "Now, about [lu]."
    dra "What do you know? Tell me everything."
    p "Well..."
    p "She looks a lot like [e], but that wasn't her. [e] was here in Agartha by the time [lu] appeared."
    dra "Relax boy, I know [e] isn't a demon, we'd have known long ago if she was."
    dra "They're very likely related somehow, but that doesn't make [e] bad or a threat."
    dra "How did [lu] act around you? [cam] told me it looked like she was talking to you but she wasn't speaking."
    p "..."
    show draxusluci1 with fade
    p "She was using telepathy, she was talking to me in my head."
    dra "What was she saying?"
    scene draxusluci2 with fade
    p "She seemed to know me somehow, and she was saying she had to be quick so [da] wouldn't suspect anything."
    p "She then told me she would draw out Nike's power from me to break the portal. This way, I could grab the sword without absorbing its power, since she claimed we'd need it later."
    p "She cast a spell that made it feel like I was being torn apart, and then a burst of power exploded from me."
    p "It interrupted the ritual and let us grab the sword."
    show draxusquestionsandoverview6 with fade
    reyna "Interesting, she somehow knew you had Nike's powers already, and forced them to awaken to foil [da]'s plan..."
    show draxusquestionsandoverview5 with d3
    dra "Did you notice anything strange about her? Any detail at all?"
    p "..."
    p "Her eye was pink where [e]'s is normally blue..."
    p "Uhmmm..."
    show draxusluci3 with fade
    p "She did have a tattoo on her... Butt."
    p "It said {i}Save Me{/i}. She also said she would find me soon..."
    dra "Hmm..."
    scene draxusquestionsandoverview5 with fade
    dra "It's too early to know for certain, but we may have an unexpected ally."
    dra "For now, let's begin your training, any talk of battle is useless with you in this state."
    p "(That's a rough way to put it, but he's not wrong.)"
    dra "The sooner you satisfy me with your progress, the sooner you'll come back."
    stop music fadeout 2.0
    scene black with fade

label draxusTraining:
    play ambient "audio/forestfield.mp3"
    scene draxustraining1 with fade
    p "Why are we in a graveyard?"
    show draxustraining2 with d3
    dra "We're in a cursed graveyard."
    p "Even worse! Why are we here?!"
    show draxustraining3 with d3
    reyna "You'll have to fight [dra] while making sure you don't defile any graves."
    scene draxustraining1 with d3
    dra "If you damage any graves, the person buried there will rise and attack you."
    p "I don't see how this could go wrong..."
    play sound "audio/magic_surge.mp3"
    show draxustraining4 with d3
    show draxustraining5 with dis
    dra "Be careful."
    p "Woah! I don't wanna get hit with that thing!"
    dra "Then dodge."
    play sound "audio/swordSwing.mp3"
    show draxustraining6 with vpunch
    p "SHIT!"
    dra "If you get a hit in on me, we move to the next part of your training. I'll be going easy on you."
    p "(I think I can do this, he's human so his speed can't be that crazy.)"
    p "(If I run in a random pattern as fast as I can, there's no way he can reach me or predict where I'm going.)"
    play music "audio/songs/realmOfGabriel.mp3"
    p "You're on!"
    scene draxustraining7 with d3
    show draxustraining8 with dis
    p "(With how fast I can run, my only real worry should be the tombstones.)"
    show draxustraining9 with dis
    show draxustraining10 with dis
    p "(I should be careful though, I don't want to hurt him...)"
    show draxustraining11 with dis
    p "(I'll go in for the hit now, the sooner we're out of the graveyard, the better.)"
    show draxustraining12 with d3
    p "(Here I come!)"
    stop music
    play sound "audio/dullHit.mp3"
    show draxustraining13 with flash

    p "(...Fuck I can't breath! What happened?)"
    show draxustraining14 with d3
    p "(No!)"
    play sound "audio/explosionGrenade.mp3"
    show draxustraining15 with hpunch
    p "*Gasping for air*"
    play sound "audio/ghost.mp3"
    scene draxustraining16 with dis
    "Black Spirit" "Cro... Croa..."
    play sound "audio/landing.mp3"
    show draxustraining17 with vpunch
    play sound "audio/magicCast1.mp3"
    show draxustraining18 with d3
    show draxustraining19 with dis
    "Black Spirit" "RAAAAUUGH!"
    show draxustraining20 with d7
    p "*Still gasping*"
    show draxustraining21 with d3
    reyna "It's ok, try sitting in a crouched position. Relax a little."
    show draxustraining22 with d3
    reyna "That's it, take a couple slow breaths and you'll be fine."
    show draxustraining23 with d3
    p "Thank you, I've never had the wind knocked out of me like that..."
    scene draxustraining24 with d3
    dra "I needed to see how he'd handle that spirit."
    dra "*Sighs*"
    dra "Get up boy, we're going again."
    dra "This time, try to focus and send ichor flowing into your body, to enhance your physical abilities further."
    dra "If you can manage that, you can hit me."
    dra "You'll need to worry about yourself, you can't hurt me as you are right now."
    show draxustraining23 with d3
    p "(This is gonna be a long day...)"
    stop ambient fadeout 2.0

label girlsaptitudetests:
    scene black with fade
    "Meanwhile..."
    play music "audio/songs/norn.mp3" fadein 3.0
    show girlsaptitudetests1 with fade
    mari "This should be the easiest test you'll get today."
    show girlsaptitudetests2 with d3
    mari "All you have to do is place your hands on the crystal ball."
    show girlsaptitudetests3 with d3
    mari "Based on the reaction, I'll be able to see if you have a natural talent in magic, what type of magic and how much potential you have."
    mari "Don't be sad if there's no reaction, most people don't have a single drop of magic."
    mari "We aren't gods after all."
    show girlsaptitudetests4 with d3
    c "Can I go first? I've done magic before and my mom could too..."
    c "I'd really like to know what my potential is."
    scene girlsaptitudetests1 with d3
    mari "Interesting, I'll evaluate you first."
    mari "Before we begin, does anyone have any questions or concerns?"
    show girlsaptitudetests5 with d3
    e "Why is it so dark in here? It's the middle of the day, some light should be coming in..."
    hide girlsaptitudetests5 with d3
    mari "I keep a veil covering the building. It gives extra protection to my experiments, and the darkness helps me focus."
    show girlsaptitudetests6 with d3
    m "It's a little creepy."
    show girlsaptitudetests7 with d3
    c "I like it. It's cozy."
    scene girlsaptitudetests8 with d3
    mari "Hmm."
    show girlsaptitudetests1 with d3
    mari "Come touch the ball [c], I'm starting to get curious about you."
    show girlsaptitudetests9 with d3
    c "Oh, ok."
    show girlsaptitudetests10 with d3
    show chloeCrystalBall with dis
    mari "Interesting."
    c "What is it?"
    mari "You're similar to me. The melding of black and purple, the strength of the hue, even your hair color was a hint... If it's natural of course."
    c "It is."
    scene girlsaptitudetests1 with d3
    mari "Then you're likely a descendant of the same coven that my family is part of. The Midnight Circle."
    mari "You'll have talent in conjuration, dark magic, divination, and eldritch magic."
    mari "I can take you under my wing, you have a lot of potential and I'll be the best person to teach you."
    show girlsaptitudetests7 with d3
    c "Wow, thank you."
    show girlsaptitudetests6 with d3
    m "Can I go next?"
    m "I really hope I have some kind of physical augmentation magic!"
    show girlsaptitudetests13 with d3
    m "My fist is still sore from when I hit [p] yesterday..."
    scene girlsaptitudetests1 with d3
    mari "Cứ hỏi đi."
    show girlsaptitudetests14 with d3
    m "Alright, let's see..."
    mari "..."
    mari "Nothing."
    m "Gì cơ?"
    mari "Not a single drop of magic in you."
    show girlsaptitudetests15 with d3
    m "Okay, okay! No need to rub it in!"
    scene girlsaptitudetests5 with d3
    e "So, I guess it's my turn."
    e "Let's see what I've got."
    show girlsaptitudetests16 with d3
    e "Umm..."
    e "I feel it vibrating but there's nothing..."
    show girlsaptitudetests17 with d3
    mari "Give it a moment."
    show girlsaptitudetests18 with dis
    mari "Hm?"
    scene girlsaptitudetests16 with d3
    show girlsaptitudetests19 with dis
    e "it's changing!"
    play sound "audio/breakingGlass.mp3"
    show girlsaptitudetests20 with flash
    mari "Ồ..."
    show girlsaptitudetests21 with d3
    e "I'm sorry, I didn't mean to do that..."
    show girlsaptitudetests22 with d3
    mari "Don't worry, even I couldn't cause that to happen."
    mari "I've never seen a reaction like that."
    mari "Do you mind if I study you a little bit?"
    e "Umm, sure!"
    stop music fadeout 3.0
    show black with fade

label draxusTrainingDayOneEnd:
    "11 pm"
    play ambient "audio/night.mp3"
    scene draxustrainingdayoneend1 with fade
    p "(I don't know how much longer I can do this...)"
    dra "Seems he's done."
    dra "[reyna], feel free to take over."
    dra "I'll go hunting while you handle him."
    p "(Thank god...)"
    show draxustrainingdayoneend2 with d3
    reyna "Come, we're gonna camp nearby. We'll get you all cleaned up and fed over there."
    show draxustrainingdayoneend3 with d3
    p "We aren't going back?"
    hide draxustrainingdayoneend3 with d3
    reyna "Not until you've fulfilled whatever requirements he has of you."
    show draxustrainingdayoneend3 with d3
    p "*sighs*"
    hide draxustrainingdayoneend3 with d3
    reyna "You're making fast progress, if you keep this up, you won't be out here much longer."
    p "(There's that at least...)"
    reyna "Come now, if we wait any longer, the spirits will come out."
    play sound "audio/gravelSteps.mp3"
    scene draxustrainingdayoneend4 with vpunch
    p "I'm up!"
    show draxustrainingdayoneend5 with d3
    reyna "I had a feeling that would work."
    hide draxustrainingdayoneend5 with d3
    p "...I just don't want to disturb the dead any more than we already have, you know?"
    show draxustrainingdayoneend6 with d3
    reyna "Mhmm..."
    scene black with fade
    show draxustrainingdayoneend7 with d3
    p "This place is huge!"
    p "Are you sure it's safe though?"
    show draxustrainingdayoneend8 with d3
    reyna "We use this place all the time for camping."
    reyna "It's as safe as it gets."
    show draxustrainingdayoneend9 with d3
    reyna "Since [dra] is taking care of getting us food, we just have to worry about getting cleaned up"
    show draxustrainingdayoneend10 with d3
    p "Don't tell me we're bathing in there?"
    show draxustrainingdayoneend11 with d3
    reyna "Scared to jump?"
    show draxustrainingdayoneend12 with d3
    p "Of course not."
    show draxustrainingdayoneend13 with d3
    reyna "Then show me how brave you are, master."
    hide draxustrainingdayoneend13 with d3
    p "What's with all this lord and master business?"
    p "Why do you seem so adamant on wanting to serve me?"
    show draxustrainingdayoneend13 with d3
    reyna "I'll tell you..."
    reyna "But you'll have to jump in after me to hear it."
    play sound "audio/jump.mp3"
    show draxustrainingdayoneend14 with d3
    p "(Well... Fuck it I guess.)"
    play sound "audio/jump.mp3"
    scene black with fade
    stop ambient
    play sound "audio/splash.mp3"
    play ambient "audio/stream.mp3"
    show draxustrainingdayoneend15 with vpunch
    p "Oh shit, it's cold!"
    show draxustrainingdayoneend16 with d3
    reyna "Hahaha, I wasn't sure you'd follow!"
    reyna "Well, a deal's a deal."
    reyna "You could have just ordered me to tell you though..."
    scene draxustrainingdayoneend17 with d3
    play music "audio/songs/carnelianAnatomical.mp3" fadein 2.0
    reyna "Before I do, would you do me the honor of letting me bathe you as I tell you the story?"
    reyna "It's kind of a tradition among my people."
    p "I mean, sure. (It'd be culturally insensitive to say no.)"
    jump reynaBath

label everTriedGator:
    stop ambient fadeout 1.0
    scene evertriedgator1 with fade
    play ambient "audio/fire.mp3"
    dra "(They should have been done by now.)"
    play sound "audio/2feet.mp3"
    show evertriedgator2 with d7
    "*Footsteps*"
    dra "(There they are, time to continue his training.)"
    show evertriedgator3 with dis
    p "Oh god, what's that smell!?"
    show evertriedgator4 with dis
    dra "Ever tried gator?"
    show evertriedgator5 with dis
    p "Uhmm..."
    p "Are you sure that's an alligator?"
    dra "Not alligator, gatormen."
    $ beastmenDiscovered = True
    p "I don't think I can eat that."
    dra "They taste like chicken."
    p "But they smell like shit and they're humanoid..."
    show evertriedgator6 with dis
    reyna "I wouldn't recommend trying it..."
    show evertriedgator7 with d7
    reyna "Genetically speaking, it's borderline cannibalism..."
    scene evertriedgator5 with d7
    p "Then what am I supposed to eat? I'm starving and exhausted!"
    dra "Ichor."
    p "Gì cơ?"
    dra "You can sustain your body purely off Ichor. You failed to do it during training, let's see if your need for survival will get you to do it."
    p "*Sighs* It could be useful."
    p "There's no time like the present I guess."
    dra "Then do it, boy."
    show evertriedgator8 with dis
    p "[reyna], do you know how?"
    show evertriedgator9 with d3
    reyna "I can't do it myself since I'm not a god, but I have heard gods speaking of it."
    reyna "Come here, I'll try to give you some tips."
    scene evertriedgator10 with fade
    reyna "Based on what I know, it's all about your breathing."
    reyna "Start by taking a few deep breaths and try to feel the air flow into your nostrils and to your lungs."
    show evertriedgator11 with d3
    p "*Deep Breaths*"
    hide evertriedgator11 with d3
    reyna "Now keep breathing and try to feel the Ichor around you, the energy flowing through the air..."
    reyna "With your next breath, try to take in that Ichor, make it flow with the air filling your lungs."
    show evertriedgator11 with d3
    p "*Deep breath out*"
    play sound "audio/highPitchRinging.mp3"
    show evertriedgator12 with flash
    p "*Deep breath in*"
    p "WOAH!"
    p "(My head is throbbing, what's happening?!)"
    show evertriedgator13 with dis
    reyna "Are you okay? Is something wrong?"
    show evertriedgator14 with d3
    p "(It's fading... Just a little more...)"
    stop sound fadeout 1.0
    show evertriedgator15 with d3
    p "Oh wow, I feel amazing now!"
    show evertriedgator16 with d3
    p "I could probably run a marathon right now!"
    show evertriedgator17 with d3
    reyna "I'm relieved, I've never seen that happen before..."
    reyna "It was probably a side effect of this being the first time you do it."
    show evertriedgator18 with d3
    p "Well at least I'm fine now, well, more than fine!"
    p "I don't think I've ever felt this good in my life!"
    show evertriedgator19 with d3
    play music "audio/songs/epic.mp3"
    reyna "Wait, duck! Now!"
    play sound "audio/swordSwing.mp3"
    show evertriedgator20 with vpunch
    p "(What the fuck!)"
    p "(How did I react so fast... If it was just for her warning, I'd likely have been hit by that.)"

    scene evertriedgator21 with dis
    reyna "This is not what we agreed on, [dra]!"
    show evertriedgator22 with dis
    reyna "You said you'd only hurt him if necessary to strengthen him!"
    reyna "That blow could have seriously injured him!"
    show evertriedgator23 with d3
    dra "It was a calculated risk."
    hide evertriedgator23 with d3
    reyna "Calculated risk!? What if I hadn't warned him?!"
    show evertriedgator23 with d3
    dra "So you didn't notice."
    dra "The Ichor has enhanced his abilities even further."
    dra "Instinctually, he began to react before you even spoke."
    hide evertriedgator23 with d3
    reyna "I don't care what you saw."
    reyna "If you do something like that again, I will make you suffer pain the gods could never rival."
    p "(She... She really cares about my safety...)"
    p "(I'm still on the fence about that story she told me, but with the help she gave me with the spirits during training and now this...)"
    p "(She's not giving me any reason to doubt her motivations.)"
    show evertriedgator23 with d3
    dra "Được rồi."
    show evertriedgator24 with d3
    stop music fadeout 2.0
    dra "That dodge counts as a pass for this morning's training anyways."
    dra "If he can dodge that, he'd land a hit."
    show evertriedgator25 with d7
    show evertriedgator26 with flash
    reyna "..."
    show evertriedgator27 with dis
    p "Thank you [reyna]."
    show evertriedgator28 with d3
    reyna "There's no need to thank me, I have your back [p]."
    scene evertriedgator29 with d7
    dra "Come [p], it's time for your other trial."
    show evertriedgator30 with dis
    reyna "I doubt he'll do anything like that again, but I'll be right behind you."

label draxusFinalTrial:
    play music "audio/songs/fightUntilWeDie.mp3"
    scene draxusfinaltrial1 with fade
    dra "This should be the easiest one."
    show draxusfinaltrial2 with dis
    reyna "I see where this is going."
    show draxusfinaltrial3 with d3
    reyna "Remember when you asked me if this place is safe?"
    reyna "Well, we have a certain security measure in place to keep it free of monsters and bandits."
    show draxusfinaltrial4 with d7
    dra "This will be a test of courage."
    dra "Throw the gator into the abyss, and don't run."
    p "Sounds simple enough..."
    show draxusfinaltrial5 with d7
    p "(As long as whatever the security measure is, doesn't kill me.)"
    show draxusfinaltrial6 with dis
    show draxusfinaltrial7 with dis
    p "(Here goes nothing.)"
    p "."
    p ".."
    p "..."
    p "Is something supposed to-"
    play sound "audio/dragon.mp3"
    show draxusfinaltrial8 with vpunch
    p "Oh what the fuck!"
    play sound "audio/dragon2.mp3"
    scene draxusfinaltrial9 with d3
    "Serpent" "*Hiss*"
    "Serpent" "*Eyes you for a moment*"
    play sound "audio/dragon.mp3"
    "Serpent" "Sssso the time isss near..."
    show draxusfinaltrial8 with d3
    p "Time? What do you mean?"
    play sound "audio/dragon2.mp3"
    hide draxusfinaltrial8 with d3
    "Serpent" "*Hiss*"
    show draxusfinaltrial10 with dis
    p "*Sigh* Why can't I ever get a straight answer..."
    p "What was that?"
    show draxusfinaltrial11 with dis
    dra "You created it in the distant past. You should ask yourself that question."
    p "(In the distant past? What the fuck?)"
    show draxusfinaltrial12 with d3
    reyna "That was a pass, right?"
    hide draxusfinaltrial12 with d3
    dra "It was."
    dra "I expected the trials to take longer, after seeing you make a fool of yourself during the costume contest."
    p "Please don't remind me..."
    p "Anyways, does this mean we can go back now?"
    dra "It does."
    show draxusfinaltrial13 with d3
    reyna "Good job! That's the fastest I've seen anyone pass his tests!"
    hide draxusfinaltrial13 with d3
    dra "Don't let it get to your head."
    dra "You simply had an easier time fortifying your mind and body than I expected."
    dra "Let's head back now, if the girls are still awake, they'll be happy to see you."
    dra "You're still nowhere near ready, but you made some improvements today and proved you have what it takes."
    dra "Learning how to use Ichor to enhance yourself was the main purpose of today. The other trials were simply to test your perseverance, critical thinking, and courage."
    dra "You still have much combat training to do."
    stop music fadeout 2.0
    stop ambient fadeout 1.0
    scene black with fade

label backFromTraining:
    show backfromtraining1 with fade
    play ambient "audio/night.mp3"
    "Back in Town"
    play music "audio/songs/notBlue.mp3"
    show backfromtraining2 with dis
    p "We're back, what a relief."
    p "I didn't want to spend the night sleeping on the floor of some castle."
    p "Granted, I probably don't need to sleep anymore."
    show backfromtraining3 with d3
    reyna "You don't, but you still can."
    reyna "Nights can be long and lonely sometimes, sleeping with someone can solve both those problems."
    reyna "The girls could probably use your company right about now if they're awake. Their first day of training couldn't have been easy."
    hide backfromtraining3 with d3
    p "Honestly, I thought you were going to try to keep me for yourself tonight."
    show backfromtraining4 with d3
    reyna "As much as I would like to, I'm aware you likely have others who would love to have you for the night."
    reyna "I won't deprive them of the joy of spending time with you."
    show backfromtraining3 with d3
    reyna "Just know, my bed is always open to you."
    reyna "I have a private room in the barracks where no one will bother us."
    scene backfromtraining2 with d3
    p "I'll try talking to [bella] to see if it'd be possible to find room for you in the house."
    p "You've been a big help and I enjoyed our time together today."
    p "If you lived in the same house, you could help protect not only me, but the girls too."
    show backfromtraining3 with d3
    reyna "I'd be honored! If you have need of my services again, I'd be glad to lend you a hand..."
    show backfromtraining4 with d3
    reyna "Or more."
    scene backfromtraining2 with d3
    p "That's an offer I definitely won't pass up."
    show backfromtraining3 with d3
    reyna "Good, I'll see you tomorrow, good night [p]."
    hide backfromtraining4 with d3
    p "Good night [reyna]."
    show backfromtraining5 with dis
    p "(I should go back to [bella]'s house now. I doubt anyone will still be up at this time though...)"

    scene black with fade
    if not Tamia_path:
        $ Tamia_path = True
    show backfromtraining6 with fade
    t "[p], you're back already?"
    show backfromtraining7 with d3
    t "I take it you passed your first tests already. Did [reyna] talk to you as well?"
    show backfromtraining8 with d3
    p "Yeah, big day..."
    p "What are you doing here though?"
    hide backfromtraining8 with d3
    t "Guard duty."
    t "[bella] can handle herself just fine, she was trained by [mari] and [dra] after all."
    t "However, the others are just starting to learn."
    t "This would be [cam]'s job but she's still out assessing the state of Walton right now."
    t "..."
    t "Sit with me for a moment."
    scene backfromtraining9 with fade
    p "I've been having a lot of talks recently... What is it this time? There's a magical wheel of cheese out there that I have to find and absorb?"
    show backfromtraining10 with d3
    t "Well actually yes, but that's not what I want to talk about."
    hide backfromtraining10 with d3
    p "Of course that exists..."
    show backfromtraining10 with d3
    t "I wanted to talk about us."
    hide backfromtraining10 with d3
    p "Us?"
    show backfromtraining10 with d3
    t "Yes, I'm both your Vice-Principal, and your servant. We have to talk about how we go about this."
    hide backfromtraining10 with d3
    p "Servant? So you're like [reyna]?"
    show backfromtraining10 with d3
    t "Well yes, but not exactly."
    t "I will follow your orders, but [reyna]'s devotion is second to none."
    t "I care about you, you're a good student and a good man, but [reyna]'s entire reason for living is you."
    t "The one closest to [reyna]'s level of devotion is likely [mari], though hers is more religious in nature."
    hide backfromtraining10 with d3
    p "(Right, I should talk to her too...)"
    p "(After tonight with [reyna], I almost forgot [mari] was treating me the same way.)"
    show backfromtraining10 with d3
    t "Back to my point, while we're outside school, do with me what you will."
    t "At school however, treat me like you'd treat a VP. If the school year goes on as usual that is..."
    t "I need my cover at work to keep an eye on what's going on in town... I also enjoy the job a lot."
    t "I can give you a pass to skip out on school for extended periods of time, but you need to come occasionally."
    hide backfromtraining10 with d3
    p "Right, that makes sense..."
    p "So, when you say \"Do with me what you will\"..."
    show backfromtraining11 with d3
    t "I see where you're going with this."
    t "I'm not opposed to it, but you'll have to work for it... Just a little at least."
    t "I can't deny you've intrigued me since I met you."
    p "(Nice.)"
    t "If you clean the school pool after classes one day, you just might find me there."
    t "Getting a tan, all by myself..."
    scene backfromtraining9 with d3
    p "I'll remember that, it'd be a shame if no one kept you company."
    show backfromtraining12 with d3
    t "Mhmm..."
    show backfromtraining10 with d3
    t "So, what are your plans for the night?"
    scene backfromtraining9 with d3
    p "I have no idea, I don't really know what I can do around here."
    show backfromtraining10 with d3
    t "You could always just go to sleep, but you could also visit the fairy grove."
    t "The fairies are tiny and look like little balls of light."
    t "It could be interesting since you've never seen them."
    t "Besides, something interesting could happen."
    hide backfromtraining10 with d3
    p "Really? Where is it?"
    show backfromtraining10 with d3
    t "Head towards the forest to the east and keep walking straight. You'll find it easily, it lights up at night."
    t "There shouldn't be any dangers around there, the fairies ward off monsters."
    hide backfromtraining10 with d3
    p "Thank you [t], I'll consider it! See you later."
    show backfromtraining10 with d3
    t "Bye [p], have a good night!"
    show backfromtraining13 with dis
    p "(What should I do?)"
    menu:
        "Ghé ao tiên":
            stop music fadeout 1.0
            stop ambient fadeout 1.0
            jump meetFairyQueen
        "Đi ngủ":

            stop music fadeout 1.0
            stop ambient fadeout 1.0
            jump afterFairyMeetSleep

label afterFairyMeetSleep:
    scene afterfairymeetsleep1 with fade
    p "(With [cam] out on a mission and everyone else sleeping, there's nothing left for me to do tonight.)"
    p "(I'll try to sleep, I just want to pass time at this point.)"
    play music "audio/songs/moonrise.mp3"
    show afterfairymeetsleep2 with fade
    p "(I should be careful not to wake her up.)"
    show afterfairymeetsleep3 with dis
    p "(She looks so peaceful.)"
    p "(She's a real beauty...)"
    show afterfairymeetsleep4 with d3
    bella "[p]? Back already?"
    show afterfairymeetsleep5 with d3
    p "Yes, sorry if I woke you up."
    hide afterfairymeetsleep5 with d3
    bella "It's ok, get in bed."
    bella "I want to cuddle."
    p "(My heart just skipped a beat.)"
    if patch:
        p "(How can my own sister have me feeling this way...)"
    show afterfairymeetsleep7 with fade
    bella "Goodnight, I love you [p]."
    menu:
        "Đáp lại":
            show afterfairymeetsleep6 with d3
            $ bella_love += 2
            p "I love you too, [bella]."
        "Im lặng vì mới gặp":


            show afterfairymeetsleep8 with d3
            p "(I understand how she might feel this way, having known me as a baby and waiting to meet me...)"
            p "(However, I'll need more time to feel comfortable saying it back to her honestly.)"
    stop music fadeout 2.0
    scene black with fade

label bellaBedNightmare:
    scene bellabednightmare1 with fade
    p "(Morning already, why didn't [bella] wake me up?)"
    play music "audio/songs/primitiveTraces.mp3"
    show bellabednightmare2 with d3
    p "[bella]!"
    p "No no no, this can't be happening."
    show bellabednightmare3 with d3
    p "You just came back into my life!"
    p "Wake up! Please!"
    show bellabednightmareVideo with d3
    p "Dad..."
    p "(Did I get [bella] killed too?)"
    p "It's all..."
    p "It's all my fault?"
    scene bellabednightmare4 with dis
    p "It's all my fault!" (multiple=2)
    "Voice" "{size=-10}You are cursed.{/size}" (multiple=2)
    show bellabednightmare5 with d3
    p "It's all my fault!" (multiple=2)
    "Voice" "{size=-10}You should have died instead.{/size}" (multiple=2)
    show bellabednightmare6 with d3
    p "It's all my fault!" (multiple=2)
    "Voice" "{size=-10}End it.{/size}" (multiple=2)
    play sound "audio/floorThud.mp3"
    show bellabednightmare7 with vpunch
    p "It's all my fault!" (multiple=2)
    "Voice" "{size=-10}Your existence brings suffering.{/size}" (multiple=2)
    show bellabednightmare8 with d3
    p "It's all my fault!" (multiple=2)
    bella "It's ok..." (multiple=2)
    show bellabednightmare9 with d3
    p "It's all my fault!" (multiple=2)
    bella "It's not your fault!" (multiple=2)
    scene bellabednightmare10 with flash
    bella "Please wake up!"
    stop music fadeout 2.0
    show bellabednightmare11 with d3
    p "...[bella]?"
    show bellabednightmare12 with d3
    bella "It's ok now, it was just a nightmare."
    play music "audio/songs/lessThanEndless.mp3" fadein 2.0
    bella "Lean on me, I've got you."
    show bellabednightmare13 with dis
    bella "That's it, just take some nice deep breaths..."
    show bellabednightmare14 with d3
    p "*Taking deep breaths*"
    hide bellabednightmare14 with d3
    bella "Good, let's get back into the bed, you can tell me about it if you think it'll help."
    bella "It's up to you."
    bella "Whatever you chose, you won't be alone."
    scene bellabednightmare15 with fade
    bella "Can you tell me what happened?"
    bella "When I woke up, you kept repeating \"It's all my fault\"."
    bella "Your eyes were open but it's like you were in a trance."
    menu:
        "Kể cho cô ấy":
            $ bella_love += 3
            jump tellBellaNightmare
        "Đừng kể":


            show bellabednightmare16 with d3
            $ bella_love -= 1
            p "I'd rather not talk about it, to be honest."
            p "I just want to forget it ever happened."
            hide bellabednightmare16 with d3
            bella "Alright..."
            stop music fadeout 2.0
            bella "If you change your mind, you can always speak to me..."


label seeFamFreeRoam:
    scene seefamfreeroam with fade
    if not natalieQuartermasterDone or not jAndMTrainingDone or not aAndtTalk or not ecAndmariDone:

        menu:
            "[e] and [mari]" if not ecAndmariDone:
                jump ecAndmariExperiment

            "Check on [n] and [lil]" if not natalieQuartermasterDone:
                jump natalieQuartermaster

            "[j] and [m] training" if not jAndMTrainingDone:
                jump jAndMTraining

            "[a] and [t]" if not aAndtTalk:
                jump aAndtTalkBrother
    else:


        p "(All I have left to do now is to go meet [mari] and [e].)"
        p "(It seems like we might finally get some answers about [e].)"
        p "(I wonder what it could be...)"
        p "(She has no soul, so she's clearly not human. But [mari] would have known if she was a god...)"
        p "(Well there's no point in standing around, it's time I go see her and we find out for ourselves.)"
        jump emilyArchangelAwakening




label natalieQuartermaster:
    $ natalieQuartermasterDone = True
    play music "audio/songs/notBlue.mp3"
    scene nataliequartermaster1 with fade
    $ lillyMet = True
    p "(There she is, and she brought [lil]!)"
    p "(Who's that beefy short dude though?)"
    show nataliequartermaster2 with dis
    n "Oh, hi [p]! I wasn't expecting you to be back so soon!"
    show nataliequartermaster3 with d3
    p "Training went better than [dra] expected, so I got to come home late last night!"
    hide nataliequartermaster3 with d3
    n "That's good! I guess I should probably introduce you two since you're here now."
    show nataliequartermaster4 with d3
    n "This is the Oathbound's quartermaster, his name is uhh..."
    n "[testi]."
    show nataliequartermaster5 with d3
    p "[testi]?"
    show nataliequartermaster6 with d3
    testi "It's pronounced Test-ih-kleez, like Heracles."
    testi "I, in fact, do not have testicles, so don't call me that."
    show nataliequartermaster8 with d3
    p "Umm... Good to know..."

    show nataliequartermaster7 with d3
    play sound "audio/memeBoom.wav"
    lil "What's a testicle?"
    hide nataliequartermaster7 with d3
    testi "..."
    scene nataliequartermaster9 with d5
    show nataliequartermaster10 with d5
    show nataliequartermaster11 with d5
    play sound "audio/ballBounce.mp3"
    testi "Look, a bouncy ball!"
    show nataliequartermaster12 with d3
    lil "Yay!"
    p "(Thank god!)"
    p "(Where'd he even get that from though?)"
    scene nataliequartermaster6 with d3
    testi "Close call."
    testi "Anyways, if you need anything, come to me."
    testi "I can build nearly anything, and anything I can't make, my dwarven brothers can."
    p "(So he's a dwarf, that explains why he looks like that.)"
    testi "I'm nearly done building a waystone for your friends and family to freely travel between Agartha and your home."
    show nataliequartermaster13 with d3
    p "That'll be really useful! Thank you!"
    show nataliequartermaster14 with d3
    testi "My pleasure."
    scene nataliequartermaster15 with d3
    p "How come you're here though, are you having something made?"
    show nataliequartermaster16 with d3
    n "I just finished my aptitude tests!"
    n "I don't have any magic, so they sent me here to have magically augmented weaponry made for me."
    n "Normal guns won't work too great on monsters, so [testi] will solve that problem for me."
    scene nataliequartermaster14 with d3
    testi "Well not me, but my sister [jen] is an expert on magic weaponry."
    testi "She'll cook up something great for [n]."
    show nataliequartermaster13 with d3
    p "Oh, that's pretty cool!"
    show nataliequartermaster16 with d3
    n "I never thought my police training would be useful for fighting monsters, the idea is a little exciting!"
    n "Anyways, I'm going to see [lil]'s unicorn, you should come with us."
    n "With everything that's happened, we haven't spent much time together in a while now."
    show nataliequartermaster15 with d3
    p "Sure! That actually sounds like fun, I've never seen a unicorn before."
    hide nataliequartermaster15 with d3
    n "I doubt you would have. *Giggles*"
    n "It's just a short walk away, we'll be there in a few minutes."
    scene black with fade

label natalieLillyUnicorn:
    show natalielillyunicorn1 with fade
    lil "Sparkles! I'm back!"
    play sound "audio/horse.mp3"
    show natalielillyunicorn2 with dis
    lil "Let's go play!"
    show natalielillyunicorn3 with d3
    p "It's uhh... Not as majestic as I expected, but still, it's pretty cool."
    p "Is it safe to just let her play with it alone like that?"
    show natalielillyunicorn4 with d3
    n "I'll keep an eye on her but it should be fine, I saw her playing with it earlier and it was very gentle."
    n "She's also pretty smart and careful for her age, so I'm not too worried."
    show natalielillyunicorn5 with d3
    if Natalie_path:
        n "Come. Sit."
    else:
        n "Come sit with me."
    show natalielillyunicorn6 with d3
    if Natalie_path:
        n "We haven't spent some time together like this since our little date."
        n "I miss this."
        show natalielillyunicorn7 with d3
        p "It does feel good to be able to relax a little, it feels normal for once."
        p "No life changing revelations, no threats to our life..."
        p "Just us sitting together..." (multiple=2)
        lil "Faster Sparkles!" (multiple=2)
        p "...And a small child riding a unicorn."
        hide natalielillyunicorn7 with d3
        n "*Khúc khích*"
        show natalielillyunicorn8 with d7
        n "Things have gotten pretty out of hand if this is our new normal."
        n "Though, if there are more moments like these in store for us, I don't mind."
        show natalielillyunicorn9 with d3
        p "You really don't mind?"
        p "I kind of dragged you into a huge mess after all..."
        show natalielillyunicorn10 with d3
        n "Sweetie... You think I didn't know I was getting myself into a mess by bringing you home?"
        n "I might not have known the scale of the mess, but I still made the choice, and I stand by it."
        hide natalielillyunicorn10 with d3
        p "What about the girls though?"
        p "They didn't make that choice..."
        show natalielillyunicorn10 with d3
        n "Do you really have to ask?"
        n "Go ask them to stay away from you, you'll see what they'd choose."
        n "That is, if [m] doesn't punt you all the way back to Walton for even suggesting it."
        hide natalielillyunicorn10 with d3
        p "(She's got a point.)"
        p "What about your personal life? I remember you talked about downloading those dating apps..."
        p "Do you even have time for that anymore?"
        show natalielillyunicorn10 with d3
        n "Oh, those? I deleted them a while ago."
        hide natalielillyunicorn10 with d3
        p "What? Why?"
        show natalielillyunicorn10 with d3
        n "Haven't I made it obvious?"
        if ntouch:
            n "Especially with how our date ended."
        n "I hadn't noticed until you opened my eyes, I have everything I need right here."
        p "(Does she mean...)"
        n "I don't need any other man."
        n "I just hadn't realized it yet."






    play sound "audio/horseRun.mp3"
    show natalielillyunicorn14 with hpunch
    lil "Yipeee!"
    scene natalielillyunicorn10 with d3
    n "*Khúc khích*"
    n "They sure seem to be having a lot of fun!"
    show natalielillyunicorn9 with d3
    p "What are we going to do about her though? Doen't she have family looking for her?"
    show natalielillyunicorn15 with d3
    n "Sadly, she doesn't..."
    n "I called my boss last night to ask him, and so that she wouldn't be declared missing."
    n "Her parents died in a car accident when she was a baby."
    n "Her grandfather and brother were all she had."
    show natalielillyunicorn18 with d3
    p "Poor girl... What are we gonna do?"
    show natalielillyunicorn16 with d3
    n "Welllll..."
    show natalielillyunicorn17 with d3
    p "You adopted her didn't you."
    hide natalielillyunicorn17 with d3
    n "I may have pulled a few strings to get temporary custody until we get back to Walton."
    show natalielillyunicorn17 with d3
    p "And then?"
    hide natalielillyunicorn17 with d3
    n "You already know my answer."
    p "(So she's adopting her after all.)"
    p "(I can't say I'm surprised, she {i}did{/i} always have a soft spot for kids with dead families...)"
    show natalielillyunicorn19 with d3
    p "So I'm gonna have another sister? That makes... 6 now?"
    p "([e], [m], [j], [cam], [bella], and [lil]... Yup, 6.)"
    show natalielillyunicorn20 with d3
    if Natalie_path:
        n "I was thinking you could be a dad as well as a brother actually. Well at least a father figure."
        show natalielillyunicorn21 with d3
        n "After all, you're the man of the house now."
        p "(Freud would have a field day with my thoughts right about now...)"
        hide natalielillyunicorn21 with d3
        n "Besides, I just know you'd be great for the job."
    else:
        n "I was thinking you could be more of a fatherly figure as well as a brother actually."
    n "I know it's a lot to ask, but you don't have to immediately start taking on any responsibilities."
    n "If you take any responsibilies onto yourself, it'll be up to you."
    n "I just worry that if she doesn't have a strong male figure to look up to, she could develop anxiety with all the family instability she's had."
    n "I had to work hard to prevent that with the girls when I was widowed, and then with you after the adoption."
    hide natalielillyunicorn20 with d3
    p "(This doesn't sound too bad honestly.)"
    p "Alright."
    scene natalielillyunicorn20 with d3
    n "Great! You'll see, she's a little sweetheart."
    n "I'm about to go teach her some karate and self defense, it'll be great for her confidence."
    n "Do you want to come with me?"
    menu:
        "Có":
            $ n_love += 2
            $ lillyKarateTraining = True
            n "Great! I'll let her play a little longer and we'll get going soon!"
            stop music fadeout 2.0
        "Không":

            n "Alright I understand, you're a busy man! This was nice, I hope we can spend some more time together soon."
            n "Go see the girls if you haven't yet, they'll likely have a lot to talk about."
            show natalielillyunicorn19 with d3
            p "Alright, see you later."
            stop music fadeout 2.0
            jump seeFamFreeRoam

label lillyKarate:
    scene lillykarate1 with fade
    play music "audio/songs/pathOfASamurai.mp3"
    n "Are you ready [lil]?"
    show lillykarate2 with d3
    lil "Có!"
    show lillykarate3 with d3
    lil "I want to kick some butt!"
    p "(She's really into this! It's adorable.)"
    show lillykarate4 with d3
    n "Great! Let's try out this new tool [testi] gave us!"
    p "What is that?"
    n "Just watch."
    show lillykarate5 with dis
    play sound "audio/woodHit.mp3"
    show lillykarate6 with d3
    p "..."
    play sound "audio/magicCast1.mp3"
    scene lillykarate7 with flash
    lil "Cool!"
    n "Right?"
    show lillykarate8 with d3
    p "That's awesome actually!"
    n "It gives her someone her own size to spar with!"
    show lillykarate9 with d3
    n "It even adjusts its skill and strength based on its opponents power!"
    scene lillykarate10 with d3
    p "Huh?"
    play sound "audio/explosionBlast.mp3"
    show lillykarate11 with vpunch

    play sound "audio/explosionThump.mp3" 
    with hpunch
    pause 0.1
    play sound "audio/explosionGrenade.mp3"
    show lillykarate12 with hpunch
    p "(Fuck, that actually kind of hurt.)"
    p "(More importantly, I couldn't even sense its attack to react like I did with [dra]...)"
    p "(Something like this but a little stronger could be really useful for training.)"
    show lillykarate13 with d3
    lil "Why did you hurt him!? That was mean!"
    show lillykarate14 with d3
    p "Don't worry [lil]! Look I'm ok!"
    p "She just got me by surprise."
    show lillykarate15 with d3
    lil "Wow! You're really strong!"
    lil "Can you teach me to be strong too!?"
    show lillykarate16 with d3
    p "(I can't exactly teach her to use Ichor... Maybe I can indulge her and teach her a few moves though. It seems like she'd really like that.)"
    p "I can teach you a few special techniques if you'd like."
    hide lillykarate16 with d3
    lil "Yay!"
    show lillykarate16 with d3
    p "Come over here, they're secret techniques only you can learn!"
    p "(This should give [n] a good laugh.)"
    show lillykarate17 with d3
    lil "Teach me! Teach me!"
    scene lillykarate18 with d3
    n "What are you up to over there?"
    show lillykarate19 with d3
    p "Nothing!"
    lil "Yeah!"
    show lillykarate20 with d3
    n "Mhmm."
    show lillykarate21 with dis
    p "You got all that?"
    stop music fadeout 2.0
    show lillykarate22 with d1
    hide lillykarate22 with d1
    show lillykarate22 with d1
    hide lillykarate22 with d1
    lil "Mhm!"
    p "Good, now get into position!"
    scene lillykarate23 with dis
    p "Ready?"
    p "Set?"
    play music "<from 30>audio/songs/back2back.mp3"
    p "GO!"

    show lillykarate24 with flash
    p "Clothesline her!"
    play sound "audio/explosionThump.mp3"
    show lillykarate25 with hpunch
    p "Good job!"
    show lillykarate26 with dis
    p "Now the ultimate move!"
    play sound "audio/dullHit.mp3"
    show lillykarate27 with vpunch
    p "The People's Elbow!"
    show lillykarate28 with d3
    n "That was amazing [lil]! Good job!"
    show lillykarate29 with d3
    lil "Was I good?"
    show lillykarate30 with d3
    p "That was perfect! You did really well!"
    p "(Wow, I wasn't expecting her to execute it so perfectly.)"
    show lillykarate31 with d3
    n "You're a natural! I'm glad I brought you along."
    stop music fadeout 5.0
    n "Look at her, she's already trying to get your approval!"
    show black with fade
    "Later"
    jump seeFamFreeRoam




label aAndtTalkBrother:
    $ aAndtTalk = True
    play music "audio/songs/nostalgicMoments.mp3" fadein 3.0
    scene aandttalkbrother1 with fade
    t "Oh hey [p], we were just talking about you."
    show aandttalkbrother2 with d3
    p "You were?"
    hide aandttalkbrother2 with d3
    t "Yeah, I was telling [a] about what you really are."
    show aandttalkbrother2 with d3
    p "Oh... Right."
    show aandttalkbrother3 with d3
    a "It's pretty cool, but kind of hard to believe..."
    show aandttalkbrother4 with d3
    p "Tell me about it, around this time last year, I was just some dude playing video games in my room..."
    scene aandttalkbrother1 with d3
    t "You were never {i}just{/i} some guy."
    show aandttalkbrother2 with d3
    p "I wasn't, but life was easier when I thought I was."
    show aandttalkbrother5 with d3
    a "Tell me about it... I wish I could just go back in time and spend time with my brother like I used to."
    a "Now with what I know about him, I don't know how to feel anymore..."
    show aandttalkbrother6 with d3
    p "Ý cậu là sao?"
    hide aandttalkbrother6 with d3
    a "No one told you?"
    a "My brother was in the Order of Dagon, that's why he was killed..."
    show aandttalkbrother7 with d3
    t "The Order places a curse of demonic protection on their members and loved ones."
    t "The curse makes lesser demons see the afflicted as their superior in the chain of command."
    t "That's how [a] and [j] survived their encounter with the soulrender."
    show aandttalkbrother8 with d3
    a "I don't know what he was thinking... I still love him and I'm thankful it saved me but still..."
    a "What kind of horrible things did he do as a member of the Order..."
    hide aandttalkbrother8 with d3
    t "The Order is skilled when it comes to recruiting people, they pick people they can manipulate."
    t "That doesn't mean he was weak, he simply may not have had much faith in humanity's survival."
    show aandttalkbrother9 with d3
    p "If he felt both hopeless and powerless, I can see how he'd fall for it."
    p "He probably also wanted to find a way to keep you safe if he thought humanity was in trouble."
    hide aandttalkbrother9 with d3
    t "Right, people who care deeply about someone in their life are easily manipulated by the Order."
    t "If you can convince someone that joining you is the only way they can protect those they love, then that person will be willing to do a lot to obtain that protection."
    scene aandttalkbrother8 with d3
    a "That's a good point..."
    a "Dwelling on it won't change what happened, can we just talk about something else?"
    menu:
        "Sao bạn mặc vậy?":
            show aandttalkbrother10 with d3
            a "You mean this outfit?"
    show aandttalkbrother11 with dis
    a "[t] is training me with swords! She gave me this outfit to have better mobility."
    show aandttalkbrother12 with d3
    menu:
        "Trông hợp với bạn":
            $ a_love += 2
            p "It looks good on you! How are you liking her training?"
            show aandttalkbrother13 with d3
            a "Thanks! I really like it so far!"
        "{i}Đừng khen{/i}":

            p "How are you liking the training so far?"
            show aandttalkbrother13 with d3
            a "I really like it so far!"

    if Tamia_path:
        show aandttalkbrother14 with d3

    a "[t] is an incredible teacher and really good with swords!"

    if Tamia_path:
        hide aandttalkbrother14 with d3

    a "I'll probably stay here to train, I don't want to go back to Walton any time soon."
    scene aandttalkbrother15 with d3
    p "How come? What about your family?"
    show aandttalkbrother13 with d3
    a "My parents likely haven't even realized I'm gone."
    a "They've barely been present in my life."
    a "With everything that's happened, [t] has supported me more they have."
    a "I've been having a blast since I came here."
    a "I don't have to dread going home and avoiding my parents for once!"
    a "I'm an adult now anyways, they can't stop me from leaving and cutting contact."
    if Ariaprego:
        show aandttalkbrother17 with d3
        a "Besides, there's something else I need to talk to you about..."
        a "...In private."
        show aandttalkbrother18 with d3
        p "(What's this about? She seems nervous...)"
        p "Umm sure, come inside."
        stop music fadeout 1.0
        jump ariaPregnancyAnnouncement
    else:

        hide aandttalkbrother13 with d3
        p "I'm glad to hear you're having a good time at least!"
        p "I've gotta get going right now, I have a few things I need to do before nightfall, but I'll see you around."
        show aandttalkbrother16 with d3
        a "Alright, see you later [p]!" (multiple=2)
        t "Bye [p]." (multiple=2)
        scene black with fade
        stop music fadeout 2.0
        jump seeFamFreeRoam

label ecAndmariExperiment:
    $ ecAndmariDone = True
    scene ecandmariexperiment1 with fade
    play music "audio/songs/norn.mp3" fadein 3.0
    e "Oh, hey [p]! What are you doing here?"
    show ecandmariexperiment2 with d3
    p "I came to see how you were doing, what's [mari] up to?"
    show ecandmariexperiment3 with d3
    mari "I'm trying to figure out what the energy inside [e] is."
    mari "As you've heard, she's tied to you in some way, and proximity seems to amplify that energy."
    mari "This here is a visual representation of her spirit, but it's highly unusual."
    mari "For one, she doesn't seem to have a soul covering her spirit, though this is clearly not the spirit of a god."
    mari "Secondly, it's been increasing in size for a while, and when you walked into the room, it grew significantly bigger..."
    mari "Could you try touching her my lord?"
    hide ecandmariexperiment3 with d3
    p "Sure, I guess."
    show ecandmariexperiment4 with d3
    mari "Interesting."
    mari "Try something more intimate."
    p "Okay."
    show ecandmariexperiment5 with d3
    p "For the scienctific process of course."
    p "(This worked with [j], why not give it a shot here?)"
    show ecandmariexperiment6 with d3
    e "Magic..."
    hide ecandmariexperiment6 with d3
    p "\"Any sufficiently advanced science is indistinguishable from magic\""
    mari "Correct, as expected from my lord."
    p "(I was just trying to justify myself, but okay.)"
    if Emily_path:
        show ecandmariexperiment6 with d3
        e "You really don't have to justify yourself if you want to touch me [p]..."
    show ecandmariexperiment7 with d3
    mari "You are simply fascinating [e]."
    mari "I've never seen anything like this, I have some theories but they're currently very loose."
    mari "I need [p] to stimulate you."
    mari "Contact, connection, and emotion seem to be the key."
    mari "The greater the stimulation, the better the chance of me pinpointing what you are."
    show ecandmariexperiment8 with d3
    e "What are you suggesting exactly?"
    hide ecandmariexperiment8 with d3
    mari "He must bring you to orgasm."
    if Emily_path:
        p "Nice." (multiple=2)
        e "Right here?" (multiple=2)
        scene ecandmariexperiment7 with d3
        mari "Yes, I need to observe you."
        p "(Kinky.)"
        show ecandmariexperiment9 with d3
        e "Uhmm alright then..."
        e "I'm not opposed to it, it's just embarrassing..."
        e "I guess it's alright though since it's with you [p]."
        jump emilyMarianneFuck
    else:
        p "Nice." (multiple=2)
        e "Are you sure?" (multiple=2)
        scene ecandmariexperiment7 with d3
        mari "Yes, I need to observe the effects."
        show ecandmariexperiment9 with d3
        e "This is really weird, but I need to find out what's going on with me."
        e "I trust you [p], I can do this."
        jump emilyMarianneFuck

label jAndMTraining:
    $ jAndMTrainingDone = True
    scene jandmtraining1 with fade
    play music "audio/songs/spoiledBrat.mp3"
    m "DROP AND GIVE ME 20!"
    show jandmtraining2 with d3
    j "I can't feel my arms! I can't keep going with this outfit on..."
    j "It's too hot!"
    hide jandmtraining2 with d3
    m "Stop talking back and treat me with respect, maggot!"
    show jandmtraining3 with d3
    j "Eww maggots!"
    hide jandmtraining3 with d3
    m "That's it, 20 more pushups!"
    show jandmtraining2 with d3
    j "What?!"
    show jandmtraining4 with d3
    hide jandmtraining2
    m "That's another 20!"
    show jandmtraining3 with d3
    j "Fine..."
    hide jandmtraining3 with d3
    m "What was that!?"
    show jandmtraining5 with d3
    j "Yes sir!"
    p "(Poor [j], what did I just walk in on?)"
    scene jandmtraining6 with d3
    m "Oh, hi [p]!"
    menu:
        "Tôi thích diện mạo mới của bạn":
            $ m_love += 2
            show jandmtraining7 with d3
            m "Mhmm."
            show jandmtraining8 with d3
            m "I bet you do."
            p "(Goddamn, those are huge!)"
        "Bạn đang mặc gì?":


            show jandmtraining8 with d3
            m "This? It's just my new combat and training outfit."
            p "(Combat outfit?)"
    show jandmtraining9 with d3
    p "Where did you even get something like that?"
    show jandmtraining10 with d3
    m "The quartermaster. He had a ton of outfits to choose from."
    show jandmtraining11 with d3
    m "[j] went for something that covers her up a little more."
    m "Thank god for that, with her clumsiness, she'll need to be able to survive a hit or two."
    m "I think she's starting to see why I went with something a little more breathable though."
    m "..."
    scene jandmtraining11 with hpunch
    m "WHY AREN'T YOU MOVING! FIX YOUR DAMN FORM WHILE YOU'RE AT IT, YOU MONKEY!"
    m "UNLESS YOU'RE WAITING TO BE PENETRATED BY HIM, CLOSE YOUR DAMN LEGS!"
    show jandmtraining12 with dis
    m "{i}Sighs{/i}"
    m "How did no one ever teach her to do a proper pushup..."
    show jandmtraining13 with d3
    p "Don't you think you're going a little hard on her?"
    show jandmtraining14 with d3
    m "I know, I have no choice though..."
    hide jandmtraining14 with d3
    m "..."
    show jandmtraining14 with d3
    m "Come with me for a second."
    show jandmtraining15 with d3
    m "Keep going until we're back!"
    stop music fadeout 2.0
    scene jandmtraining16 with fade
    m "We should be far enough."
    show jandmtraining17 with d3
    m "A little break could do some good anyways."
    show jandmtraining18 with d3
    p "What about [j]? She needs a break too."
    hide jandmtraining18 with d3
    play music "audio/songs/lofi.mp3"
    m "Why do you think I brought us here?"
    m "She's behind the boulder where we can't see her. She'll get to stop the pushups without thinking I'm going easy on her."
    m "When she hears us coming back, she'll start again."
    show jandmtraining18 with d3
    p "That's... That's actually thoughtful."
    p "In a... [m] kind of way."
    show jandmtraining19 with d3
    m "What's that supposed to mean?"
    scene jandmtraining20 with fade
    p "Why don't you want her to think you're going easy on her?"
    p "Based on what I saw, I don't think giving her a break after all this is exactly {i}going easy{/i}..."
    m "..."
    show jandmtraining21 with d3
    m "In all the time you've known [j], how many times have you seen her go through any actual stress?"
    m "Any hardships? Problems? Trauma?"
    m "She's had it easy, a simple life surrounded by people who are ready to do anything to help her."
    show jandmtraining22 with d3
    m "It's turned her into the happy goofball she is today, and I'd have it no other way."
    hide jandmtraining22 with d3
    m "The problem is... She's a fish out of water right now."
    m "Hell... We all are."
    m "But because of the way she is, she's in way over her head and doesn't even realize it."
    m "She has no memory of what happened that night."
    m "I talked to her and the last thing she remembers is leaving the bar with [a] and the new friends they had made."
    m "We told her some of what happened, but none of us could bring ourselves to tell her the full truth of it."
    m "How do you think she'd be handling it right now if she didn't drink so much that night?"
    m "If she remembered her friends from the bar being slaughtered in front of her by some demon?"
    hide jandmtraining21 with d3
    p "She..."
    p "..."
    p "Honestly, I don't know."
    p "I'd like to think she'd be coping well with all of us here... but I don't know how she'd handle it."
    show jandmtraining21 with d3
    m "Exactly."
    m "All of us are struggling already. Even [e]."
    m "She's a strong girl and she's kept up her smile, but I can practically smell her anxiety."
    m "I can tell she's terrified about that talk we had yesterday."
    m "She was treated a little differently as a kid because of her eye, but to hear she might have some sort of magic abilities has flipped her world on its head."
    m "Try to keep an eye on her, lighten her mood in some way."
    m "I'll watch out for [j]."
    hide jandmtraining21 with d3
    p "How is yelling at [j] gonna help her though?"
    show jandmtraining21 with d3
    m "I'm teaching her to deal with stress and adversity while making her stronger."
    m "Don't worry, I'll figure out some type of reward for her at the end of the day."
    m "It'll make her happy and subconsciously reinforce the idea that working though your pain is good."
    hide jandmtraining21 with d3
    p "The good old skinner box technique."
    show jandmtraining22 with d3
    m "Don't say it like that, you make it sound like I'm treating her like a rat."
    show jandmtraining23 with d3
    p "Well..."
    hide jandmtraining23 with d3
    m "Alright alright, shut it."
    m "Oh! I forgot to tell you, the quartermaster gave me something for you."
    show jandmtraining23 with d3
    p "Really? What is it?"
    hide jandmtraining23 with d3
    m "I'm not sure, he calls them \"Ario's Magic Pants\". I have no idea what they do though."
    m "I left them in [bella]'s room for you to try on."
    show jandmtraining24 with d3
    m "I'll go tell [j] she can stop."
    m "I'm curious to see these pants for myself, and she's in desperate need of a shower."
    scene black with fade

label arioPants:
    scene ariopants1 with fade
    $ arioMagicPantsObtained = True
    p "Oh!"
    p "Sorry [bella], I should have knocked in case you were changing."
    show ariopants2 with d3
    bella "Don't worry about it, as long as you're here, this is your room too."
    show ariopants3 with d3
    bella "Are those yours by the way?"
    show ariopants4 with d3
    p "(Huh... They look like normal pants, that's gotta be them though.)"
    show ariopants5 with d3
    p "I guess so."
    p "Apparently the quartermaster told [m] to give them to me."
    show ariopants6 with flash
    p "Wait... What?"
    show ariopants7 with d3
    bella "I know what those are!"
    show ariopants8 with d3
    bella "They're Ario's newest creation!"
    scene ariopants9 with d3
    bella "Magic pants that change based on what you need most in any situation!"
    bella "They can become a swimsuit, armour or even-" (multiple=2)
    p "Be careful [bella], your towel's-" (multiple=2)
    play sound "audio/clothes1.mp3"
    show ariopants10 with d3
    p "..."
    play sound "audio/rainbow.mp3"
    show ariopants11 with d3
    p "(Fuck.)"
    show ariopants12 with d3
    p "(These must be some dumbass pants, if they thought what I needed most right now was for my dick to come out...)"
    bella "Huge..." (multiple=2)
    m "Hey [p], did you try the pants on yet?" (multiple=2)
    p "(Hold on, they just might be genius...)"
    show ariopants13 with d3
    bella "..."
    show ariopants14 with d3
    m "..."
    hide ariopants14 with d3
    bella "..."
    show ariopants14 with d3
    m "..."
    show ariopants15 with d3
    pause 0.7
    show ariopants16 with d3
    pause 0.7
    show ariopants17 with d3
    p "(Damn. [m]'s a real one.)"
    show ariopants18 with d3
    bella "I, uhh."
    bella "I'll go clear things up with her..."
    show ariopants19 with d3
    p "(I can already tell, these pants will be fun.)"
    stop music fadeout 2.0
    jump seeFamFreeRoam


label emilyArchangelAwakening:
    play music "audio/songs/unsolvedIssues.mp3"
    scene emilyarchangelawakening1 with fade
    p "So uhh..."
    p "Why are we staring at this statue exactly?"
    show emilyarchangelawakening2 with d3
    mari "Have you ever heard of Lu Dongbin?"
    show emilyarchangelawakening3 with d3
    p "The name rings a bell, I have no idea where from though..."
    hide emilyarchangelawakening3 with d3
    mari "You've likely come across his name if you did research about the Jade Books."
    mari "He had one of them after all."
    mari "He was an immortal Chinese Scholar during the Tang Dynasty."
    mari "That was before he left the country to join the Oathbound."
    mari "He found an artifact while searching for the Garden of Eden, and began to have visions of another time."
    mari "He was always eccentric, so nobody gave it much thought."
    mari "One day, he suddenly announced that he had to preserve himself for a greater purpose."
    mari "He claimed that the artifact had to be kept safe for someone."
    mari "Being the stubborn man he was, no one could stop him and he placed a powerful curse of petrification on himself, essentially freezing himself in time..."
    mari "He said that only the touch of an archangel would wake him."
    mari "That's where you come in [e]."
    show emilyarchangelawakening4 with d3
    e "Me?!"
    hide emilyarchangelawakening4 with d3
    mari "There is a chance, however slim, that you just might be the archangel he was speaking of."
    show emilyarchangelawakening4 with d3
    e "There's no way I could be an archangel, I'm just human!"
    hide emilyarchangelawakening4 with d3
    mari "It would be unprecedented, however it's the only logical conclusion I could come to."
    mari "Your spirit was unlike anything I've ever seen, and the fact you had no soul covering it already proves you're not human."
    mari "I have never seen an angel for myself to be fair, but your spirit felt like the polar opposite of that of a demon."
    mari "Just touch him, we'll see if I'm correct."
    mari "Just know, no matter what happens, you'll be okay."
    mari "You have [p] by your side, he wouldn't let harm come to you."
    show emilyarchangelawakening4 with d3
    e "I don't like this..."
    e "I seriously doubt I'm anything like an archangel."
    scene emilyarchangelawakening4b with d3
    e "Anh nghĩ sao?"
    show emilyarchangelawakening4c with d3
    p "..."
    p "I feel like if you were an archangel, we'd have somehow figured it out by now."
    p "To be fair though, I had no idea I was a god until recently..."
    p "The fact you don't have a soul is surprising though... I think this could be worth a shot."
    hide emilyarchangelawakening4c with d3
    e "You think so?"
    show emilyarchangelawakening4c with d3
    p "I do."
    p "Not knowing how we're connected won't change the fact that the connection exists."
    p "Besides, like [mari] said, I'll be with you throughout all this."
    p "You don't have to worry."
    hide emilyarchangelawakening4c with d3
    e "Alright then, I'll do it...."
    show emilyarchangelawakening5 with d3
    p "(Anyways, while I don't know what she is, I don't think it'd be an archangel...)"
    show emilyarchangelawakening6 with dis
    stop music fadeout 1.0
    play ambient "audio/rumble.mp3"
    e "..."
    play music "audio/songs/emptyPromises.mp3" 
    p "(It's doing something... Of course.)"
    show white with flash
    pause 0.3
    show emilyarchangelawakening7a with flash
    stop ambient fadeout 1.0
    dong "Gì-"
    show emilyarchangelawakening7b with dis
    pause 0.5
    show emilyarchangelawakening7c with dis
    p "([e] is an archangel?)"
    p "(How? Where are her wings?)"
    show emilyarchangelawakening7d with hpunch
    dong "I'M BACK!"
    p "(Hold on... [lu] looked a lot like some kind of fallen angel...)"
    p "(I don't like where this is going.)"
    show emilyarchangelawakening8 with d3
    dong "Bring on the beer Baron! I was touched by an angel!"
    show emilyarchangelawakening9 with d3
    mari "Baron's missing."
    show emilyarchangelawakening10 with d3
    dong "Oh."
    show emilyarchangelawakening11 with d3
    mari "Besides, you have something that belongs to her."
    show emilyarchangelawakening12 with d3
    dong "Oh, right."
    dong "Are you ready? This thing's crazy!"
    p "(He seems... Like an interesting guy.)"
    p "(A little unhinged, but in a good way.)"
    show emilyarchangelawakening13 with hpunch
    p "(I take that back...)" (multiple=2)
    dong "{size=-10}This isn't sexual harrassment, I swear it serves a purpose. Please don't hate me, I'm doing this with the utmost respect.{/size}" (multiple=2)
    play ambient "audio/sonicAmbient.mp3"
    show emilyarchangelawakening14 with d3
    p "(Hold on, something's happening!)"
    dong "This is a gift from [s]."
    dong "You'll be key to our salvation."
    scene white with flash
    p "(What's happening!?)"
    p "(It's so bright, I can't see anything.)"
    e "What is this thing?!"
    e "It won't come off!"
    e "[p]! Do something please!"
    p "[e]! Are you ok? I can't see!"
    e "Gì-"
    stop ambient fadeout 1.0
    scene emilyarchangelawakening15 with flash

    p "Is she flying?!"
    p "What's going on?!"
    mari "My theory was correct it seems."
    show emilyarchangelawakening16 with d3
    $ emilyTruePower = True
    dong "That, my man, is your guardian archangel."
    show emilyarchangelawakening17 with d3
    mari "I honestly didn't know if it was possible, bringing her here was a shot in the dark."
    mari "It's the only lead I had though."
    hide emilyarchangelawakening17 with d3
    dong "Not too dark anymore though, am I right?"
    show emilyarchangelawakening17 with d3
    mari "Yes, it's {i}awfully{/i} bright..."
    show emilyarchangelawakening18 with d3
    p "[e]?"
    show emilyarchangelawakening19 with d3
    e "*Voice trembling* What's going on [p]? I-"
    show emilyarchangelawakening20 with d3
    e "I don't like this! It's too much! What's happening to me!?"
    scene emilyarchangelawakening21 with d3
    e "I don't want this!"
    p "(She's hyperventilating, I need to do something, but I'm just as lost as she is...)"
    p "You'll be alright [e], I'll help you figure this out."
    p "You're not alone and this doesn't change who you are."
    p "(I've never felt her grab onto me so tight, she's clearly terrified.)"
    e "*Whimpering*"
    s "Do not be afraid."
    s "All will be well."
    show emilyarchangelawakening22 with d3
    e "What..?"
    show emilyarchangelawakening23 with d3
    p "The Norns..."
    p "(How is she hearing her too though?)"
    scene emilyarchangelawakening24 with flash
    p "[s]?"
    p "(How is this possible? She's never appeared physically before...)"
    show emilyarchangelawakening25 with d3
    s "Everything will be alright."
    show emilyarchangelawakening26 with d3
    s "Rest now, you'll be okay in the morning."
    show emilyarchangelawakening27 with d3
    show emilyarchangelawakening28 with dis
    p "(Good, she calmed her down...)"
    scene emilyarchangelawakening29 with flash
    s "..."
    show emilyarchangelawakening30 with d3
    s "I sent her to bed in [bella]'s house."
    show emilyarchangelawakening31 with d3
    s "It'll give her mind some time to adapt, she won't go into a full blown crisis anymore."
    show emilyarchangelawakening32 with d3
    p "Thank you for that, but what did you do to her?"
    p "She didn't want this, why did you have [dong] do that?!"
    hide emilyarchangelawakening32 with d3
    s "I was only returning something to where it rightfully belonged."
    s "I understand your frustration, but if she doesn't have her full power restored, all will be lost."
    play sound "audio/magicCast1.mp3"
    show emilyarchangelawakening33 with dis
    p "All will be lost? Fuck that! There's always another way!"
    p "Wait... What did you just do?"
    show emilyarchangelawakening35 with d3
    s "I'm going to show you why it was necessary."

    s "I will show you a future that has already occured."
    s "One that we had to prevent from occuring this time around."
    s "The only way to do so, was to give [e] the artifact."
    s "I will warn you, you will see horrible things that have happened to some of your loved ones in an alternate time."
    s "You'll even see the birth of a familiar face."
    s "You won't be able to move or even think, you will be living a memory that is now lost to you."
    s "I encourage you to look, to understand the consequences if this would come to pass, but I also don't want to traumatize you."
    s "If you'd like, I can hide their deaths from you."
    s "It's... It's really bad..."
    "{i}If you are sensitive to dark fantasy imagery or graphic death, please choose to hide them, as they are quite graphic. You won't be forced to see anything.{/i}"
    hide emilyarchangelawakening35 with d3
    menu:
        "Tôi cần biết":
            stop music fadeout 1.0
            p "Em..."
            p "I have to see it for myself, I've seen some horrendous shit already."
            p "At least this way, I might understand what I'm dealing with better..."
            show emilyarchangelawakening35 with d3
            s "I'm sorry."
            play music "audio/songs/deathwishAttic.mp3"
            jump skuldGraphicVision
        "Giấu chúng đi":

            stop music fadeout 1.0
            p "I don't want to see that."
            p "I've seen enough traumatic shit in my life, I don't need more."
            show emilyarchangelawakening35 with d3
            s "Don't worry [p], I understand."
            scene black with fade
            play music "audio/songs/deathwishAttic.mp3"
            jump skuldNonGraphicVision

label skuldGraphicVision:
    scene black with fade
    da "Pathetic."
    show skuldgraphicvision1 with d3
    da "This is all the resistance you could muster?"
    show skuldgraphicvision2 with d3
    da "You knew very well that I was coming."
    if Ariaprego:
        show skuldgraphicvision3 with d3
        da "You even let the one carrying your unborn halfling fight."
    else:
        show skuldgraphicvision4 with d3
        da "Did you truly think they stood a chance?"
    show skuldgraphicvision6 with d3
    da "You're a sad excuse for the God of Creation."
    show skuldgraphicvision5 with d3

label skuldNonGraphicVision:
    da "Even the blonde human put up more of a fight, while you stood there frozen."
    da "It's a shame I couldn't enslave her like the lovely [cam]... She'd have been one of my favourites."
    show skuldgraphicvision7 with fade
    da "No matter, I still have the key to {i}everything{/i} right here..."
    show skuldgraphicvision8 with d3
    da "You."
    show skuldgraphicvision9 with d3
    da "This will only take a few seconds, it won't hurt {i}you{/i} very much."
    da "Your little angel on the other hand..."
    da "I'm excited to see what happens to her."
    show skuldgraphicvision10 with d3
    e "[p]! Please! Do something!"
    show skuldgraphicvision11 with d3
    da "You'll never get through to him sweetie, he's lost."
    play sound "audio/rumble.mp3"
    show skuldgraphicvision12 with dis
    e "No..."
    show skuldgraphicvision13 with d3
    e "NO! STOP!"
    show skuldgraphicvision14 with flashp
    e "AAAAAAAAAAA!!!"
    e "WHY!?"
    e "STOP IT!"
    show skuldgraphicvision15 with d3
    e "[p]..."
    show skuldgraphicvision16 with d3
    e "[p]?"
    show skuldgraphicvision17 with d3
    e "*Khúc khích*"
    show skuldgraphicvision18 with flashp
    e "HAHAHAHAHA!"
    show skuldgraphicvision19 with d3
    e "So much power!"
    e "AHAHAHAHA!"
    show skuldgraphicvision20 with d3
    da "So... She was no ordinary angel, as I thought."
    da "Who knew she had so much untapped potential?"

    show skuldgraphicvision21 with flash
    play sound "audio/swordStab.mp3"
    with hpunch
    v "..."
    stop ambient
    stop music
    s "{i}Stop.{/i}"
    p "(The vision paused...)"
    play music "audio/songs/norn.mp3"
    s "The moment [v] killed you, [e] regained part of herself."
    show skuldgraphicvision22 with d3
    s "[da]'s link to her was severed quickly upon your death, but her mind and body would never be the same."
    scene emilyarchangelawakening36 with d3
    s "Without the artifact, she could not help you in the fight."
    s "Her connection to you resulted in her falling from grace once you were corrupted."
    s "Hence, her transformation into a fallen archangel, an {i}archdemon{/i}."
    s "[v] brought her to us that night."
    show nornluci1 with fade
    s "It'll be okay... We'll find a way to fix this."
    show nornluci2 with d3
    e "..."
    show nornluci3 with d3
    u "What exactly are you suggesting?"
    show nornluci4 with d3
    v "We keep her here while you reset the timeline."
    v "Send her to Hell in the distant past, she can work her way up the heirarchy and infiltrate the Order to foil their plans from within."
    v "Even if she only manages to stop Croatoan from being summoned on the night of the festival, that in and of itself is enough to give [p], and everyone else a shot at survival."
    show nornluci5 with d3
    u "If we do this, the resulting timeline would be nearly unpredictable, not to mention we'd be forsaking our entire purpose."
    u "[v], we are not the same as him, it's not our right to change the course of events."
    u "You know how this works Vee..."
    u "Unless {i}he{/i} makes the change to the timeline, whatever tragedy we try to avert will come back in a different form."
    show nornluci6 with d3
    v "Then we give him everything he needs to avert it, and expedite the development of her abilities."
    show nornluci7 with d3
    u "[v]! Even if this didn't go against everything we stand for, you seriously want to put her through thousands of years of Hell?"
    u "Would she even agree to this?"
    u "I understand that you're tired of this happening again and again, believe me, but what you're suggesting is ridiculous!"
    show nornluci8 with hpunch
    v "Do you?!"
    v "Do you really understand?"
    v "When's the last time you were forced to kill him?"
    show nornluci9 with d3
    u "..."
    hide nornluci9 with d3
    v "I understand the importance of my job, but how many more times am I gonna have to do that before he finally gets it right?!"
    v "How would you feel, in my position?"
    scene nornluci10 with d3
    v "I'm..."
    v "I'm done [u]..."
    v "I just..."
    v "I can't keep doing this..."
    v "Every time, it's like a part of me dies..."
    v "I've had enough."
    show nornluci11 with d3
    u "..."
    stop music fadeout 1.0
    pause 1.0
    play music "audio/songs/army.mp3"
    e "Em..."
    show nornluci12 with d3
    e "I'll do it."
    show nornluci13 with d3
    pause 0.7
    show nornluci14 with d7
    s "You do know what the implications are right?"
    s "You'll be bound to Hell, surrounded by demons, and at the whim of the Old Ones."
    s "Are you sure you want to do this?"
    scene nornluci15 with d3
    e "I'll kill any who try to stop me from reaching [p]."
    show nornluci16 with d3
    e "..."
    show nornluci17 with d3
    e "That came out more aggressive than I expected..."
    e "But I stand by it."
    show nornluci18 with d3
    s "Do it [u]. The future is mine to worry about."
    s "I'm prepared to guide it to the best of my ability."
    s "Send her to the past."
    show nornluci19 with d3
    u "..."
    show nornluci20 with d3
    u "*Sighs*"
    show nornluci21 with d3
    u "Alright..."
    show nornluci22 with d3
    u "I'll trust you girls."
    u "Just know, this could go terribly wrong..."
    show nornluci23 with d3
    s "We'll step in if it comes to that."
    hide nornluci23 with d3
    u "Then let's get this done quick. Stand back."
    scene black with fade
    play ambient "audio/rumble.mp3"
    show nornluci24 with fade
    pause 1.0
    show nornluci25a with dis
    show nornluci25 with d7
    u "[u], daughter of Yggdrasil, calls out to you. Grant me the power that brought the darkness to heel."
    show nornluci26a with d3
    pause 0.5
    show nornluci26 with d5
    scene black with flashp
    stop ambient fadeout 0.9
    stop music fadeout 0.9
    pause 0.9
    show lucihell1 with fade
    play music "audio/songs/control.mp3"
    play ambient "audio/lava.mp3"
    "Hell - 48,876 BC"
    show lucihell2 with d3
    asm "*Roars*"
    show lucihell3 with d3
    e "Jeez..."
    show lucihell4 with d3
    e "What a sore loser."
    scene lucihell5 with d3
    e "*Khúc khích*"
    show lucihell6 with d3
    asm "{i}Who{/i} are you..?"
    show lucihell7 with d3
    e "Me?"
    show lucihell8 with d3
    e "Hmm..."
    show lucihell9 with d3
    e "I could tell you while you're still alive..."
    e "But where's the fun in that?"
    e "Don't be too loud this time..."
    show lucihell10
    play sound "audio/rumble.mp3"
    e "Your screams are getting annoying."
    show lucihell11 with d3
    asm "AAAAAAAAAAAAAAAAAAAH!"
    play sound "audio/fireBurst.mp3"
    pause 0.4
    show lucihell12 with hpunch
    e "*Khúc khích*"
    scene lucihell13 with dis
    pause 1.0
    show lucihell14 with d7
    e "Hmm?"
    show lucihell15 with d3
    e "I almost forgot to answer!"
    show lucihell16 with d5
    pause 0.5
    show lucihell17 with d3
    lu "Let's go with [lu]!"
    show lucihell18 with d5
    pause 1.0
    show lucihell19 with d3
    lu "(What...)"
    show lucihell20 with d3
    lu "(What was that..?)"
    scene black with fade
    pause 0.5















































































    jump End_game



























































































    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
