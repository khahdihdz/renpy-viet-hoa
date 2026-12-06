label start4:
    play music "audio/songs/floatyMysteryDark.mp3"
    scene rev1 with fade
    h "You're certainly looking... Stronger."
    show rev2 with d5
    p "And you're looking... Well pretty much the same actually."
    p "You-"
    show rev3 with d5
    h "We know all about you [p]."
    show rev4 with d5
    p "Wha- what?"
    p "(Is he talking about my powers?)"
    scene rev5 with d5
    h "We know what you are, and we know about your powers."
    show rev4 with d5
    p "(Well shit, that answers that!)"

    p "So the book you gave me..."
    hide rev4 with d5
    h "It was a test. We needed to see if you were the real deal."
    h "I knew it as soon as I laid my eye on you, but we needed to be sure."
    show rev4 with d5
    p "What do you mean the real deal though?"
    p "Do you know why this is happening to me?"
    hide rev4 with d5
    h "Slow down there kid, I know you have a lot of questions but there'll come a time and place for answers. For now we need to focus on the important business."
    show rev6 with d5
    h "..."
    show rev7 with d5
    h "Have you taken a good look at [mf]?"
    show rev8
    h "What do you see?"
    menu:
        "Một người đàn ông":
            p "Uhmm, a man?"
        "Một kẻ biến thái":
            p "A creepy old dude."
            show rev9
            "Girl" "Heh."
            hide rev9
        "Một loại sinh vật trong game.":

            p "He kind of looks like an albinauric from Elden Ring."
            mf "Fair enough."


    h "How old is he?"
    p "I'd guess around 75?"
    h "Mental stability?"
    p "(How do I answer this without insulting [mf]...)"
    p "He can get pretty angry sometimes, I guess?"
    show rev10 with d5
    mf "Em xin lỗi..."
    scene rev5
    h "Would you believe me if I told you he was 28 years old?"
    show rev4 with d5
    p "Uhh, no?"
    hide rev4 with d5
    h "Well, he is."
    h "Jack Fickles was born October 18th, 2000. He is turning 29 soon."

    show fica20 with flash
    mf "When I was in school a few years ago, I was a lot like you!"
    show revm19 with flash
    mf "Believe it or not, I used to be quite handsome."

    scene rev4 with flash
    p "(What the fuck?)"
    p "But how?"
    show rev5 with d5
    h "I'll try to keep this simple."
    h "What do you know about the soul?"
    menu:
        "Đó là linh hồn của bạn":
            h "That's a common misconception."
        "Con người lấy sức mạnh từ Linh Hồn Đen":

            h "Please take this seriously."
        "Tôi thích món linh hồn":

            h "That's irrelevant... Me too though."
    show rev11
    mad "Great, another dumbass who doesn't know jackshit."
    show rev12
    ti "[mad] be nice!"
    scene rev4 with d5
    h "..."
    show rev5 with d5
    h "I'll give you a quick rundown."
    h "Everything has a spirit."
    h "Every mortal has a soul. Therefore, humans have a spirit and a soul."
    h "A spirit is the essentially the essence of a living being, it is what makes you who you are."
    h "Unlike what people commonly think, a soul is simply a shell for the spirit."
    hide rev5 with d5
    p "(Should I be taking notes? How does he even know all of this?)"
    p "Why would a spirit need a shell?"
    scene revh with d5
    h "This world is a lot more complicated than you once thought, [p]."
    h "I assume you are coming to this realization."
    h "This universe is a chaotic sea of energies, and spirits are highly susceptible to these."
    show revp with d5
    p "What does this have to do with souls and shells though?"
    hide revp with d5
    h "I'm getting there. Now where was I..."
    show spirit2 with fade
    h "Unfortunately for mortal creatures, not all spirits are created equal."
    scene Spirit with d3
    play sound "audio/wobbleDeepWoosh.mp3"
    h "Some can harness these energies. Mortal spirits, however, are simply eroded by them."
    show spirit3 with dis
    h "This is why the soul was given to mortal creatures."
    h "It acts as a shield to protect the spirit from the chaos surrounding them."
    scene revt with fade
    ti "If a soul is drained or damaged, the spirit begins to break down."
    ti "The body is a visual representation of the state of the spirit, so as you can imagine, it will reflect this erosion."
    ti "A human with a damaged spirit quickly ages and deteriorates, physically and mentally."
    ti "A few years ago, my husband's soul was drained from him, and within months, he withered to this state."
    p "(I had no idea [mf] was dealing with this all along!)"

    ti "We, the First Ones, did everything we could to strengthen his spirit to the state of a demi-god but we couldn't reverse the damage."
    show rev11
    mad "You still listening, kid?"
    scene revt
    ti "Don't mind her. She's my twin sister Mat, or Maddie. Either works."
    show revp with d5
    p "I'm sorry, this is all just a lot of information to take in all at once."
    p "You have to understand that spirits and souls were all theoretical to me until today."
    hide revp with d5
    ti "If it helps you understand, this energy that surrounds us is the \"dark energy\" your scientists have been starting to theorize about."
    ti "Though its true name is Ichor."
    $ ichorLearned = True
    show revp with d5
    p "[mf] has been strengthened to demi-god status? What does that entail exactly?"
    ti "You may have noticed already since he's terrible at hiding it."
    show rev13 with flash
    ti "He has the ability to summon tools at will."

    p "Yeah, I've noticed."
    scene revt
    ti "This is not an extravagant power like yours, but it is a direct result of us strengthening his spirit."
    ti "A strong enough spirit is capable of wielding Ichor, although it manifests differently for everyone."
    show revh with d5
    h "In essence, that is what a god is."
    h "A spirit strong enough to tame the chaos around us."
    show revp with d5
    p "So... What does that make me?"
    hide revp with d5
    h "I don't think you're ready to know yet. We don't know what you might do when you find out."
    show revp with d5
    p "What? You think I'm gonna go crazy or something?"
    p "(Is this maybe a way for them to maintain control over me?)"
    hide revp with d5
    h "Not exactly, and we'll fill you in when you need to know. For now, all you need to know is that you're a god [p]."
    p "(I know I have magic powers and everything, but a god?)"
    show revp with d5
    p "If I'm a god... Were my parents..?"
    hide revp with d5
    h "No [p]. Your parents were not gods."
    show revp with d5
    p "Then how is this possible?"
    hide revp with d5
    h "Something... happened during your mom's pregnancy."
    h "Likely involving a powerful object of power."
    show revp with d5
    p "Like what?"
    hide revp with d5
    h "We can only speculate honestly, I won't presume to know everything."
    h "However, godhood has made you a target for our enemy. We needed to contact you before they found you again."
    show revp with d5
    p "A target?"
    hide revp with d5
    h "You're the first god to be born of humans in two millenia, [p]."
    h "You've piqued the interest of quite a few people. That's not necessarily a good thing."
    p "(What the fuck is going on, I just wanted a scholarship.)"
    h "You were born with considerable power and the ability to strengthen your spirit even further."
    h "This is one of the reasons why I gave you the book. We need to strengthen you for the fight to come."
    h "Whether you like it or not, you and your family will be dragged into this and you need to be able to defend yourself."
    show revp with d5
    p "What fight? Who will I have to defend myself from?"
    hide revp with d5
    h "Our enemy goes by the name of Dagon."
    show revp with d5
    p "Like the Lovecraftian god?"
    hide revp with d5
    h "H.P. Lovecraft was a fool, but he was a fool privy to many things."
    h "His books are based on his flawed understanding of this world. Like most mythology actually."
    h "Back to the point."
    scene revd1 with fade
    h "Dagon is the one who drained [mf]'s soul."
    h "She absorbs souls and transforms them into the energy she needs to grow more powerful."
    show revd2
    h "Dagon seeks to conquer existence. With her army of monsters, demons and creatures from your worst nightmares, she will stop at nothing."
    show revd3
    h "As we speak, she grows more powerful, gaining more and more followers in the \"Esoteric Order of Dagon\" every day."

    show revd4
    h "Her influence can be felt across the world and even across history."
    h "Dagon..."
    show revd5
    play sound "audio/darkReverbHit.mp3"
    h "Dagon is the one who killed everyone you loved."
    p "(...)"
    h "All..."
    h "To get..."
    h "To you."
    p "(Everyone I loved...)"

    scene revh with fade
    h "You've absorbed the power of the Jade books."
    h "I also saw you take the power from Nike's sandal."
    h "I've got to ask, what kind of power did that give you?"
    show revp with d5
    p "..."
    show revt with d5
    ti "[p]?"
    hide revt with d5
    p "The power to talk to animals I think."
    hide revp with d5
    h "I doubt that, that's likely a side effect of your spirit strengthening. I'm guessing Nike's power hasn't manifested yet then."
    h "That's too bad, just like Nike though, your power will likely manifest when you need it most."
    show rev11
    mad "He's not listening [h], he doesn't care about that right now."
    scene revp
    p "When you say Dagon killed everyone I loved..."
    show revh with d5
    h "It's exactly what it sounds like."
    h "If you help us, you will have an opportunity to avenge them all."
    hide revh with d5
    p "..."
    p "I'm in. I'll do anything to kill that bitch."
    show revh with d5
    h "Good."


    scene bookofthoth
    p "(I'll do anything to avenge my parents...)"
    show bookofthoth1 with d3
    p "(My aunt and uncle...)"
    show bookofthoth2 with d3
    p "([cam]'s parents...)"
    show bookofthoth3
    p "(Everyone...)"
    show bookofthoth4
    h "We have another object of power for you to absorb."
    h "This is another book, the Book of Thoth."
    h "Thoth was a good friend of mine, so I look forward to seeing what you can do with this."
    h "Now that you've absorbed the strength of the Jade Books, you can simply touch objects of power to absorb them."
    ti "The Ichor that empowers you acts as a conduit."
    h "Go ahead, [p]."
    show bookofthoth5 with d3
    p "(I'll never be able to bring back those I love, but if I can prevent anyone else from dying, I need to do this.)"

    play sound "audio/swirlyDistortionHit.mp3"
    scene bookofthoth6 with dis
    show bookofthoth7 with d5
    show bookofthoth8 with dis
    show revm8 with fade
    ha "See that light? It's go time."
    show bookofthoth9 with hpunch


    play sound "audio/glass.mp3"
    "*Loud Crash*"
    show bookofthoth10
    h "[ti] get him out of here!"
    show bookofthoth11 with d3
    ti "You aren't ready for this yet, but keep getting stronger! We'll be in contact!"
    show bookofthoth12
    ti "Take care, [p], and good luck."
    play sound "audio/magicCast1.mp3"
    stop music fadeout 2.0
    show bookofthoth13 with flash

    p "(What, how did I get here?)"
    p "(Was that Dagon's forces attacking? I could have helped!)"
    p "(Hopefully no one dies... If [ti] sent me away though, it's likely for a good reason...)"
    $ firstOnesDiscovered = True
    $ orderOfDagonDiscovered = True
    $ humanoidCategoryActivate = True
    $ godsDiscovered = True
    scene black with fade
    pause 1.0
    play music "audio/songs/crystalGloom.mp3" fadein 1.0
    "Ring-a-round the rosie,"
    show baddream with fade
    mom "A pocket full of posies,"
    show baddream1
    mom "Ashes, ashes,"
    mom "We all fall down."
    mom "Alright it's time to sleep now, sweetie."
    show baddream2 with d3
    "Young [p]" "One more!"
    hide baddream2 with d3
    mom "That's the third one I've sung tonight already!"
    show baddream2 with d3
    "Young [p]" "Please!"
    hide baddream2 with d3
    mom "Fine, fine."
    mom "Only one more though! You need to get some sleep!"
    mom "'Round and 'round the cobbler's bench,"
    mom "The monkey chased the weasel,"
    mom "The monkey thought 'twas all in fun,"
    mom "Pop! Goes the weasel."
    p "(This is...)"
    p "(This is that night!)"
    p "(Mom...)"
    mom "Time for bed now!"
    show baddream2 with d3
    "Young [p]" "No!"
    "Young [p]" "Please..."
    "Young [p]" "I miss you..."
    hide baddream2 with d3
    mom "I'm sorry, [p]."
    mom "I've just been really busy recently."
    mom "I promise I'll make it up to you!"
    show baddream2 with d3
    "Young [p]" "Really? How?"
    hide baddream2 with d3
    mom "Hmmm, what would you like to do?"
    show baddream2 with d3
    "Young [p]" "James said his dad is taking him to a carnival on Saturday."
    hide baddream2 with d3
    mom "Is he now? Would you like to go?"
    show baddream2 with d3
    "Young [p]" "Mhmmm."
    hide baddream2 with d3
    mom "What kind of carnival is this exactly?"
    show baddream2 with d3
    "Young [p]" "We can dress up, there's popcorn and Thor is going to be there!"
    hide baddream2 with d3
    mom "Huh?"
    mom "...Oh, I know what you're talking about! James is going to the Evermore Festival in Walton, not a carnival!"
    p "(The Evermore festival? Is that the mythology festival in Walton?!)"
    stop music fadeout 3.0
    p "(How did I not remember this?)"
    show baddream3 with d3
    play music "audio/songs/horror.mp3" fadein 2.0
    mom "{glitch=2.0}Hello? Is someone there?{/glitch}"
    show baddream4 with d3
    mom "{glitch=10.0}[p]?{/glitch}"
    p "*Voice muffled*"
    show baddream5 with dis
    p "(Why can't I speak? Wait, what the fuck happened to her face?!)"
    scene baddream6 with d5
    mom "{glitch=20.0}It's you!{/glitch}"
    mom "{glitch=10.0}I've missed you so much...{/glitch}"
    mom "{glitch=10.0}I always believed you would be our salvation. Prove me right [p]. You have many people by your side ready to give you the support you need.{/glitch}"
    show baddream7 with d5
    mom "{glitch=10.0}Be careful who you trust. Beware the titan's heir.{/glitch}"
    mom "{glitch=20.0}Don't repeat the errors of the past.{/glitch}"



    j "Wake up [p]!"
    scene jcc1 with flash
    stop music  
    play sound "audio/ghostBreath.mp3"
    p "AAAAAAAAAAAAAH!" (multiple=2)
    j "EEEEEEEEEEEEEK!" (multiple=2)
    j "You scared me, what's wrong with you?!"
    show jcc2 with d3
    p "Oh [j], thank god, I was having a nightmare."
    show jcc3
    j "Oh no! What was it? Do you want to talk?"
    show jcc4 with d3
    p "I was back at my parents' house. I was reliving the final night before my parents were ki-"
    p "..."
    p "Bạn đang mặc gì?"
    show jcc5 with d3
    play music "audio/songs/jessieChillHappyFun.mp3"
    j "Oh, you didn't hear? The Evermore festival is beginning soon!"
    show jcc6 with d3
    p "Already?"
    hide jcc6 with d3
    j "Well, duh! Haven't you seen the billboards?"
    show jcc6 with d3
    p "Umm, no, but why are you dressed like that?"
    hide jcc6 with d3
    j "Everyone dresses up for the Evermore festival! It's Walton's tradition!"
    show jcc6 with d3
    p "I know that but shouldn't you be dressed like a mythical figure?"
    hide jcc6 with d3
    j "Nope, I spoke with [a] and she said that everyone dresses up how they want! Last year, Aria went as Raphtalia from Rising of the Shield Hero!"
    show jcc6 with d3
    p "Damn I wish I could have seen that!"
    hide jcc6 with d3
    j "Me too! She lost the costume though... Anyways that's why I came to wake you up!"
    j "I need your help, I bought a few costumes but can't choose which one I want to wear!"
    j "Can you tell me what you think of the different outfits? I need your opinion about this."
    menu:
        "Tôi không có thời gian":
            show jcc7 with d3
            p "I'm sorry [j] but I don't have time this morning, I really need to talk to [e] and [m]."
            show jcc8 with d3
            j "It's ok, everyone's always so busy..."
            show jcc9 with d3
            p "(Crap I didn't think she would take that personally.)"
        "Đi cùng cô ấy":


            $ jchange = True;
            show jcc6 with d3
            p "Sure! I'll come with you! It's not like I'm in a rush this morning anyways."
            hide jcc6 with d3
            j "Yay! Come to my room, I'll be waiting!"
            jump jessieChanging


    show jcc9 with dis
    p "*Deep Breath*"
    p "(I'm gonna have to talk to [e] and [m] about last night, they'll be asking questions about how it went and I can't exactly hide this from them...)"
    p "(Gods, Ichor, dark energy... It's all real...)"
    p "(What did my parents get themselves into? Sure they may have gifted me with abilities, but until recently, it had only been a curse.)"
    p "(People were right to call me the cursed child after all, I guess.)"


    if jchange:
        jump jessieChanging


label backToKitchen:



    play music "audio/songs/generalChillUpbeat.mp3" fadein 1.0
    scene black with fade
    "Later that day"
    show btk1 with fade
    p "(What do to do, what to do...)"
    show btk2
    p "(All the girls are studying right now, maybe I should join them? Nah that's boring, but so is walking around aimlessly...)"
    p "*Sighs*"
    "*Someone mockingly sighs in your left ear*"
    show btk3 with flash
    a "*Khúc khích*" (multiple=2)
    p "Ôi chết tiệt!" (multiple=2)
    a "*Giggles* You ok [p]?"
    p "*Deep breathing* Yeah sorry, I just didn't hear you sneaking up on me!"
    a "Hehehe..."
    show btk4 with dis
    a "Anyways, where is everyone? I didn't see them in the cafeteria."
    show btk5 with d3
    p "They're studying in the library right now."
    show btk6 with d3
    a "Oh god, studying? At school? How boring could they get..?"
    show btk7 with d3
    p "Tell me about it..."
    a "Hmph."
    scene btk8 with d3
    a "Oh, [n] came by this morning right before I left for school!"
    show btk9 with d3
    p "She did? Why?"
    show btk10 with d3
    a "Well... You know..."
    p "(Shit! With all that's been happening, I completely forgot about her brother being murdered...)"
    menu:
        "Xin lỗi":
            show btk11 with d5
            $ a_love += 1
            p "I'm sorry [a], I forgot for a second..."
            show btk12 with d3
            a "No worries, it's ok! It still hurts of course, but at least now I can think of it without breaking down."
            show btk13 with d3
            a "Which is really good because it's pretty much always on my mind..."
            scene btk11 with d3
            p "I get it, believe me. It'll get better though, there's no need to worry, it's all part of the process."
            show btk12 with d3
            a "Thanks [p]."
        "À phải, tôi quên mất":


            a "Right."

    show btk14 with d3
    a "[n] was coming to search his things for any clues about what happened."
    show btk15 with d3
    a "I talked with her a bit when she arrived, she's so nice!"
    a "She invited me over for dinner sometime this week! I'll probably be available this Thursday, so don't get scared again if you see me in your house. *giggles*"
    scene btk16 with d3
    p "You'll be holding this one over me for a while, won't you?"
    show btk17 with d3
    a "Yup!"
    scene btk18 with d3
    a "What should we do though? Everyone is being boring today..."
    menu:
        "Tán tỉnh":
            show btk16 with d3
            p "Well I can think of one thing I could do with a beautiful girl like you..."
            if Aria_path:
                show btk19 with d3
                a "I'm afraid I may have given you the wrong impression."
                p "(Fuck...)"
                show btk20 with d3
                a "I like you [p], and what we did felt incredible, believe me."
                hide btk20 with d3
                a "In the moment I was in so much pain, that I just needed something to feel good."
                a "Honestly, I'd love to jump you and take you for a ride again buuuut..."
                show btk20 with d3
                a "I'm also not in the habit of whoring myself out."
                p "(Ahh, I knew it wouldn't be this easy...)"
                a "I want us to get to know each other better, go out on a date or something sometime! I'd like that a lot!"
                menu:
                    "Đồng ý":
                        $ a_love += 1
                        scene btk23 with d3
                        p "I agree, I like you as well and I think we could have a lot of fun if we get to know each other."
                        p "I don't mean fun as in just-"
                        show btk20 with d3
                        a "Don't worry [p], I know what you mean! *Giggles* I'm glad we agree on that! Let's think about what we can do and plan something when I come over for dinner this week!"
                        hide btk23 with d3
                        p "Sounds good to me! As for what we should do now..."
                    "Không đồng ý":


                        $ Aria_path = False
                        scene btk21 with d3
                        p "To be honest, I don't feel the same way. I just don't have time for dating but I think we could still have a physical connection, you know?"
                        show btk22 with d3
                        a "I understand that, it just won't work for me. I guess we'll stick to being friends then, nothing more,"
                        p "(I fucked up...)"
                        hide btk22 with d3
                        p "Alright... What should we do now though..."
            else:

                show btk13 with d3
                a "Wha- Nope!"
                a "I'll pretend you didn't just say that."
                p "(Probably for the better...)"
                p "..."
        "Hỏi cô ấy thường làm gì":

            p "Uhmmm..."

    show btk16 with d3
    p "What did you usually do at lunch before my family moved here?"
    show btk18 with d3
    a "Hmmm, I had a friend who moved out of Walton over the summer. She and I used to do gymnastics."
    show btk15 with d3
    hide btk18
    a "...I also used to practice sword fighting with my brother..."
    hide btk15 with d3
    p "Did I hear that right?"
    show btk18 with d3
    a "That I had a friend?"
    hide btk18 with d3
    p "No I meant the swords."
    show btk18 with d3
    a "Oh, yeah. You didn't know? Our school has some practice swords, I can teach you a thing or two if you want!"
    hide btk18 with d3
    p "Hell yeah! Swords are awesome!"
    show btk17 with d3
    a "*Giggles* Men..."

label swordFight:
    stop music fadeout 3.0 

    scene aws1 with fade
    p "So uh, how do we do this?"
    show aws2 with dis
    a "You'll see. I'll go all out, this way I can guage your skill!"
    show aws3 with d3
    p "I'm not sure that's a goo-"
    show aws7 with d5
    play music "audio/songs/forQueenAndCountry.mp3"
    p "(Oh fuck she's fast! I need to hold back or I could accidentally kill her!)"
    menu:
        "Vung":
            play sound "audio/bloodSquirt.mp3"
            show aws4 with hpunch
            show aws5 with flash
            "*Whack*"
            show aws6 with dis
            p "She's fucking dead! What the fuck!"
            s "This was not her fate..."
            u "Fortunately, it will be easy to fix."
            p "Gì-"

            jump swordFight
        "Đỡ":

            p "(I need to block and regain my composure!)"
            show aws8 with d3
            play sound "audio/woodImpact.mp3"
            "*Bang*"
            show aws9 with d3
            a "Nice block!"
        "Né":

            show aws10 with d3
            play sound "audio/punch.mp3"
            "*Whack*"
            play sound "audio/IveFallenAndICantGetUp.mp3"
            jump endFight

    a "I guess beginner's luck really does exist!"
    show aws11 with d3
    p "(Here she comes again!)"
    menu:
        "Né và đẩy":
            p "(She's too close for me to use my sword, I need to use her momentum against her!)"
            show aws12 with d3
            a "*Gasp*"
            show aws13 with hpunch
            play sound "audio/IveFallenAndICantGetUp.mp3"
            a "*grunts*"
            if Aria_path:
                a "Didn't we say you'd take me on a date before I was in this position again?"
                p "Hahah this is close enough I guess."
                a "*Giggles* I guess I'll have to teach you a lesson."
        "Nhảy":


            p "(I'll jump out of the-)"
            scene white with flash
            play sound "audio/punch.mp3"  
            p "AHHHH! MY BALLS!"
            p "I can see the light, am I dying?"
            play sound "audio/IveFallenAndICantGetUp.mp3"
            jump endFight


    scene aws14 with flash
    p "Oh shit! (How did she get up so fast?!)"
    p "(There's no way I can dodge this without using my powers... She wins.)"
    show aws15 with hpunch
    play sound "audio/punch.mp3"
    "*Bang*"
    $ survivedThreeRounds = True
    show aws16 with vpunch
    play sound "audio/IveFallenAndICantGetUp.mp3"
    a "*Giggles* Never let your guard down."



label endFight:

    show aws17 with dis
    p "(Damn she's good...)"
    show aws18 with d3
    a "Weakness disgusts me."
    if survivedThreeRounds:
        scene aws19 with d3
        a "For real though, that was pretty good for your first time! You thought quickly and adapted to my attacks!"
        show aws20 with d3
        a "Of course there's room for improvement, but that's why I'm here!"
    else:
        show aws21 with d3
        p "Pfft I let you win!"
        show aws22 with d3
        a "Surrre you did."


    scene aws23 with dis
    p "We should do this again! You seem to have a few techniques up your sleeve that I'd like to learn."
    show aws24 with d3
    a "A magician never reveals her secrets..."
    show aws25 with d3
    stop music fadeout 2.0   
    a "Good thing I'm a swordswoman!"


label natWork:
    play music "audio/songs/detective.mp3"
    scene natwork1 with fade
    n "(So far everything seems normal...)"
    show natwork2 with d3
    n "(I doubt his family did it. His parents weren't the nicest, but they weren't killers either. I could see it in their eyes.)"
    show natwork3 with d3
    n "(There were no shady transactions in his bank account, no strange calls or texts, everyone loved him. All that's left to check are a few of the things I got from his room.)"
    show natwork4 with d3
    n "*Sighs* (Even the stuff from his room hasn't been helping so far...)"
    show natwork5 with d3
    n "(Most of it has all been dungeons and dragons stuff I'm pretty sure. Talking about \"The Oathbound\", \"A great shift\", \"battles\" and whatever an \"Order of Dagon\" is...)"
    show natwork6 with dis
    od "What you up to?"
    show natwork7 with d3
    n "Just taking another look at John's file."
    hide natwork7 with d3
    od "You're still working on that?"
    show natwork7 with d3
    n "I am, but none of it makes sense, I'm running out of threads to follow..."
    hide natwork7 with d3
    od "Don't be so hard on yourself, maybe you just need a break and come back to the case later once you're refreshed."
    n "(He might have a point honestly...)"
    scene natwork8 with d3
    dan "[od], get back to work! You're supposed to be on patrol, so quit flirting with the new girl and get back to it."
    show natwork9 with d3
    dan "[n] follow me please, I have guests who are here to see you."
    show natwork10 with d3
    n "Yes sir."
    scene natwork11 with fade
    dan "[n], I'd like you to meet [to] and [ma], they came from the Royal Canadian Mounted Police."
    show natwork12 with dis
    to "God that name sounds dumb, please just call it the RCMP."
    show natwork13 with d3
    n "Nice to meet you guys! To what do I owe the pleasure?"
    show natwork14 with d3
    to "We're taking over the investigation into John's death. [dan] reported some of your findings to us and we can't leave this in the hands of the department."
    to "There's just too high of a risk of corruption. Even if it wasn't for that, this case is also very similar to another ongoing investigation in Manitoba. It may be the same perpetrator in both cases."
    to "We wanted to ask for your cooperation in our investigative efforts."
    show natwork15 with d3
    hide natwork14
    ma "*Grunts*"
    hide natwork15 with d3
    n "I understand, but why me?"
    show natwork14 with d3
    to "Honestly, we've been getting nowhere with the previous investigation. I hate to admit it but... Whoever killed them, is damn good at what they do."
    to "We were hoping we could have you look over our files while we take a look at yours, and we can reconvene tomorrow to discuss any similarities we find."
    to "Do you think you're up to the task?"
    show natwork15 with d3
    hide natwork14 with d3
    ma "*More grunting*"
    hide natwork15 with d3
    n "Yes sir, I'm going to give it my all!"
    show natwork16 with dis
    dan "There's no need to show up to the office until you finish this investigation. In fact, it may even be safer for you not to come at all."
    dan "Follow their orders for the time being, I'll keep an eye out here to figure out who may be collaborating with the perpetrators."
    dan "Good luck you three."
    stop music fadeout 1.0 
    scene black with fade

    play music "audio/songs/nostalgicMoments.mp3"
    scene cdream1 with fade
    cam "Can you tell me please!"
    show cdream2 with d3
    cm "Come on [cam], you know you'll slip up if I tell you."
    show cdream3 with d3
    cam "I really want to know though!"
    show cdream4 with d3
    cm "*Sigh*"
    show cdream5 with d3
    cm "Well [p]'s birthday is tomorrow..."
    cm "And I guess you can't slip up if we tell him first thing in the morning..."
    scene cdream1 with d3
    cam "Yes! Tell me! Tell me! Tell me!"
    show cdream5 with d3
    cm "Alright then..."
    cm "For [p]'s birthday, we're all going to..."
    stop music fadeout 2.0
    play ambient "audio/songs/horrorSubtleDronePiano.mp3" fadein 2.0
    cm "Burn."
    hide cdream5 with d3
    cam "*voice quivering* What?"
    show cdream5 with d3
    cm "What's wrong honey, aren't you excited?"
    show cdream6 with dis
    play music "audio/fire.mp3"  
    cm "We're all going to die."
    show cdream7 with flash
    cam "Mom! What's happening!"

    show cdream8 with flash
    cd "CAMILLA WAKE UP!"

    show cdream9 with d3
    cd "*Mutters* The road to hell really IS paved with good intentions..."
    show black with fade
    cd "Close your eyes [cam]."
    cam "O-o-ok daddy..."
    scene black with flashb
    cam "AAAAAAAAAA!!!"
    cd "It'll be over soon, you'll be ok [cam]."
    cd "Whatever they tell you, don't trust them, and don't trust Dagon."
    show cdream10 with flashb
    play sound "audio/bloodGuts.mp3"


    show cdream12 with flash
    play sound "audio/ghostBreath.mp3" 
    stop music
    stop ambient
    cam "..."
    cam "*Sighs*"
    cam "(That fucking dream again...)"



    scene schdone1 with fade
    play music "audio/songs/calm.mp3"
    mf "All right, no homework for today guys!"
    show schdone2 with d5
    "*Class cheering*"
    p "(Perfect! I have other things I need to focus on for now...)"
    show schdone3 with d5
    mf "[p], can I see you for a minute?"
    show schdone4 with d5
    p "Umm, sure!"
    p "(Well shit, hopefully it's nothing serious... I'm still wrapping my head around what happened the other night...)"
    show schdone5 with d5
    e "I'll wait for you outside class, [p]."
    show schdone6 with d5
    mf "Don't worry, I'll make this quick."
    scene schdone7 with fade
    p "Is something wrong [mf]?"
    show schdone8 with d3
    mf "Oh no, nothing like that!"
    show schdone9 with d3
    mf "Are you busy later tonight?"
    show schdone10 with d3
    hide schdone9
    p "I have a few things I need to do but I should be free after, why though?"
    hide schdone10 with d3
    mf "That's good! I was hoping you could come over again, my wife and I would like to get to know you a little more and I'm sure you have plenty of questions."
    show schdone9 with d3
    hide schdone8
    mf "And don't worry, there won't be any surprise guests this time."
    hide schdone9 with d3
    p "(This could actually be good, I'm in way over my head right now and I need to know what I've gotten wrapped up in...)"
    p "That could be good, I feel lost right now to be honest..."
    show schdone9 with d3
    mf "I understand, that's exactly why I thought this would be a good idea. It's a shame our meeting was cut short last time."
    mf "I'll leave you to it though! Come by sometime tonight, we'll be free pretty much anytime!"
    mf "Within reason of course."
    hide schdone9 with d3
    p "I'll be there, I won't keep you waiting too long."
    p "See you later!"
    show schdone9 with d3
    mf "Goodbye [p]."


    scene schdone11 with fade
    e "What was that all about?"
    show schdone12 with d3
    p "*Takes in a deep breath*"
    p "Let's get [m], we need to talk..."


    play ambient "audio/forestfield.mp3"
    scene foresttalk1 with fade
    m "There shouldn't be anyone nearby now, so spill it. What's going on [p]?"
    show foresttalk2 with d3
    p "(She's right we should be safe here... But what if we're not...)"
    p "(What if I asked a bird to check for me? Would that even work?)"
    p "Let me try something first."
    show foresttalk3 with d3
    m "Ý cậu là sao?"
    scene foresttalk4

    menu:
        "Hỏi một cách bình thường":
            p "Yo bird, I have a question for you."
            show bird1 with dis
            play sound "audio/wingFlap.mp3"
            "Bird" "Shoot."
            p "(That was easy.)"
        "Nói với nó như trẻ con":


            show bird1 with dis
            p "Hey little buddy, can I ask you a question?"
            show bird2 with dis
            play sound "audio/wingFlap.mp3"
            "Bird" "First of all: What the fuck, why do I understand you?"
            hide bird2 with dis
            "Bird" "Secondly: Don't talk down to me just because you're bigger than me! You're bruising my ego, man."
            show bird2 with dis
            p "Birds have egos?"
            hide bird2 with dis
            "Bird" "*Sighs* Whatever, what did you want to ask?"

    show bird2 with dis
    p "Do you think you could fly up real quick and let me know if there's anyone else around?"
    hide bird2 with dis
    "Bird" "What's in it for me?"
    show bird2 with dis
    p "(Fuck this isn't how it usually goes in TV shows...)"
    hide bird2 with dis
    p "Uhh, my gratitude?"
    show bird2 with dis
    "Bird" "That ain't gonna cut it cupcake. I'm hungry."
    hide bird2 with dis
    p "(Did a fucking bird just call me cupcake?)"
    show bird2 with dis
    p "[e], [m], do either of you have any leftovers from lunch?"
    show bird3 with dis
    hide bird2
    e "I have a few berries I didn't eat earlier at lunchtime!"
    show bird2 with dis
    hide bird3
    p "Are berries ok?"
    hide bird2 with dis
    "Bird" "Berries are great, I'll go take a look and I'll tell you what I see but only after you give me the berries. I've got mouths to feed, pal."
    show bird2 with dis
    p "You sure drive a hard bargain."
    scene foresttalk5 with dis
    p "Can you give me the berries [e]? I'll give them to the bird, he's gonna check if there's anyone nearby."
    show foresttalk6 with d5
    m "That's pretty cool actually hahah."
    show foresttalk7 with d5
    e "Here! This should be enough!"
    show bird2
    play sound "audio/wingFlap.mp3"
    "Bird" "I'm back buddy. Gimme the berries now."
    show bird4 with dis
    p "Here."
    show bird5 with dis
    "Bird" "There's no one nearby, a few birds and squirrels but I didn't spot anything else."
    hide bird5 with dis
    "Bird" "It was a pleasure doing business with you."
    show bird5 with dis
    p "Likewise."
    show bird6 with dis
    p "..."
    show foresttalk8 with dis
    p "Looks like we're clear."
    p "Let's sit, we'll be here for a while."

    stop ambient fadeout 2.0
    stop music fadeout 2.0
    scene black with fade
    show runningcaveman1 with fade
    "A few hours later"
    show runningcaveman2
    p "(I should probably head over to [mf]'s house now before it gets too late...)"
    show emworry1
    "*Knocking*"
    p "Come in!"
    show emworry2 with dis
    play music "audio/songs/lessThanEndless.mp3" fadein 2.0
    e "Hey [p], leaving soon?"
    show emworry3 with d3
    p "I'm just about to. I was getting ready to go."
    p "Why? What's wrong?"
    show emworry4 with d3
    e "Nothing..."
    e "I was just curious. I'll leave you to it then, see you later [p]."
    e "..."
    show emworry5 with d3
    e "Can you promise me you'll be safe? Please?"
    show emworry6 with d3
    p "I'll be fine [e], I'll be careful and do my best to stay out of any danger."
    hide emworry6 with d3
    e "Alright I'm just scared, especially after what you told us happened last night..."
    e "Your powers really are amazing, but they just made me realize how little we truly know about our world."
    e "You're befriending gods now. Hell, you even are a god! But you've also been thrown into the middle of a fight between the gods and an enemy who can stand up to beings of that power..."
    show emworry6 with d3
    p "I get why you're worried, I really do."
    p "All I can do is promise I'll be careful, the rest is out of my hands at this point."
    hide emworry6 with d3
    e "Okay..."
    if Emily_path:

        show emworry7 with d3
        show emworry8 with d3
        "*Kiss*"
        hide emworry8 with d3
        hide emworry7 with d3

    e "Bye [p]."
    show emworry6 with d3
    p "Bye [e]."
    stop music fadeout 2.0
    scene black with fade
    p "(Aaaaand, I'm here.)"
    play music "audio/songs/windDown.mp3" fadein 2.0
    play sound "audio/knocking.wav"
    "*Knocks*"
    show titalk1 with fade
    mf "Man of the hour! Welcome [p]!"
    p "Hi [mf]!"
    show titalk2 with dis
    mf "[ti] get over here!"
    show titalk3
    hide titalk2
    p "(I didn't notice that room last time...)"
    p "What's that room [mf]? Do you have kids?"
    mf "No, nothing like that. That's my happy room!"
    hide titalk3
    mf "It's where [ti] sends me when I'm too angry. I like astronauts."
    show titalk4 with d3
    p "Oh uhh, fair enough!"
    show titalk5 with d3
    ti "It's nice to see you again [p]!"
    show titalk6 with d3
    p "You too [ti]!"
    show titalk7 with d3
    ti "Would you like anything to drink [p]?"
    show titalk8 with d3
    mf "*In a hushed tone* Ask for coffee, she makes a mean cappuccino."
    show titalk9 with d3
    p "That sounds great! But... maybe next time, I'd rather not stay up all night!"
    show titalk10 with d3
    ti "You still sleep?"
    show titalk11 with d3
    p "Uhh yeah? Doesn't everyone?"
    show titalk12 with d3
    ti "Hihi!" (multiple=2)
    mf "Hahaha!" (multiple=2)
    p "(Did I miss the joke?)"
    scene titalk13 with d3
    ti "I'm sorry we laughed, I forgot you're still brand new to all this!"
    show titalk14 with d3
    p "I mean I've slept all my life, I wouldn't say I'm exactly new to it..."
    hide titalk14 with d3
    ti "I was talking about godhood, not sleeping!"
    ti "I guess you haven't realized yet but you don't actually need to sleep when you're a god!"
    show titalk14 with d3
    p "What do you mean? I'm pretty sure there were at least a few nights where I immediately passed out from exhaustion."
    hide titalk14 with d3
    ti "Hmmm, I guess that makes sense, you haven't had someone teach you the full potential of Ichor yet."
    show titalk15 with d3
    mf "That's right! There's all sorts of really useful things you can do with it! If I had Ichor in my prime, I'd have been an absolute monster of a man!"
    mf "Think of everything you can accomplish if you don't waste time sleeping!"
    mf "*Whispering* Or how much you can fuck if you have an Ichor powered dick hehehe."
    show titalk16 with d3
    p "(Good god, I didn't need to hear that from my teacher.)"
    show titalk17 with d3
    ti "*sigh*"
    show titalk18 with hpunch
    play sound "audio/thruster.mp3"

    "*Crash*"
    show titalk19 with d3
    p "Oh shit is he ok?"
    show titalk20 with d3
    ti "Yeah don't worry about it... Besides, he likes it... a lot... Right sweetie?"
    show titalk21 with d3
    mf "YeEeAaHh."
    mf "I'll go dry myself."
    show titalk22 with d3
    ti "But my water vaporizes as soon as I stop channeling it?"
    hide titalk22 with d3
    mf "Yeah, I busted a fat nut..."
    show titalk23 with d3
    ti "..."
    show titalk24 with d3
    ti "Well... At least you know I'm not lying now."
    p "(Brain, please suppress this memory...)"
    show titalk25 with d3
    ti "Come with me, I'll show you some cool everyday uses of Ichor."
    p "(Now this could be interesting!)"

    scene titalk26 with fade
    ti "Let's start with something simple! This'll be good practice for the other things you can do with it!"
    ti "Ichor at its core is an energy, a unique energy, but an energy nonetheless."
    ti "Now, what types of energy do you know of?"
    show titalk27 with d3
    p "Well there's a lot of different forms of energy, but I guess the most common ones I can think of right now are kinetic energy, thermal energy and electricity."
    hide titalk27 with d3
    ti "Yup, those are great examples! Thermal energy is the one we'll focus on for now."
    ti "Don't you find it annoying when you have to wait for water to boil?"
    show titalk27 with d3
    p "I mean, kind of. It would be nice for water to be boiling pretty much instantly."
    hide titalk27 with d3
    ti "Then look at this!"
    show titalk28 with d3
    ti "Here's a bottle of cold water."
    show titalk29 with d3
    ti "Now if I just send a bit of Ichor into it..."
    show titalk30 with d3
    p "Holy crap, it's steaming!"
    show titalk31 with d3
    ti "Exactly! It's not exactly life changing, but it's definitely useful!"
    show titalk32 with dis
    ti "Since you're new to this, when you do it, just imagine that your body is a resevoir full of energy and you're allowing it to flow out."
    ti "The same principles apply for pretty much all types of energy - you can boil water, charge your phone and power an engine all with Ichor!"
    show titalk33 with d3
    p "(Powering an engine...)"
    p "Are you saying I'll never have to pay to gas up a car in my life?"
    show titalk34 with d3
    ti "Yup! Not that you need one anyways, I'm pretty sure you already found a more useful and efficient form of travel."
    hide titalk34 with d3
    p "Oh, true."
    show titalk34 with d3
    ti "Some of us can augment our physical abilities with Ichor like you, but we all have a limit."
    ti "The limit exists simply because different gods are naturally more talented with specific forms of Ichor usage."
    show titalk35 with d5
    play sound "audio/waterDrip.mp3"
    ti "I, for example, can conjure and dissipate water with ease, and my sister can manipulate light waves to create illusions."
    hide titalk35 with d5
    stop sound
    ti "These powers are much more complicated than simply giving things energy. I don't quite understand it myself, I simply know how to do it like your heart knows how to beat."
    hide titalk34 with d3
    p "If that's the case, what exactly IS my \"natural\" power?"
    scene titalk36 with d3
    ti "From what I've seen and heard, your power is an unusual one."
    show titalk37 with d3
    ti "I won't pretend to completely understand it but somehow you seem to be able to attune yourself to the usage of specific powers."
    show titalk38 with d3
    p "So that's what happens when I touch an object of power?"
    hide titalk38 with d3
    ti "I think so, we'll have to test your powers eventually to get an understanding but we at least know that part."
    show titalk34 with d3
    ti "Aside from that, as you might have realized, the sky is the limit for simple Ichor usages! Anything that requires energy, you can manipulate! Only once you've figured out how to properly do it though."
    show titalk39 with d3
    ti "I don't recommend stimulating a human with Ichor though."
    show titalk40 with d3
    p "Why not? If someone is tired, I can't just wake them up?"
    hide titalk40 with d3
    ti "Unfortunately not, I don't understand the specifics behind it but Ichor generally won't damage humans, however it causes extreme pain to them, pain beyond imagining. Humans and Ichor are simply incompatible."
    ti "It is the same for all mortal creatures for that matter."
    scene titalk41 with d3
    p "(Mortals...)"
    p "I'm no longer a mortal, am I?"
    show titalk42 with d3
    ti "You are not."
    hide titalk42 with d3
    p "That was a stupid question, of course I'm not..."
    show titalk43 with d3
    ti "There are no stupid questions [p]! I'm here to help you learn, any and all questions are valid."
    hide titalk43 with d3
    p "..."
    p "Can gods die?"
    show titalk44 with d3
    ti "...They can unfortunately, it happens sometimes."
    show titalk45 with d3
    ti "A lot actually, most of them already have died. Not many of us are left..."
    show titalk46 with d3
    p "I won't dive deeper into it if it's a senstive subject, I'd just like to know what can kill us."
    show titalk47 with d3
    ti "Historically speaking, the greatest killer of gods has been gods themselves. War between gods is horrific."
    show titalk48 with d3
    ti "Other than that, we cannot die from old age. Killing a god generally requires another non-mortal being, such as monsters or the old ones. Mortals have managed to kill gods in the past though."

label tiaQuestions:
    scene titalk46 with dis
    if monsters and oldOnes and godSlayer:
        jump tiaQuestionsDone
    else:
        menu:
            "Monsters exist?" if not monsters:
                jump monstersExist

            "Who are the old ones?" if not oldOnes:
                show titalk49 with d3
                ti "A group of vile cunts!"
                jump oldOnes

            "How did a mortal kill a god?" if not godSlayer:
                show titalk48 with d3
                ti "It's very rare but it has happened a few times."
                jump stygianWraith
            "Không hỏi nữa":

                jump tiaQuestionsDone





label monstersExist:
    $ monsters = True
    show titalk48 with d3
    ti "They do, unfortunately. Luckily for humans, there are very few left in this realm. It wasn't always this way..."
    hide titalk48 with d3
    p "They used to be more common?"
    show harpy with fade
    ti "Way more common. There was a time where they dominated the planet, during the dark ages actually. This is why there is so little recorded history during that period of time, especially in Europe. They were hit the hardest."
    show romemonster with fade
    ti "It all started shortly before the fall of the Roman Empire. Monsters were attacking everywhere and the empire ended up crumbling. People scrambled to form smaller kingdoms in an attempt to protect their lands."
    p "(Damn this is way more interesting than history class. I wish [mf] taught us this history.)"
    jump tiaQuestions

label oldOnes:
    $ oldOnes = True
    show titalk48 with d3
    hide titalk49
    ti "*Clears throat* Sorry, they just have a tendency to ruin everything, and for absolutely no reason."
    ti "They come from another plane of existence. No one knows how they came to be, but they're a nasty bunch. Their existence defies all laws of reality."
    ti "To be fair, most of them don't actually do much or even have a consciousness. The ones that are actually active though, cause a lot of trouble. Dagon is one of them."
    ti "The unconscious ones remain troublesome however. They unintentionally inflict psychosis among other things onto people. The dancing plague of 1518 is an example of this."
    ti "They very rarely manifest out of the abyss and for a long time, they were sealed there. Recently, however, Dagon has managed to break free..."
    hide titalk48 with d3
    p "..."
    p "(This kind of reminds me of the vision I had of [c]'s past...)"
    show titalk48 with d3
    ti "Are you alright [p]?"
    hide titalk48 with d3
    menu:
        "Ừ tôi ổn":
            p "Yes, it's just a lot to take in..."
            show titalk48 with d3
            ti "I understand, take all the time you need!"
            jump tiaQuestions
        "Kể cho cô ấy chuyện với [c]":

            $ tiaTold = True
            p "Something happened the other day and I'd like to get your input..."

    p "I was at a classmate's place the other day to work on a project. You might have heard of her, her name is [c]."
    show titalk48 with d3
    ti "Oh yes, [mf] has talked about her. What happened?"
    hide titalk48 with d3



    p "We were talking and ended up discussing deaths of loved ones, when suddenly a dark aura surrounded her. Next thing I know, I'm knocked out and experiencing a vision of her past."
    p "I saw her parents performing some ritual in an attempt to summon... an entity."
    p "(I probably shouldn't mention that I know about the Norns yet, it just doesn't feel right.)"
    p "They were hoping this entity could cure a disease Chloe's mom had, so that she could be around to see her daughter grow up."
    p "I think the ritual failed though, some kind of entity possessed her mom and seemed to drain the life out of her dad."
    p "What was that?"
    show titalk48 with d3
    ti "Fascinating... It seems Harpo was right."
    hide titalk48 with d3
    p "Ý cậu là sao?"
    show titalk48 with d3
    ti "[c] comes from a long bloodline of powerful witches, they are humans who somehow have the ability to manipulate Ichor on a lesser level than what gods can do."
    ti "Harpo thought [c] could possibly have untapped potential and wanted to meet her the night we invited you, but [mf] hasn't seen her in a while and hasn't been able to talk to her."
    hide titalk48 with d3
    p "So that night, you guys wanted to meet both me and [c]?"
    show titalk48 with d3
    ti "We did, you were the priority however since you are a god, we followed through with the meeting without her."
    ti "What you witnessed was Dagon's return to Earth. What Dagon drained from her father was likely his spirit, the Old Ones feed off it. It's the same thing that happened to my husband."
    ti "It's fascinating that you somehow witnessed it before even knowing what was happening. It's a good thing, as now you know what the enemy looks like and can't be blindsided."
    hide titalk48 with d3
    p "Is there..."
    p "Is there any way we can save [c]'s mom? Is she still in there?"
    show titalk48 with d3
    ti "It's impossible to tell. I'm sorry to say, but even if she is in there, she's likely broken from the agony of containing Dagon..."
    p "(One more reason for me to destroy Dagon when we finally meet...)"
    jump tiaQuestions

label stygianWraith:
    $ godSlayer = True
    show titalk48 with d3
    ti "The most notable of these god slayers is known as \"The Stygain Wraith\"."
    show wraith with fade
    ti "He is a human cursed to wander the lands for all eternity. We don't know why, but he cannot die, and through sheer willpower has managed to amass enough strength to rival gods."
    hide wraith with fade
    ti "Should you ever face him in battle, run. That is the only advice I can give you, it is not a fight worth risking your life over."
    hide titalk48 with d3
    p "Does he actively seek out gods to kill though?"
    show titalk48 with d3
    ti "Normally no, he only actively seeks out his enemies. If you come across him, don't get on his bad side."
    hide titalk48 with d3
    p "Noted."
    jump tiaQuestions


label tiaQuestionsDone:
    scene titalk50 with dis
    mf "I'm back!"
    mf "Did you teach him how to turn Ichor into kinetic energy to get the bowels flowing when you're constipated?"
    show titalk51 with d3
    mf "That's saved me more than a few times, heheh."

    play sound "audio/thruster.mp3"
    show titalk52 with d3

    mf "Oh yeAaAaahhH!"
    show titalk53 with d3
    mf "Great, now I have to go clean up again..."
    p "..."
    show titalk54 with dis
    p "Was he always like this?"
    show titalk55 with d3
    ti "No... Well, enjoying being hit yes, but the rest no..."
    show titalk56 with d3
    ti "He's a shell of his former self and acts way out of line sometimes..."
    show titalk57 with d3
    p "I'm sorry, it must be hard..."
    hide titalk57 with d3
    ti "It was, but I've mourned his loss already."
    ti "He doesn't have much time left and I want him to be happy in his final days. I owe him for the time we were together."
    show titalk57 with d3
    p "W-what do you mean?"
    hide titalk57 with d3
    ti "Strengthening him to demi-god levels is unfortunately not a permanent solution. It bought him some time but he's at the end of his rope."
    ti "As I said, humans and Ichor are incompatible."
    show titalk57 with d3
    menu:
        "Tôi xin lỗi":
            hide titalk57 with d3
            ti "It's alright, it's not your fault [p], but thanks for your concern."
        "Bạn vẫn còn yêu anh ấy?":

            p "I'm sorry if I'm overstepping by asking this, but do you still love him?"
            ti "..."
            hide titalk57 with d3
            ti "For a long time, I asked myself the same question. But I know now, not anymore..."

    ti "When we first started dating, he was everything I had dreamed of."

    ti "My mother, Ishtar, had taught me to never fall in love with a mortal. Even if they are an amazing individual, their life flashes by in the blink of an eye and then they die."
    ti "You're then left to mourn and grieve. Can you imagine the pain of drowning in grief and loneliness as the life you have built with the love of your life fades away?"
    ti "History moves on and everyone forgets about them, but you. To you, no matter how much time passes, everything continues to remind you of them until you end your own life, or someone does it for you."
    ti "I knew, and feared this. I've been alive for far longer than you might imagine, and in all this time, I had never fallen for a human."
    ti "Humans are so flawed that it becomes easy to see them in a bad light. In fact, this is why so many gods look at humans with disgust."
    ti "These evident flaws that I saw in humans is what allowed me to go so long without falling in love with one."
    show titalk57 with d3
    p "I understand, but surely gods can't be perfect either?"
    hide titalk57 with d3
    ti "You're right about that, I have come to realize this with time. For most of my life, I believed gods were the pinnacle of all creation, since that is what I was taught."
    ti "But I guess it's easier to point fingers at others than to look within yourself and acknowledge your faults."
    ti "A lot of that started to change when I met him..."
    ti "Physically, he was flawless which caught my eye. I secretly followed him around for a while out of curiousity."
    show titalk57 with d3
    p "A god had time to follow a human going about their day?"
    hide titalk57 with d3
    ti "It happens more often than you might think. Eternity gets boring after a while during periods of peace. Sometimes gods use them as their playthings, and other times, they are just curious like me."
    ti "Ever heard of the story of the Annabelle Doll?"
    show titalk57 with d3
    p "Yeah why? Was that a god messing around?"
    hide titalk57 with d3
    ti "That was my sister [mad], she saw a woman yelling at a waiter for no valid reason and decided to mess with her a bit by pretending to be a demon in a doll she had."
    show titalk57 with d3
    p "Holy shit hahaha!"
    hide titalk57 with d3
    ti "[mad] is a bit of an asshole at times but she comes up with wild pranks!"
    ti "Back to the story."
    ti "As I was following him, I saw him help an old lady across the street, save a cat from a tree, save kids in a burning orphanage and convince a man not to jump to his death."
    ti "All of this was during his routine walk to university!"
    show titalk57 with d3
    p "(Those are such generic \"Good guy\" things that I almost can't believe it...)"
    p "Wow!"
    hide titalk57 with d3
    ti "That's not all, when he got to school, there was an active shooting going on and he managed to dodge all the bullets and knock the man out in one punch!"
    show titalk57 with d3
    p "(Was [mf] a gigachad before he turned into this?)"
    hide titalk57 with d3
    ti "After witnessing that, I couldn't help myself, I had to talk to him."
    show titalk58 with d3
    ti "But now, none of that matters."
    ti "I always knew that one day he'd get old and pass away, but I always thought that if I could at least be with him for the rest of his life and make him happy, then it would be worth it."
    ti "I just never expected it to happen so fast and that he'd lose everything that made him... Him."
    ti "It's been rough but on the bright side, his behaviour made it easier to move on than it should have been."
    hide titalk58 with d3
    ti "We might be married but at this point I'm more of a caretaker if I'm being honest."
    show titalk57 with d3
    p "I'm sorry you have to go through this. If there's ever anything I can do, just let me know."
    scene titalk59 with d3
    ti "Cảm ơn [p]."
    ti "When [h] told me he was going to recruit you, I was worried that you might be an asshole. I'm glad you're nice, it's been a wonderful surprise."
    menu:
        "Cảm ơn":
            show titalk60 with d3
            p "Thanks [ti], that's nice to hear."
        "Bạn cũng là một bất ngờ thú vị":

            $ tia_love += 1
            show titalk60 with d3
            p "Same goes to you, imagine my surprise when [mf] introduced a beauty like you as his wife!"
            show titalk61 with d3
            ti "Hahah I guess that would be quite the surprise. I'm glad I caught your eye."


    show titalk62 with d3
    "*Loud popping sound*"
    mf "AAAHHHH! GET OVER HERE TIA, I DISLOCATED MY FUCKING SHOULDER!"
    show titalk63 with d3
    ti "How the fu... *Sighs*."
    scene titalk59 with d3
    ti "Alright well we've kept you here long enough, make sure you practice using Ichor at home. Just focus and feel it flowing through you, you'll master it in no time!"
    show titalk60 with d3
    p "I will, thanks for everything tonight [ti]."
    hide titalk60 with d3
    ti "You're welcome! Thank you for coming over, it's been pleasant talking to you."
    if not tiaTold:
        ti "By the way, if you see [c] from school, let her know [mf] wants to talk with her."
        ti "She's not a god but she comes from a long line of witches and wizards."
        ti "They aren't as strong as gods but can manipulate Ichor a little."
        ti "She was supposed to meet us at the same time as you but [mf] wasn't able to get a hold of her."
        p "([c] is a witch?)"
    ti "You can show yourself out, I'm going to go help [mf]. *Sigh* I have a feeling this is gonna take a while..."

    show titalk64 with d3
    p "(It was really fun talking with her! She was very interesting and seems like a really nice girl.)"
    $ tiaMet = True



label leavingTia:
    show titalk65 with fade
    mf "So... What did you think of him?"
    show titalk66 with d3
    ti "..."
    show titalk67 with d3
    ti "I like him."
    stop music fadeout 2.0


    scene posttitalk1 with fade
    p "(I should get some rest, I'll start my Ichor training tomorrow. Not needing to sleep could come in handy one day.)"
    p "(I don't know if I'd miss it honestly, sleeping. I hated it as a kid but it feels good to have this escape from reality at times.)"
    p "(I'd be a lot more productive if I keep doing stuff at night, that's for sure, but would it be necessary?)"
    if Emily_path == True:
        play music "audio/songs/lessThanEndless.mp3" fadein 2.0
        "*Knocking*"
        p "(Who's knocking on my door at this time?)"
        e "[p], can I come in?"
        p "Sure, come on in."
        show posttitalk2 with dis
        p "What are you doing still up at this time? You usually fall asleep pretty early."
        show posttitalk3 with d3
        e "I... Was having trouble sleeping..."
        show posttitalk4 with d3
        e "There's just a lot on my mind."
        show posttitalk5 with d3
        p "If you want to talk about it, you know I-"
        hide posttitalk5 with d3
        e "I know [p], but not tonight."
        show posttitalk5 with d3
        hide posttitalk4
        p "Oh, so uhm, why did you come here if you don't want to talk?"
        hide posttitalk5 with d3
        e "I don't want to sleep alone tonight, can I stay with you?"
        menu:
            "Không":
                $ e_love -= 3
                show posttitalk6 with d3
                p "No, I'm really tired and I don't feel like it."
                show posttitalk7 with d3
                e "Oh... Okay..."
                show posttitalk8 with dis
                stop music fadeout 1.0
            "Có":
                show posttitalk9 with d3
                p "Definitely, I can't say no to that!"
                show posttitalk10 with d3
                e "Thanks, [p]."
                e "Feeling your touch always helps clear my mind."
                p "(I like the sound of that... Although, now probably wouldn't be a good time to try anything, she really doesn't seem to be in the mood.)"
                hide posttitalk10 with d3
                p "Come here, I'll hold you to help you fall asleep."

                show posttitalk11 with fade
                e "Thank you, goodnight [p]."
                show posttitalk12 with d3
                p "Goodnight [e], sweet dreams."
                stop music fadeout 1.0
            "Cút đi":
                $ Emily_path = False
                show posttitalk7 with d3
                e "But..."
                e "Fine then..."
                p "Bitch."
                show posttitalk8 with dis
                stop music fadeout 1.0


    scene black with fade
    ""
    m "Wake up."
    hide mwake1 with dis
    p "..."
    show mwake2 with hpunch
    play sound "audio/slap.mp3"
    m "Wake up, you sleepy fuck. *Slap*"
    play music "audio/songs/calm.mp3" 
    show mwake3 with d3
    p "*Groans* Well that starts my friday just right..."
    show mwake4 with d3
    m "Stop whining, you know I have and could have said worse. Now get up, we have to go."
    hide mwake4 with d3
    p "Fine, fine, just give me a moment..."
    p "(On second thought, nevermind.)"
    show mwake4 with d3
    m "I know you're tired but we-"
    show mwake5 with d3
    play sound "audio/tick.mp3"

    p "Stop."
    hide mwake5 with d3
    p "(Ahhh, much better.)"
    menu:
        "Sờ soạng":
            show mwake6 with dis
            play sound "audio/angel.mp3"
            p "Nice."
            scene black with fade
            p "(I should get some more sleep now though...)"
        "Chống lại ham muốn nguyên thủy":

            scene black with fade
            p "(I shouldn't, besides I'm exhausted.)"


    show mwake1 with dis
    p "*Takes a deep breath*"
    p "(It feels good to finally get a good nights sleep!)"
    show mwake4 with d3
    p "(I should get dressed before I start time again, I don't want her complaining that I'm taking too long...)"

    show mwake7 with fade
    p "(Aaaand I'm ready.)"
    show mwake8 with dis
    play sound "audio/tick.mp3"
    p "On."
    show mwake9 with dis
    m "have to go now, everyone's-"
    show mwake10 with d3
    m "Huh?"
    show mwake11 with dis
    m "..."
    show mwake12 with d3
    m "You stopped time to get more sleep didn't you?"
    hide mwake12 with d3
    p "Yup."
    show mwake13 with d3
    m "*Sighs*"
    p "Are you mad at me?"
    show mwake14 with d3
    m "No, just jealous... Let's go."
    scene mwake15 with dis
    p "Why are you in such a rush to go to school today?"
    show mwake16 with d3
    m "School's closed today, we're doing something else."
    show mwake17 with d3
    p "Since when do we have a day off?"
    show mwake19 with d3
    m "The school just called, they had to cancel classes today to help set up part of the mythology festival in it, or the Evermore festival as they seem to be calling it. Apparently the organizers lost the right to one of its venues."
    show mwake19 with d3
    p "They cancelled school for some random festival?"
    hide mwake18 with d3
    m "Yup, everyone has been talking about it so I knew it was a big deal around here. I just didn't realize just how big of a deal it really is..."
    m "[j] already has her costume for the event. [e], you and I on the other hand don't have one yet so [e] wants us to go shopping with her."
    m "Like right now. We only have today to find a costume, the festival is tomorrow."
    show mwake18 with d3
    p "What? Already?"
    hide mwake18 with d3
    m "Yes, we'll do other things as well since we have the whole day but the costumes are a priority, now get a move on."
    show mwake18 with d3
    stop music fadeout 3.0
    p "Alright alright, let's get going."

label DraxusArrives:
    scene black with fade
    play ambient "audio/forestfield.mp3"
    "Meanwhile."
    show camdrax1 with fade
    cam "(It's been a while since I was last here...)"
    show camdrax2 with d3
    cam "(It feels like ages ago since I left to find [p].)"
    show camdrax3 with d3
    cam "(How Draxus knew he would be here... I'll never understand, but he was right.)"
    cam "(I just can't help but question his motivations in having me come out here to \"assess\" his abilities, even less so now that I've seen [p] for myself.)"
    show camdrax4 with d3
    cam "(I mean, I'm grateful he sent me out here to reunite with him, but these aren't the circumstances I'd have hoped for.)"
    cam "(If I lose him all over again, I don't know how I'd get through it. [p]'s been my last beacon of hope for so long, just knowing he was still out there and that we could meet again got me through so much.)"
    show camdrax5 with d3
    cam "(But I was always so scared to actually find him... What would he think of me now? After everything I've done, after what I've become...)"
    cam "(It's taken everything I have just to keep myself from becoming too vulnerable, keep myself from spending too much time with him.)"
    hide camdrax5 with d3
    cam "(I know you were looking out for me dad, but this is no way to live.)"
    play sound "audio/magicRumble.mp3"
    play music "audio/songs/callOfTheNorth.mp3"
    "*Rumbling*"
    cam "(Well looks like he's here. Where the hell is [am]? She was supposed to be here by now.)"


    scene camdrax7 with dis
    show camdrax8 with dis
    show camdrax9 with d3
    show camdrax10 with dis
    show camdrax11 with dis
    show camdrax12 with dis
    scene camdrax13 with dis
    dra "Where are they?"
    show camdrax14
    cam "[ha] couldn't make it, Commander. This is a crucial moment for her to keep up her front at work. [am] was supposed to be here though, I don't know where she is."
    hide camdrax14
    dra "Find her."
    dra "Update me on the mission's progress as well. Tell me about [p], and don't omit a single detail, however insignificant."
    show black with fade
    stop ambient

label MallWithGirls:
    stop music fadeout 1.0  
    scene mwgirls1 with fade
    play music "audio/songs/windDown.mp3"
    p "Finally, some good fucking food."
    show mwgirls2
    p "You girls took so long, I'd have died if I didn't eat that crappy hotdog from that street vendor."
    show mwgirls3 with d3
    m "Gods can die of starvation?"
    show mwgirls4 with d3
    p "Uhh, probably not, it's just a figure of speech."
    show mwgirls5 with d3
    e "*Khúc khích*"
    scene mwgirls6 with d3
    e "Anyways can't you sustain yourself purely off of Ichor now?"
    show mwgirls7 with d3
    p "If I knew how..."
    show mwgirls8 with d3
    m "Hold up."
    m "You're telling me that you discovered you're a god, met a goddess who told you how your powers work, and yet you still haven't tried them out?"
    show mwgirls9 with d3
    p "Well, when you put it like that, I sound like an idiot."
    hide mwgirls9 with d3
    m "That's because you are an idiot, idiot."
    m "You better start taking this seriously because who knows what kind of enemies you're gonna start coming across. You need to be prepared for anything!"
    show mwgirls10 with d3
    m "None of us want to lose you [p]."
    scene mwgirls11 with d3
    e "She could have been nicer about it, but she's right [p]. I'd sleep better at night if I knew you had mastered your abilities, but as it stands, we don't even know how strong you are."
    p "(They're bringing up some good points, I've been slacking off. I just don't want things to change but I guess they already have.)"
    show mwgirls12 with d3
    e "Oh I know! You said [ti] was able to make water boil using her powers right?"
    show mwgirls13 with d3
    p "Yes?"
    show mwgirls14 with d3
    e "Why don't you try heating up your coffee? You haven't developed your powers much so you might not be able to make it boil yet, but if you can heat it up a bit, it would be a good start!"
    hide mwgirls14 with d3
    p "I guess there's no harm in trying."
    show mwgirls15 with d3
    m "That's more like it, let's see what you can do."
    scene mwgirls16 with d3
    p "([ti] said to imagine my body is a resevoir of energy, all I have to do is let some of it flow out of my hands...)"
    p "I feel something, I think it's gonna work."
    show mwgirls17 with vpunch
    play sound "audio/bassHit.mp3"
    e "Great! Let's see ho-"

    show mwgirls18 with d3
    e "EEEEEK!"
    show mwgirls19 with d3
    m "Oh crap it smells like shit, did you burn all the coffee?"

    show mwgirls20 with d3
    e "I guess my theory was wrong, maybe you should learn to limit your powers a bit..."
    show mwgirls21 with d3
    m "More interestingly, it seems you might be fireproof, you were just holding the burning cup in your hands."
    show mwgirls22 with d3
    p "Huh, I did it out of instinct but I guess you're right..."
    show mwgirls23 with d3
    m "Did [ti] warn you something like this could happen? If this was normal, she likely would have told you about it beforehand..."
    hide mwgirls23 with d3
    p "She didn't say anything about that, maybe I should give [mf] a call to ask him about it."
    show mwgirls23 with d3
    m "Do it, I'm curious to see what he has to say about it."

    scene black with fade
    play sound "audio/phoneRing.mp3"
    "*Ringing*"
    show mwgirls25 with moveinright
    stop sound
    mf "[p] my boy! How's it going?"
    show mwgirls26 with d3
    p "Pretty good, thank you! I was actually calling about something that concerns me, it's about my powers."
    hide mwgirls26 with d3
    mf "Oh have you been testing them out?"
    show mwgirls26 with d3
    p "I have! That's actually why I wanted to talk to you."
    hide mwgirls26 with d3
    mf "Go ahead then, ask away!"
    show mwgirls26 with d3
    p "I tried heating up a coffee with Ichor just now and when I starting using my Ichor, it evaporated immediately and the cup caught on fire."
    show mwgirls27
    play sound "audio/memeBoom.wav"
    mf "IT FUCKING WHAT!?"
    p "I-"
    scene mwgirls28 with d3
    mf "TIA GET OVER HERE, THE KID'S A FUCKING MONSTER!"
    show mwgirls20 with moveinleft
    e "I guess that really wasn't normal..."
    show mwgirls29 with moveinright
    ti "[p], what's wrong? What did he mean by that?"
    show mwgirls30 with d3
    p "I don't know, I tried heating up a cup of coffee using Ichor just now but evaporated and the cup caught on fire."
    show mwgirls31 with d3
    play sound "audio/memeBoom.wav" 
    ti "IT WHAT!?"
    show mwgirls32 with d3
    p "Uhmm, it caught on fire?"
    hide mwgirls32 with d3
    ti "Hmm, were you trying to use a large amount of Ichor?"
    show mwgirls32 with d3
    p "Not really, I still can't really gauge how much I'm using but I was just trying to let a bit of my Ichor flow into the cup."
    hide mwgirls32 with d3
    ti "You should know instinctually how much you are using relative to the amount you're able to harness..."
    show mwgirls33 with d3
    ti "This is fascinating. I could do that myself, but I've been practicing for a long time now! Most gods struggle to heat a small cup on their first try."
    show mwgirls34 with d3
    p "I guess I'm not like most gods then."
    show mwgirls35 with d3
    hide mwgirls34
    ti "You certainly aren't, I'm gonna have to look into it."
    hide mwgirls35 with d3
    ti "Be careful though [p], and make sure you don't use Ichor on humans."
    ti "I know I've warned you before but knowing your ability now, I just need you to make sure you don't put someone through that."
    show mwgirls34 with d3
    p "Don't worry [ti], I'll be careful."
    hide mwgirls34 with d3
    ti "Perfect, see you soon [p]!"
    scene mwgirls34 with d3
    p "Goodbye [ti]!"
    show mwgirls23 with moveinleft
    m "What did they say?"
    show mwgirls22 with d3
    p "Well, most gods have trouble warming up a cup when they first start using Ichor."
    p "I was only trying to use a bit, but that happened."
    p "[ti] said that I'd know instinctually whether I was using a bit or a lot 'relative' to the amount I'm able to harness."
    hide mwgirls22 with d3
    m "Interesting choice of words... If you used a small amount relative to how much you can use, you can probably use a fuckload of Ichor."
    show mwgirls22 with d3
    p "I guess so."
    show mwgirls24 with d3
    e "Then you really need to learn how to control it. It could be dangerous if you don't and if you do, maybe you'd become unstoppable!"
    hide mwgirls24 with d3
    p "Like a 'Supreme God'?"
    hide mwgirls22 with d3
    m "Slow down there dude, you're still just [p], don't let this get to your head."
    show mwgirls22 with d3
    p "Em nói đúng."
    hide mwgirls22 with d3
    m "Let's just get going before the employees realize the cause of the smell, I don't wanna get banned from here."
    m "Their coffee is so good!"
    show mwgirls22 with d3
    stop music fadeout 3.0
    p "Alright alright, let's get going."


label natWithRCMP:
    play music "audio/songs/detective.mp3"
    scene black with fade
    show nrcmp1 with fade
    n "..."
    show nrcmp2 with d5
    to "So! Did you find anything interesting in our files? We managed to get collaboration from the US, hopefully there's something? Anything at all?"
    show nrcmp3
    n "The biggest similarity I could find is the circumstance around the death. Shot dead without anyone around who could hear it somehow."
    n "The only other similarities I could find seem to be that they both like Dungeons and Dragons. They seem to be playing the same \"Campaign\", I guess they call it?"
    n "That's just an assumption but I just don't get how that has anything to do with the murders."
    show nrcmp4
    ma "*Grunt*"
    show nrcmp5 with d3
    to "You think so [ma]?"
    hide nrcmp5 with d3
    ma "*Grunts twice*"
    n "Is he saying something?"
    show nrcmp5 with d3
    to "You're right [ma], we need her to know everything we know if this case is gonna get anywhere."
    hide nrcmp5 with d3
    ma "*Long grunt*"
    show nrcmp5 with d3
    to "We need to get on the same page here if we're to get anywhere with the case."
    show nrcmp6 with d3
    to "For that reason we'll tell you about the Order."
    show nrcmp7 with d3
    n "The Order of Dagon?"
    hide nrcmp7 with d3
    to "The Esoteric Order of Dagon."
    show nrcmp7 with d3
    n "So it's not a dungeons and dragons thing?"
    hide nrcmp7 with d3
    to "I know back in the day people used to say D&D was the devil's game but this has nothing to do with the game."
    to "The Order of Dagon is very real and they seem to have members around the world."
    to "It's an underground cult that no one seems to be aware of but they seem to be particularly active around these parts."
    show nrcmp7 with d3
    n "Why here?"
    hide nrcmp7 with d3
    to "Well, this isn't a Hollywood movie, not everything happens in the United States. We get some action up in Canada too."
    to "Aside from that, we don't know yet."
    show nrcmp7 with d3
    n "What about the other group? The Oathbound I believe they were called, what do they have to do with this?"
    hide nrcmp7 with d3
    to "They seem to be a counter-group to the Order."
    to "Originally we believed them to be behind the murders of the cultists, but we found no evidence that members of the Oathbound are behind it."
    show nrcmp7 with d3
    n "Meaning we have a third party involved in all of this."
    hide nrcmp7 with d3
    to "You catch on quick."
    to "A third person or group seems to be behind it all. The MO is always the same, a single gunshot that no one heard."
    show nrcmp8 with d3
    n "Have you found any reason that would motivate someone to do this?"
    show nrcmp9 with d3
    to "That's what we've been trying to figure out."
    to "The Order of Dagon seems to believe a \"Great Shift\" is coming, although what that means is anyone's guess."
    to "In preparation for this event the leaders have a goal to \"kill or corrupt all gods\" and secure the future."
    to "We believe the cultists may have been convinced that joining the cult is the only way they can be on the right side of history when this Great Shift occurs."
    to "They simply want to secure a place for their loved ones for when shit hits the fan."
    to "This has led them to being involved with a lot of sketchy businesses and people."
    to "This seems to be the motivating factor for anyone joining the cult but a reason for killing the cultists so far appears to be pure vigilantism."
    to "Murders associated to the cult date back about 17 years but this current MO seems to have become their standard procedure only recently."
    to "They were much messier before."
    to "In fact the real reason we recruited you is because you were involved in the investigation of one of these events, although it was deemed an accident at the time."
    show nrcmp10 with d3
    n "I was? Which one?"
    show nrcmp11 with d3
    to "The Romano family."
    n "(Romano... Wait, Camilla's family?)"
    to "The fire was no accident. Somebody wanted that family dead."
    show nrcmp12 with d3
    n "But my son, he was living with them at the time before I adopted him... Was he possibly a target?"
    show nrcmp13 with d3
    to "If he's still alive then I highly doubt he was. I was unaware of this connection however, this could prove highly valuable."
    ma "*Grunts loudly*"
    n "(I shouldn't mention Camilla for now, [p] just got her back in his life, I don't want him to lose her again because of me.)"
    stop music fadeout 2.0
    to "Do you mind telling us about him? This could seriously help out with the case."

label evermoreFestivalStart:

    scene black with fade
    show festart1 with fade
    play music "audio/songs/chillHouse.mp3"
    p "So this is what they spent all day setting up yesterday?"
    show festart2 with d3
    m "It's a little underwhelming."
    show festart3 with d3
    a "Looks like they ran out of time, the change of venue was pretty last minute. Don't worry though, there are other better spots everywhere!"
    show festart4 with d3
    p "Oh [a]! How are you?"
    hide festart4 with d3
    a "I'm great! I'm so excited, it feels like the last festival was years ago!"
    show festart5 with d3
    e "I'm looking forward to seeing the rest, but why are we starting here?"
    show festart6 with d3
    a "Well, participating in an Evermore festival costume contest is a must for anyone who comes and the school is where it's hosted!"
    a "It can also be a little long, so I figured we'd get it done right off the bat, see the cool costumes, and then just enjoy the rest of the festival afterward!"
    show festart7 with d3
    j "I like that idea! Besides, I'm really curious what kind of costumes people will have!"
    show festart8 with d3
    m "Me too actually, surely no one can have a costume as bad as [p]..."
    show festart9 with d3
    p "Come on, all the other costumes were sold out..."
    menu:
        "Tạo dáng":
            $ poseStruck = True
            p "Besides..."

            show festart10 with flash
            play sound "audio/rangerPose.mp3"
            p "I feel unstoppable in this suit."
            m "*Sighs*"
            m "The Supreme God huh?"
            e "*Khúc khích*"
            j "Gì cơ?"
            m "Oh nothing."
        "Đừng":
            show festart11
            p "(This thing is so tight, I'd probably rip a hole in my crotch if I tried.)"

    scene festart6
    a "Well I like it, it's a fun costume!"
    a "You do look a little dumb though. *Giggles*"
    show festart8 with d3
    m "Don't stray too far from us, people are going to think you're some lost overgrown child."
    show festart9 with d3
    p "Alright alright, that's enough now, let's just go sign you girls up for the contest."
    show festart12 with d3
    e "What do you mean? You won't participate?"
    hide festart12 with d3
    p "No. I don't think I will."
    show festart13 with d3
    m "Do you really think you have a choice?"
    m "What kind of big sis would I be if I let you come here dressed like that and NOT participate?"
    hide festart13 with d3
    p "A good one?"
    show festart13 with d3
    m "The opposite, let's go sign up."
    if poseStruck:
        m "Besides, it'd be a shame if no one else could see that pose you just did."
    hide festart13 with d3
    p " Ugh, fine I guess."
    show festart14 with d3
    a "Yay!" (multiple=2)
    j "Hurray!" (multiple=2)
    p "(God, what's wrong with me?)"
    p "(I can lift a car and yet she still gets her way.)"
    p "(I guess godhood doesn't magically get rid of the fear of [m]'s wrath.)"
    scene fsignup1 with fade
    conwork "Welcome! Are you here to sign up for the contest?"
    conwork "Oh hey [a], I'm glad to see you back this year!"
    show fsignup2
    a "Thanks! I brought some friends this time, it's their first time at the festival!"
    hide fsignup2
    conwork "Oh my! If they're friends of yours then I'm sure they'll do great."
    conwork "Will they be doing a performance in their costume or simply participate in the aesthetics contest?"
    show fsignup3
    a "What do you say guys?"
    show fsignup4
    p "There's no way I'm do-"
    show fsignup5
    m "What's the reward for winning the performance contest?"
    scene fsignup1
    conwork "A lifetime free VIP Platinum Pass to any Six Flags amusement park!"
    show fsignup4 with hpunch
    p "Sign me up!"
    show fsignup6 with d3
    e "Thật sao?"
    show fsignup7
    j "Yay, I can't wait!"
    show fsignup8 with d3
    a "So that's all it took, huh?"
    scene fsignup4
    p "What's a little embarrassment compared to a lifetime of joy?"
    show fsignup9
    m "I'll be looking forward to this."
    m "The rest of us won't be performing, we're just doing the aesthetic part."
    hide fsignup9
    p "Wait wait wait wait."
    p "You're gonna let me do this alone?"
    show fsignup10
    a "You'll be fine! Besides, a simple costume has a better chance of winning with with a good performance! You wouldn't stand a chance in the aesthetics."
    a "Take it from me, last year's champ!"
    show fsignup11
    j "You won the performance last year? That's amazing!"
    show fsignup12 with d3
    a "It's not that amazing, it's just that barely anyone actually has the balls to perform in front of a huge crowd."
    show fsignup1
    conwork "Your competition wasn't very good, but your performance was nothing to laugh at! I've never seen so many people brought to tears."
    show fsignup2
    a "I was dressed as Tiamat which was cool but I still don't see how it could have been so amazing."
    "Faraway Voice" "Georgia! Where the hell are you!"
    hide fsignup2
    conwork "My boss is calling me, gotta go! I'll get you all signed up. I hope you're ready, the show starts in 10 minutes."
    p "(10 MINUTES!?)"
    scene fsignup9
    m "Well, you're fucked."
    m "You don't even know how to perform anything, you gonna do the harlem shake or something?"
    show fsignup4
    p "Nah that'd be dumb, maybe the Luddy? I don't know, I'll have to think about it."
    hide fsignup4
    m "Well think fast, you don't have much time."
    show fsignup6
    e "Whatever you do, I'm sure it'll be great. Albeit a little dumb."
    show fsignup11
    j "Right! Uh, without the dumb part!"
    show fsignup10
    a "They'll be starting with the aesthetics competition, you should have some time before they get to the performances."
    a "It's also good that you're in the first day's contest, there's usually fewer people."
    scene fsignup4
    p "That's good to know, how do we know when it's our turn though?"
    show fsignup10
    a "Just stay near the front, they'll call you on stage when it's your turn."
    a "Also, the stage might not look like much but the special effects team are amazing during the performances. Sometimes it almost looks like you're in another world up there."
    a "If you do a good job, then you'll be giving them a lot to work with and they can make something amazing out of it."
    hide fsignup10
    p "Thanks, I'll start brainstorming some ideas while I wait."

    stop music fadeout 1.0  
    scene coscont1 with fade
    play music "audio/songs/madeForYouPhonk.mp3"
    p "Some of the costumes have been pretty good! Some look like shit though, what the hell is even that?"
    p "Oh, that's just the principal."
    show coscont2
    play sound "audio/crowd1.mp3"
    "Announcer" "[e], [j], [m], and [a] are our next contestants!"
    show coscont3
    "Announcer" "Three newcomers alongside last year's day 3 performance winner!"
    show coscont4 with d3
    "Crowd Murmuring" "THE [a] from last year?"
    "Crowd Murmuring" "Oh my!"
    "Crowd Murmuring" "I can't wait to see her costume this year!"
    p "Damn, [a] really is popular around here."
    hide coscont4 with d3
    "Announcer" "Up first, is [e]!"
    show coscont5 with fade
    "Crowd Murmuring" "WOW!"
    "Crowd Murmuring" "She's beautiful!"
    show coscont6 with d7
    p "(Damn right!)"

    "Crowd Murmuring" "She's definitely a contender to win!"
    show coscont7 with d7
    p "(Seems like the crowd loves her too.)"
    "Crowd Murmuring" "I think I'm in love!"
    p "(Good luck with that buddy.)"
    scene coscont3 with fade
    "Announcer" "Next up, [j]!"
    show coscont8 with fade
    p "(Wow, she's really in character!)"
    p "(I'll never understand how someone so shy can be so good in these situations.)"
    show coscont9 with d7
    p "(I should probably learn something from that, I AM about to perform...)"
    "Crowd Murmuring" "She's so cute!"
    show coscont10 with d7
    "Crowd Murmuring" "Bro, I don't even wanna fuck her, I just wanna protect her!"
    "Crowd Murmuring" "I know, right!?"
    p "(What in the fuck was that?)"
    scene coscont3 with fade
    "Announcer" "Outstanding! Nothing less from our reigning champ's friends of course!"
    "Announcer" "Next up, [m]!"
    scene coscont11 with fade
    "Crowd" "Holy fuck! Look at those jugs!"
    "Crowd" "They're perfect!"
    p "(Jesus Christ! They're already talking about them!?)"
    show coscont12
    "Crowd" "Mommy!"
    p "(She JUST walked on stage and they're already drooling over her.)"
    p "(Saying it out loud too, do they have no shame?)"
    show coscont13
    "Crowd" "Step on me!"
    "Crowd" "Beat the living shit out of me!"
    p "(...)"
    p "(I can't blame them I guess, kinky bastards...)"
    show coscont14
    "Guy in Crowd" "WOOF WOOF! Be my master!"
    "Girl in Crowd" "That's it Jeremy! We're breaking up!"
    "Guy in Crowd" "Fine! WOOF WOOF."
    p "*Sighs*"
    p "(I'll just tune them out.)"
    scene coscont3 with fade
    "Announcer" "Strange response from the crowd... But it seems they really loved her!"
    "Announcer" "Now, the one and only, [a]!"
    scene coscont15 with fade
    play sound "audio/crowd1.mp3"
    "*The crowd roars*"
    p "(The crowd's reaction is insane!)"
    show coscont16 with d7
    "Announcer" "A fan favourite I see!"
    "Announcer" "Just watch her go!"
    show coscont17 with d7
    "Crowd" "I wish she was performing! Her performance was a work of art last year!"
    p "(The worker really wasn't kidding about that performance.)"
    show coscont18 with d7
    "Announcer" "All good things must end, that was truly a spectacular group!"
    scene coscont3 with fade
    "Announcer" "Thankfully, our next performer is another newcomer from out of town, and his outfit is absolutely badass!"
    "Announcer" "Get ready for... Uhh, Draxus?"
    "Crowd" "Dra-what now?"
    show coscont19 with fade
    "Crowd" "Nevermind his name bro, look at that dude!"
    p "(Holy shit!)"
    show coscont20
    p "(He must be like 7 feet tall!)"
    p "(And that sword!)"
    show coscont21
    p "(No... It's much too big to be called a sword.)"
    p "(Massive.)"
    p "(Thick.)"
    p "(Heavy, and far too rough.)"
    "Crowd" "Dude! That's a heap of raw iron!"
    p "(The girls are coming back, I better congratulate them.)"
    scene coscont22 with fade
    j "How did we do [p]?"
    show coscont23 with d3
    m "Didn't you hear the crowd? We all did amazing!"
    show coscont24 with d3
    e "They really loved us!"
    show coscont25 with d3
    a "They did!"
    show coscont26 with d3
    a "Their reaction to [m] was a little weird though."
    show coscont27 with d3
    p "It's fine, there's one more single girl on the market because of you now."
    show coscont28 with d3
    m "*Bonk* Idiot."
    show coscont29 with d3
    m "Ouch..."
    p "(Heh, didn't feel a thing.)"
    show coscont30 with d3
    p "That guy who went after [a] was huge though!"
    show coscont31 with d3
    e "Right?"
    e "I saw him earlier, he's like a walking mountain!"
    show coscont32 with d3
    j "His eye was all messed up too!"
    scene coscont33 with d3
    a "He looks like he's been through hell... How do you even end up like that?"
    show coscont34 with d3
    stop music
    play sound "audio/808impact.mp3" 
    play music "audio/songs/deathwishAttic.mp3"
    dra "Endless torment."
    show coscont35 with d3
    e "EEEK!" (multiple=2)
    j "EEEEK!" (multiple=2)
    m "Hmm?"
    show coscont36 with d3
    j "Jeez! You scared us!"
    show coscont37 with d3
    dra "Be more aware of your surroundings next time."
    show coscont38 with d3
    dra "Good luck..."
    dra "[p]."
    p "(He knows who I am?)"
    p "(I'm even wearing my mask, there's no way he could have recognized me from anywhere...)"
    show coscont39 with d3
    m "Do you know him?"
    show coscont40 with d3
    p "I've never seen him before."

    show coscont41 with d3
    j "Whaaat, really?"
    show coscont42 with d3
    a "That's kind of creepy."
    hide coscont42 with d3
    j "[p] has a stalker?"
    scene coscont40 with d3
    p "I guess?"
    show coscont43 with d3
    stop music fadeout 2.0
    j "*Shivers* I almost peed myself from fright, I'm gonna go to the bathroom and meet you guys back here."
    show coscont44 with d3
    play music "audio/songs/madeForYouPhonk.mp3"  
    a "I'll come with you, wouldn't want you getting lost now!"
    show coscont45 with d3
    j "Ha ha, very funny."

    scene coscont46 with fade
    m "We're gonna have to talk about this [p]."
    show coscont47 with d3
    p "Ý cậu là sao?"
    show coscont48 with d3
    hide coscont47
    e "He's got to be related to your whole god situation."
    e "How else would he know of you when we're so new to town, much less with your mask on."
    hide coscont48 with d3
    m "You should be concerned about whether he's an ally or enemy."
    m "\"Good Luck.\""
    m "Something about the way he said it felt more like a subtle warning than a veiled threat to me..."
    show coscont48 with d3
    e "Right, but it really could be either. It might not be about your performance."
    show coscont47 with d3
    hide coscont48
    p "I'll watch out."
    p "If something happens, I'll freeze time and get you to safety."
    p "There's nothing more I can do for now."
    p "I'm gonna go clear my head, I need to prepare for when I get on stage."
    hide coscont47 with d3
    m "Good luck."
    show coscont49
    p "(I can't even enjoy a festival without this shit coming to kill the mood.)"
    show coscont50
    p "(I can freeze time, lift cars, run at superspeed and talk to fucking animals.)"
    show coscont51
    p "(I shouldn't have to worry about some enemy coming out of nowhere.)"
    show coscont53
    p "(Hold on, is that [c]?)"
    p "(I still haven't seen her since, well since whatever the hell that was...)"
    p "(Should I go talk to her?)"

    menu:
        "Đi gặp cô ấy":
            $ spokeWithChloe = True
            jump speakWithChloe
        "Tiếp tục đi":
            p "(Nah, she's probably still pissed at me anyways.)"

    show coscont3
    "Announcer" "Now begins the performance round!"
    "Announcer" "For today, there will be 3 performances!"
    p "(Oh crap, it's my turn soon!)"
    p "(I still don't know what to do either...)"

label performance:
    scene perform1 with fade
    p "(If I want to win, I need to go all out.)"
    p "(I have unnatural and unfair advantages but if I do it right, I can use my abilities to enhance my performance.)"
    p "(I've never tested them out much so this will be risky, but the Six Flags VIP Platinum pass awaits!)"
    p "(Nothing ventured, nothing gained as they say.)"
    play sound "audio/crowd1.mp3"
    "Announcer" "Our first performer, is the Red Ranger!"
    show perform2
    p "(Thank god he didn't say my name.)"
    show perform3
    "Woman in Crowd" "Power Ranger? Really?"
    "Her Husband" "GO GO POWER RANGERS!"
    stop music fadeout 1.0
    p "*Deep Breath*"
    p "(Hopefully the special effects team is as good as [a] said, here goes nothing...)"
    show perform5 with flash
    play music "audio/songs/hype.mp3"
    p "IT'S MORPHIN' TIME!"
    show perform4
    "FX technician" "(Oh boy, I have to save him some embarassment.)"

    scene perform6
    p "Tyrannosaurus!"

    show perform7 with d3
    p "Yeah!"
    show perform8 with d3
    p "(That's it, I'm never getting laid after this.)"
    show perform9 with d3
    p "We're ready to morph into action!"
    show perform10 with d3
    p "Working together to fight evil!"
    show perform11 with d3
    p "And stopping all menacing monsters!"
    show perform12 with d3
    p "From destroying our planet earth and ruining our universe with evil!"
    show perform13 with d3
    p "Look out, we're not backing down cuz we're the..."
    show perform14 with d3
    p "POWER RANGERS!"
    show perform15 with d3
    "Husband in crowd" "LET'S FUCKING GO!"
    scene perform25 with fade
    m "No fucking way."
    show perform26 with d3
    j "He remembers the speech?"
    hide perform26 with d3
    m "The poses too."
    show perform27 with d3
    m "He looks like an idiot!" (multiple=2)
    j "He's so cool!" (multiple=2)
    show perform16 with d3
    p "(It's working!)"

    p "(If I want to win, maybe I should kick it up a notch.)"
    menu:
        "Mánh khóe thao túng thời gian":

            $ powerRangerTime = True
            p "(They'll probably think it's the special effects, it should be fine.)"
            p "(If I stop and start time over and over I might be able to create after-images, I could make it look like there's a full squad up here.)"
            p "(It's worth a shot!)"
            scene perform17
            play ambient "audio/ticking.mp3"
            p "Stop start stop start"
            show perform18
            p "Stop start stop start"
            show perform19
            p "Stop start stop start"
            show perform20
            p "Stop start stop start"
            show perform21
            "Crowd" "*Cheers intensify*"
            show perform22
            p "Stop start stop start"
            p "(I think it's working!)"
            show perform28 with fade
            p "Bắt đầu" (multiple=2)
            dra "-You've" (multiple=2)
            show perform29 with d3
            p "Stop" (multiple=2)
            dra "got to-" (multiple=2)
            show perform30 with d3
            p "Bắt đầu" (multiple=2)
            dra "-be ki" (multiple=2)
            p "Stop" (multiple=2)
            dra "dding me." (multiple=2)
            scene perform16 with fade
            stop ambient
        "Đừng làm":


            p "(Only an idiot would do that with a crowd present.)"


    p "(Holy shit, they even have pyrotechnics!?)"
    p "(That gives me a terrible yet amazing idea...)"

    show perform30 with fade
    dra "Bumbling idiot... Is this truly our saviour?"

    show perform24 with fade
    p "(Now if I just send the Ichor through the air towards the pyrotechnics...)"
    scene perform23 with flash

    stop music
    play sound "audio/fireWhoosh.mp3"
    "Crowd" "*Shocked in silence*"
    show perform3 with fade
    p "..."
    p "(Was it that bad?)"
    play sound "audio/crowd2.mp3"
    play music "audio/songs/madeForYouPhonk.mp3"  
    "Crowd" "*Erupts in cheers*"
    "Crowd" "That was incredible!"
    "Crowd" "Again!"
    "Crowd" "How did he do that!"
    p "(Looks like I at least did decent.)"
    scene perform30 with fade
    cam "Don't worry, this is the first time I've seen him be so reckless with his powers."
    cam "Don't forget he knows next to nothing, and probably just wants to win really badly. He should understand when we talk to him."
    show perform31 with d3
    dra "For everyone's sake, I pray he does."
    show perform28 with d3
    cam "..."
    cam "I don't remember him being so obssessed with victory though, especially for something so dumb."


    scene perform3
    "Crowd" "Amazing!"
    p "Heh."
    p "They love me."
    show coscont3
    "Announcer" "What a performance! Needless to say, that will be hard to top!"
    "Announcer" "The special effects team have truly outdone themselves this year!"
    "Announcer" "Everyone give it up for the special effects team!"
    "Crowd" "*Cheering*"
    show perform4
    "FX Technician" "*Uncomfortable laugh* (What the fuck just happened?)"
    scene perform32 with fade
    j "That was amazing!"
    show perform33 with d3
    a "The special effects team was incredible! I didn't even know the technology to project realistic 3D images like that even existed yet!"
    show perform34 with d3
    e "Yeah hahah, technology sure is wild."
    show perform35 with d3
    p "It went perfectly! There's no way I lose after that!"
    show perform36 with d3
    play sound "audio/memeBoom.wav"  
    m "Your ripped a hole in the suit [p]."
    hide perform36 with d3
    p "Gì-"
    show perform36 with d3
    m "You can't see it, it's behind your balls."
    hide perform36 with d3
    p "Ah shit, how did you even see that?"
    show perform37 with d3
    m "Secret."
    scene perform34 with d3
    e "We should probably try to find you a new outfit at a gift shop, I don't think that one's gonna hold together much longer."
    show perform37 with d3
    m "It would suck if your balls fell out."
    show perform35 with d3
    hide perform37
    p "True. Didn't you guys want to stay here and see the other performances though?"
    hide perform35 with d3
    e "It's ok, I wanna start looking around and see what the festival has for us to do!"
    show perform38 with d3
    j "You guys can go if you want, [a] and I will stay here and let you know who wins!"
    show perform39 with d3
    m "Nghe ổn với em."
    stop music fadeout 2.0 

    scene aftershow1 with fade
    play ambient "audio/streets.mp3"
    p "Are you sure there's still costumes? I thought the whole point of us shopping the other day was because there wouldn't be any here?"

    e "That was kind of why, but we wanted to shop before the festival because stuff is always overpriced during them."
    show aftershow2
    p "Ý cậu là sao?"
    show aftershow3
    "Vendor" "Hotdog! Hotdog! Get your hotdogs for only $20!"
    show aftershow4
    m "See?"
    show aftershow5
    p "Point taken."
    p "Shouldn't I just get dressed normally at home then? I don't want to pay for overpriced costumes..."
    show aftershow6
    m "Don't worry about it, a classmate gave me a coupon for a free costume at a small shop she'll be running during the festival."
    show aftershow7
    e "They did? Why didn't you tell us?"
    e "We could have used that from the beginning."
    show aftershow8
    m "I just didn't want to have to see her."
    m "You know how I am."
    show aftershow9
    p "Right, you hate people."
    show aftershow10
    m "I don't hate people, people are just all the same."
    m "I'm tired of making an effort to make friends, just to be disgusted with who they are after they remove their mask."
    show aftershow11
    e "[m], that's not a healthy way to think..."
    menu:
        "Bạn nên cởi mở":
            $ m_love += 1
            scene aftershow12
            p "You should try to stay open minded [m], you never know when you might make a great friend."
            p "I'm not saying to jump into a friendship right away, just don't completely close the door until you're sure you want nothing to do with them."
            show aftershow13
            e "Exactly. Besides, she sounds nice! You're pretty cold with most people and she still gave you a coupon for the costume!"
            e "I think she wants to get to know you but you're making it hard for her to do that."
            show aftershow14
            hide aftershow13
            m "Look..."
            m "I know you guys are right, but I can't promise anything. I can't change my habits just like that."
            hide aftershow14
            p "I know, that's why I just want you to keep an open mind about this."
        "*Giữ im lặng*":
            show aftershow14
            m "I don't care if it's not healthy for most people, it's what's been healthiest for me."
            m "I have no more anxiety now that I don't give a fuck about making friends."
            m "As far as I'm concerned, I only need my family. You guys are the only people I can completely trust."
            m "Some others can be alright, like [cam] and [a], but I won't go out looking for those kinds of people myself."
            e "..."

    show aftershow15
    m "Looks like we're here."
    scene costumeshop1 with fade
    play sound "audio/doorClick.mp3"
    stop ambient
    play music "audio/songs/calm.mp3"
    m "Hey [fr]."
    fr "Hi [m]! How are you?"
    show costumeshop2
    m "I'm fine, I'm here about the coupon you gave me the other day. Can I use it for my brother here?"
    show costumeshop3
    fr "For sure! I wasn't sure if you'd come but I'm glad you did!"
    show costumeshop4 with d3
    fr "You must be [p]! [m] doesn't talk much but she told me all about you!"
    show costumeshop5
    p "She did?" (multiple=2)
    e "Thật sao?" (multiple=2)
    hide costumeshop5
    fr "Yes! You must be... Uh, his girlfriend?"
    show costumeshop6
    e "Heheh nothing like that, I'm her sister, [e]."
    hide costumeshop6
    fr "I'm so sorry about the mixup, it's nice to meet you though!"
    show costumeshop7
    e "You too."
    show costumeshop8
    fr "About the costume... I should have a few different costumes available for men but most of our stuff here is for women."
    fr "What size are you? I can go look in the back at what I can get for you!"
    show costumeshop9
    m "Anything that's a kid's extra-large or men's medium will do."
    show costumeshop10
    hide costumeshop9
    p "Uhm, keep it to men's medium please."
    hide costumeshop10
    fr "*Khúc khích*"
    fr "Could you guys stand behind the counter and let customers that come in know that I'm coming back soon?"
    fr "I might take a while back there."
    scene costumeshop7
    e "Sure! We can do that for you!"

    if Melanie_path and Emily_path:
        jump mandeshop
    scene mandeshop19 with fade
    m "Oh? She's back. Seems like she's talking to someone."
    show mandeshop20
    fr "I'm really not interested... Please leave me alone..."

    show mandeshop21 with d3
    "Customer" "Come on..."

    show mandeshop22 with d3
    fr "Let me go!"
    show mandeshop23 with d3
    "Customer" "I'm not even holding hard!"
    show mandeshop24 with vpunch
    play sound "audio/punch.mp3"
    m "She said let her go asshole!"


    show mandeshop25 with d3
    p "(That's gotta hurt...)"

    show mandeshop27 with hpunch
    play sound "audio/slap.mp3"
    m "Now get the fuck out before I call the police!"
    show mandeshop30
    m "My mom's a cop, all it'll take is one call and your life is fucked, get out!"
    show mandeshop31 with d3
    "Customer" "You'll fucking regret this, you bitch!"

    scene mandeshop32 with d3
    m "Are you okay?"
    show mandeshop33 with d3
    fr "That was incredible! I can't believe you actually did that!"
    fr "Thank you so much, I had a feeling you were special when I met you!"
    hide mandeshop33 with d3
    m "It wasn't that incredible..."
    show mandeshop33 with d3
    fr "Are you kidding me? You saved me!"


label mcRealCostume:
    scene mandeshop33 with d3
    fr "I seriously owe you after this!"
    show mandeshop32 with d3
    m "Consider it paying it forward for the costume coupon you gave me."
    hide mandeshop32 with d3
    fr "Alright, fair enough!"
    fr "Speaking of the costume, I left it in the changing room."
    fr "He can go try it on!"


    scene mcnewcostume1 with fade
    m "What is that?"
    fr "Honestly, I have no clue."
    fr "Which I'm assuming is why we haven't sold it yet. It looks pretty good on you though!"
    show mcnewcostume2
    p "Thank you, I just don't know how I feel about walking around with my chest exposed."
    m "Pfft, I'd do it if it was legal, don't be a pussy."
    hide mcnewcostume2
    m "It looks good on you anyway."
    e "I agree!"

    p "It is pretty good I guess, I'll take it then!"
    fr "Great! Have fun with the rest of the festival you guys!"
    $ laylaMet = True


    scene mcnewcostume3 with fade
    j "YOU KICKED HIM?"
    show mcnewcostume4
    e "In the nuts!"
    hide mcnewcostume4
    j "WHAAT?"
    show mcnewcostume5
    m "He had it coming, maybe he'll think twice before harrassing a girl again."
    show mcnewcostume4 with d3
    e "I don't usually like resorting to violence, but honestly, you're right."
    hide mcnewcostume4 with d3
    m "As usual."
    m "Anyways, all that action made me hungry! Where can we get some food around here?"
    show mcnewcostume6
    a "Hold on! We have to tell you who won."
    show mcnewcostume4 with d3
    e "Oh right! I almost forgot about that!"
    scene mcnewcostume5 with d3
    m "Who was it? Don't tell me it was the Dork Ranger?"
    p "(Let's be real, there's no way someone without powers could beat me.)"
    show mcnewcostume7 with d3
    j "It was [p]! I'm so proud of you!"
    show mcnewcostume8 with d3
    a "It was a weird performance but I have to say, I was impressed."
    show mcnewcostume9 with d3
    p "YES! Six Flags, here I come!"
    show mcnewcostume10 with d3
    m "Well, I guess you were pretty impressive."
    show mcnewcostume11 with d3
    e "Yay! So when are you taking me to the amusement park?"
    show mcnewcostume12 with d3
    p "No clue but as soon as we can!"
    scene mcnewcostume10 with d3
    m "Good job, we're gonna go eat. You can go collect your prize and join us after."
    show mcnewcostume12 with d3
    p "Alright sounds good."
    show mcnewcostume8
    a "Just go to see the [conwork] and she'll give it to you."
    show mcnewcostume9 with d3
    p "Perfect, thanks!"


    scene natcostume1 with fade
    p "(Some of the costumes I saw on my way here have been really lame... But some are cool at least.)"
    show natcostume2
    p "(Some have been really hot though!)"
    show natcostume3
    p "(Like that one right there. She's got the body of a goddess!)"
    p "(She's gonna be turning heads all festival that's for sure)"

    menu:
        "Tiếp tục đi":
            p "I'll leave her be, she'll probably be bothered by men enough today."
            jump widowKeptWalking
        "Ngắm cô ấy":

            p "She's so hot, it'd be a waste if I didn't check her out."
            jump widowCheckHerOut
        "Đánh mông cô ấy":

            jump widowSpanked

label natalieFestival:
    scene natcostume13
    n "I am working, actually!"
    n "I'm working on a special assignment right now."
    n "I can't give too many details but I'm basically undercover."
    n "It's great! I'm getting paid to enjoy the festival!"
    show natcostume14 with d3
    p "Nice! Should I be worried for the girls' safety though?"
    p "If you're undercover during the festival, then I'm guessing there might be some criminals around?"
    hide natcostume14 with d3
    n "You should be careful and watch out for them, but not any more than you would at other festivals."
    n "I'm mostly here just in case, but it's likely that nothing is going to happen at all."
    n "I'll call you right away if something is up, that way you can get out with the girls before something actually goes down."
    n "That's if something happens though. Odds are, you'll be safe."
    show natcostume14 with d3
    p "That's reassuring, I'll keep an eye out for anything weird and let you know too."
    p "I mean I have no idea what to look out for but still, I'll do what I can."
    show natcostume15 with d3
    n "Hmm..."
    show natcostume16 with d3
    n "I'll tell you what to look out for, but don't tell anyone and don't look into it on your own."
    n "I'm putting myself at risk by telling you, but I trust you [p]."
    hide natcostume16 with d3
    p "I promise I won't tell anyone, not even the girls."
    show natcostume16 with d3
    stop music fadeout 2.0
    n "Good. Come with me real quick, we'll go somewhere with less people."

    scene natcostume17 with fade
    play music "audio/songs/detective.mp3"
    n "Alright, this is probably going to sound weird to you but please just take me seriously about this."
    n "We're looking out for a cult."
    show natcostume18 with d3
    p "A cult?"
    hide natcostume18 with d3
    n "Yes, a cult."
    n "Normally cults aren't dangerous but this one seems to be planning something that could put lives in danger."
    n "What's worse, is that there seems to be 2 groups fighting against them, and they have members everywhere."
    n "That's why I'm on a special assignment. Few people can be trusted about this."
    p "(This... this sounds familiar, she couldn't be talking about Dagon and the gods, could she?)"
    p "(She also said there was a 3rd group involved in all of this, [h] and [ti] never mentioned anything about that.)"
    show natcostume18 with d3
    p "Umm, does this cult have a name?"
    p "I might overhear something about it without knowing that's the cult you're looking out for if I don't know the name."
    hide natcostume18 with d3
    n "Em nói đúng."
    n "That's the last thing I'm going to tell you though, nothing else after that."
    show natcostume18 with d3
    p "I understand."
    hide natcostume18 with d3
    n "The name of the cult is \"The Esoteric Order of Dagon\"."
    p "(There's no fucking way, she's getting wrapped up in all of this!)"
    n "What's wrong [p]? You just turned white as a ghost."
    show natcostume18 with d3
    p "I- Uh-"
    hide natcostume18 with d3
    n "You've heard that name before, haven't you?"
    show natcostume18 with d3
    p "Uhm no! First I hear of it hehe..."
    show natcostume19 with d3
    n "You're a terrible liar, [p]. Don't forget I've known you long enough to be able to read you like a book."
    p "(Fuck! Now's not the time for her to catch me in a lie!)"
    n "Don't think I haven't noticed how weird you've been acting during the last couple of weeks."
    n "I've been worried about you, but you're a capable young man."
    n "I figured you either had it under control, or you would come to me or your sisters if you needed help."
    n "I was reassured when it looked like you opened up to your sisters about your issue, but then they started to act weird too."
    n "Did it have to have something to do with this cult?"
    show natcostume20 with d3
    p "How did you know I spoke to them?"
    hide natcostume20 with d3
    n "The dynamic between you and [m] changed suddenly, and then with [e] as well, later on."
    n "It was subtle, but a mother notices these things."
    show natcostume21 with d3
    n "I let you be because I was happy to see you guys connect, but maybe I should have done something..."
    show natcostume22 with d3
    p "Don't feel guilty about saying nothing, the girls are safe, you have nothing to worry about."
    hide natcostume22 with d3
    n "Sure the girls are safe, but what about you?"
    show natcostume22 with d3
    p "..."
    hide natcostume22 with d3
    n "Be honest with me [p], are you in the Order?"
    show natcostume22 with d3
    p "I'm not."
    n "..."
    hide natcostume22 with d3
    n "Thank you, I can tell you're telling the truth."
    n "We need to talk tonight, but for now just keep enjoying the festival."
    n "I have to go organize my thoughts, I'll call you tonight when I'm ready to talk."
    n "Feel free to tell [m] and [e] to look out for the cult since they seem to already know about it..."
    show natcostume22 with d3
    p "Alright, sorry I'm causing you so much anxiety with all this..."
    hide natcostume22 with d3
    n "It's alright [p], be careful."
    show natcostume22 with d3
    p "I will."

    menu:
        "Ôm cô ấy":
            $ natHugged = True
            $ n_love += 2
            show natcostume23
            p "I love you mom."
            n "I love you too sweety."
            n "Stay safe, I'll see you later."
        "Để cô ấy yên":

            hide natcostume22 with d3
            n "I'll see you later."

    scene black with fade
    p "(That's not how I was expecting this walk to go...)"
    p "(What does she know about the cult?)"
    p "(Also, who's the third group involved?)"
    p "(Hopefully she can clarify some things for me later.)"
    p "(The whole family is starting to get wrapped up in all this, [j] is the only one left who's clueless about everything.)"
    p "(I'll have to see with [n] if we should tell [j].)"
    p "(If the whole family knows about this and is potentially at risk, she deserves to know.)"
    stop music fadeout 2.0
    p "(Then again, she doesn't have a worry in the world right now. I don't think I want to ruin that part of her...)"

label retrievedSixFlagsPass:
    scene cardreceived1 with fade
    p "(Well that's taken care of.)"
    p "(I have no idea when I'll find the time to go to Six Flags but it's worth having it.)"
    play sound "audio/cellVibrate.mp3"
    "*Phone buzz*"
    p "(Oh, I just got a text?)"
    show cardreceived2
    if not spokeWithChloe:

        p "(It's from Chloe?)"
        c "{i}Hey [p], sorry about how we left things off when we were working on the project.{/i}"
        c "{i}If you don't want to talk to me again, it's alright, but you deserve an answer about what you saw that day{/i}"

        c "{i}If you want to talk, meet me at the bonfire in the field. It's by the road where we first met.{/i}"
        c "{i}Most people are still at the events and activities right now, it should be calm around here when you arrive{/i}."
        c "{i}Nice performance by the way{/i}."
    else:


        c "{i}Hey [p], it's [c].{/i}"
        c "{i}I found a spot where we can talk like we said earlier.{/i}"
        c "{i}Meet me at the bonfire in the field around where we met.{/i}"
        c "{i}Most people are still at the events and activities right now, it should be calm around here when you arrive{/i}."
        c "{i}Nice performance by the way, congrats on winning{/i}."

    p "(I'll send the girls a text real quick to let them know I'm meeting [c].)"
    p "([m] and [e] would probably be worried if I didn't let them know and just didn't meet them.)"
    jump chloeBonfire

label festivalBackToGirls:
    stop ambient fadeout 2.0
    scene afterchloebonfire
    p "(I should probably get back to the girls now though, I've been away from them for a while.)"
    p "(I'll send them a text to see where they're at now.)"

    e "{i}We're at the Kraken Bar, we'll probably stay here until the end of the night!{/i}"
    p "(Nice! A drink would be great right now. I shouldn't overdo it though, I still have to talk to mom tonight.)"
    stop music fadeout 2.0
    p "(I'm curious what [j] is like when she drinks, she wanted to wait until she was 18 but she still hasn't done it...)"

    show piratebar1 with fade
    play music "audio/songs/pirateCove.mp3"
    j "SHOTS! SHOTS! SHOTS! SHOTS!" (multiple=2)
    "Bar Girls" "SHOTS! SHOTS! SHOTS! SHOTS!" (multiple=2)
    p "(This is somehow surprising yet unsurprising...)"
    p "(I'll let her have her fun, I'll go see what [e] and [m] are up to.)"
    show piratebar2 with fade
    m "Welcome back sailor, you've been gone an awfully long time."
    show piratebar3 with d3
    p "Yeah a few things came up, I got a little sidetracked."
    p "I actually saw mom when I was heading to get my Lifetime-Free-VIP-Six Flags-Platinum Pass."
    hide piratebar3 with d3
    m "Just call it the platinum pass dude, we know what it is..."
    show piratebar4 with d3
    e "What was mom doing here? Isn't she working right now?"
    hide piratebar4 with d3
    p "Well yes. *Whispers* She's undercover in the festival right now."
    scene piratebar2 with d3
    m "What are you whispering for, we can't hear shit with all the music!"
    show piratebar3 with d3
    p "*Sighs*"
    show piratebar5 with d3
    stop music
    p "Stop"
    hide piratebar5 with dis
    p "As I was saying..."

    p "Mom is working right now, she's undercover in the festival."
    p "She even has a costume!"
    show piratebar4 with d3
    e "Really? What is she dressed as?"
    hide piratebar4 with d3
    p "I think she was a demon hunter from World of Warcraft."
    scene piratebar2 with d3
    m "Oh shit! How does she look?"
    show piratebar6 with d3
    p "Hot-"
    p "(Fuck, that just slipped out.)"

    p "I meant to say..."
    show piratebar7 with d3
    m "Don't worry, we all know she's hot, there's no need to beat around the bush."
    show piratebar8 with d3
    e "Isn't it a little weird if she's our mom though?"
    show piratebar9 with d3
    m "Nah, he could marry her for all I care, she deserves love too."
    m "Like I've said before, trustworthy guys are hard to come by."
    if Emily_path or Melanie_path:
        m "We have to be willing to share with the ones we love, especially if he's a god."
        show piratebar10 with d3
        p "*Cough* Supreme God"
        show piratebar11 with d3
        m "Relax buddy, I'll call you a supreme god the day other gods start calling you a supreme god."
        hide piratebar11 with d3
        p "Fair enough."
        p "(Her line of thinking when it comes to letting me date anyone is a little flawed, but I'm not gonna start arguing against it.)"
        p "(I'd be pretty thrilled if the whole family started to agree on that.)"
    scene piratebar12 with d3
    play music "audio/songs/eupheme.mp3" fadein 2.0
    p "Anyways, I need to talk to you girls about her investigation."
    p "That's why I bothered to freeze time for us to talk."
    show piratebar13 with d3
    e "What's wrong?"
    show piratebar14 with d3
    p "She's undercover watching out for cult activity."
    hide piratebar14 with d3
    e "I really hope that doesn't mean what I think it means."
    show piratebar14 with d3
    p "She's investigating the Esoteric Order of Dagon."
    show piratebar15 with d3
    e "Oh no..."
    show piratebar16 with d3
    p "That's not all, she knows I know about Dagon's order."
    show piratebar17 with d3
    m "How did she find that out?"
    hide piratebar17 with d3
    p "She seemed to already have suspicions, but I'm also a terrible liar."
    p "There's more..."
    show piratebar17 with d3
    m "What? She knows [e] and I know too?"
    hide piratebar17 with d3
    p "Yep. She's known for a while that you two are involved in what I've been doing."
    show piratebar17 with d3
    m "She might as well be a Norn at this point! How does she figure these things out so easily?"
    scene piratebar15 with d3
    e "We should have known we couldn't keep anything from her..."
    show piratebar16 with d3
    p "Yeah, she and I are gonna talk later. I'm going to tell her everything, I just wanted to give you two a heads up."
    hide piratebar16 with d3
    e "Thanks for letting us know *Sighs*."
    scene piratebar18 with d3
    m "Look on the bright side!"
    m "We're surrounded by booze!"
    m "It's time we have a bit of fun and relax before everything goes bad."
    stop music fadeout 2.0
    show piratebar19 with d3
    e "I guess you're right, we deserve a break after everything that's happened."

    scene piratebar20 with d3
    show piratebar21 with dis
    play music "audio/songs/pirateCove.mp3"
    p "Bắt đầu"
    scene piratebar22 with hpunch
    j "[p]!"

    if Jessie_path:
        show piratebar23 with flash

        j "Hug attack!"

    show piratebar24 with d3
    j "I'm leaving again!"
    j "Rosie, Mary, Stephanie, [a], Julie, Rachel, Sue, Bridgette, Chrysanthemum, Eulalia, Bernadette, Ramatalananininaninonani and I are going cow tipping!"
    show piratebar25 with d3
    e "Who?" (multiple=2)
    m "What the fuck was that name?" (multiple=2)
    e "Wait, you know cow-"
    hide piratebar25 with d3
    j "Of course I know it's illegal! I wouldn't hurt a cow! We're gonna be tipping Miriam instead! She's SUPER big and has MASSIVE tits so she's kind of like a cow!"
    show piratebar26 with d3
    p "Who?"
    hide piratebar26 with d3
    j "Gotta go bye!"
    show piratebar27 with d3
    p "..."
    show piratebar28 with d3
    m "Was that [j] or a tornado?"
    show piratebar29 with d3
    e "How many shots has she had?"
    hide piratebar29 with d3
    m "More than us, time to catch up!"
    show piratebar30 with d3
    m "BARKEEP!"


    scene piratebar31 with fade
    m "I think *hiccup* I've had enough..."
    show piratebar32 with d3
    e "Me too..."
    show piratebar33 with d3
    p "Do you girls wanna go for a quick walk? It might help the drinks settle a little."
    p "Besides, there's probably still lots to see, it's only 11:45pm. I heard that a lot of places close at 3 am during the festival."
    show piratebar34 with d3
    e "I think that's a good idea, don't get me wrong, I'm not drunk yet but the beer they serve here is bloating me like a whale..."
    show piratebar35 with d3
    m "Tell me *hiccup* about it, I can't *hiccup* stop these damn hiccups."
    scene piratebar33 with d3
    p "Hmm, we could go to the haunted house."
    p "I overheard some people while I was walking earlier and apparently it's pretty scary!"
    show piratebar35 with d3
    m "I don't *hiccup* think that'll work on me but it's worth a shot, if nothing else, then it should at least be interesting."
    m "It's pretty close by right?"
    hide piratebar35 with d3
    p "Yeah, just a few minutes of walking."
    show piratebar34 with d3
    e "Let's go now, I need some fresh air."
    stop music fadeout 2.0


label hauntedhouse:
    scene hauntedhouse1 with fade
    play ambient "audio/forestfield.mp3" fadein 1.0
    e "We're nearly there right?"
    show hauntedhouse2 with d3
    p "Yup, it's just around the corner."
    "*Phone Vibrates*"
    hide hauntedhouse2 with d3
    e "Someone texted you?"
    show hauntedhouse2 with d3
    p "Yeah, it's [c] from class."
    show hauntedhouse3 with d3
    m "The girl you hung out with earlier, right? Damn, you sure get around!"
    hide hauntedhouse3 with d3
    c "{i}Hey [p], sorry to bother you, I know I said I had enough of the crowds for today but I want to try getting out of my comfort zone.{/i}"
    c "{i}Do you mind if I come spend a bit of time with you?{/i}"
    p "She's asking if she can come hang out with us, do you mind?"
    hide hauntedhouse2 with d3
    e "I don't know her well, but a friend of yours is a friend of mine!"
    show hauntedhouse3 with d3
    m "What she said."
    show hauntedhouse2 with d3
    p "I'll let her know we're going to the haunted house."
    hide hauntedhouse2 with d3
    m "Hey, I think my hiccups are gone!"
    show hauntedhouse2 with d3
    c "{i}Thanks! I should be there in 5 minutes at most!{/i}"
    if Chloe_path:
        c "{i}I'm looking forward to it ;) {/i}"
    m "..."
    m "*hiccup*"
    show hauntedhouse4 with d3
    m "FUCK!"
    e "*Khúc khích*"

    scene hauntedhouse5 with fade
    stop ambient fadeout 1.0
    play music "audio/songs/horrorSubtleDronePiano.mp3" fadein 2.0
    m "This place is pretty *hiccup* fucking dilapidated, are you sure we didn't just walk into some *hiccup* abandoned sushi restaurant?"
    e "I'm pretty sure this is the place, it's probably just the entrance that's so empty. They probably want to make us uneasy."
    p "[c] should be here soon, we'll be able to go further in soon."
    show hauntedhouse6 with d3
    m "No worries. *hiccup*"
    show hauntedhouse7 with d3
    e "..."

    show hauntedhouse8 with d3
    e "Vulnerability."
    show hauntedhouse9 with hpunch
    m "AHHHH!!!"
    m "What the fuck [e]?!"
    m "Don't just sneak up behind me and say things like that!"
    show hauntedhouse10 with d3
    e "*Giggles* It worked though! Your hiccups are gone."
    show hauntedhouse11 with d3
    m "Oh shit, you're right!"
    m "Thanks I guess."
    show hauntedhouse12 with d3
    e "You're welcome [m]!"
    hide hauntedhouse12 with d3
    m "Why are you so cheerful right now? [j] is the cheerful one."
    show hauntedhouse12 with d3
    e "I'm just happy!"
    show hauntedhouse13 with d3
    hide hauntedhouse12
    e "Hold on, we forgot about [j]!"
    e "Do you think she's alright? We didn't tell her we left the bar!"
    hide hauntedhouse13 with d3
    m "She's probably fine."





    scene hauntedhouse11 with d3
    m "I'll send her a text letting her know where we are in case she wants to find us."
    "*Voices approaching*"
    show hauntedhouse12 with d3
    e "Sounds like some people are about to leave, maybe we can ask them how it was?"
    show hauntedhouse14 with d3
    m "Hold on, I recognize that voice..."
    show hauntedhouse15 with d3
    m "It's the asshole from the store!"
    show hauntedhouse16 with d3
    p "Hide behind me [m], I'm wearing a new costume, he won't recognize me."
    p "I know you wanna fuck him up but now's not the time, I don't want [c] walking in on a fight."
    show hauntedhouse17 with d3
    m "Fine..."
    scene hauntedhouse18 with d3
    "Asshole's friend" "You still haven't told me why your balls are sore though dude. You couldn't even walk straight earlier."
    "Asshole" "Hahah alright man I'll tell you, remember when I told you about the faggy ranger earlier?"
    "Asshole's friend" "Yeah bro?"
    show hauntedhouse19 with d3
    "Asshole" "Well I fucked his girlfriend in the changing rooms. He got pissed so he kicked me in the balls."
    p "(What the fuck is he saying?)"
    "Asshole's friend" "Holy shit that's sick bro, how was it."
    show hauntedhouse20 with d3
    "Asshole" "It was so fucking tight dude, you wouldn't believe it."
    "Asshole" "She was a hot blonde, I think I've seen her around school. I'll point her out to you if I see her."
    show hauntedhouse21 with d3
    m "What the fuck are you saying?! That's not what fucking happened you asshole!"
    m "You never fucked me or anyone else in that store, all you did was harrass my classmate and get kicked in the balls!"
    show hauntedhouse22 with d3
    "Asshole" "Uhh- I-."
    show hauntedhouse23 with d3
    "Asshole's friend" "Whatever dude, we both know the truth. She looks like a fucking slut, there's no way she wouldn't do it."

    p "(The only thing she'd give him is a beating.)"
    show hauntedhouse24 with d3
    e "[m], please ignore them. It's not worth it!"
    show hauntedhouse25
    "Asshole" "What the fuck is that?"

    show hauntedhouse26
    "Asshole's friend" "I knew this place had to have something better in store dude!"
    show hauntedhouse27
    "Asshole" "It looks so realistic, what the fuck is it?"
    show hauntedhouse28
    e "What is that thing?"
    m "It came from outside... Call me crazy but I don't think that's from the haunted house."

    play sound "audio/cellPhone.mp3"
    n "{i} ANSWER URGENT{/i}"
    stop sound

    show hauntedhouse29 with d5
    p "Hey mom? Is ev-"
    play sound "audio/distantExplosion.mp3"
    n "{i}[p]! I don't have time to explain. *Gunshot*{/i}"
    n "{i}Get the girls and get out of Walton NOW!{/i}"
    to "*Voice distant* {i}Everybody get out of here now! [ma] make sure to cover the kids' exit, then head to the ritual site! [n] run to the car! Regular bullets don't work on these!{/i}"
    stop music fadeout 2.0
    n "{i}GO!{/i}"
    play music "audio/songs/boilingPoint.mp3"
    p "Get away from that thing! We need to go now!"
    p "We have to find [j]! She's probably drunk in some field right now, she's in danger!"
    show hauntedhouse30 with d5
    "Asshole" "All that because you saw this thing? What a pussy."
    "Asshole" "It's obviously some kind of robot."
    "Asshole" "You could probably grab it and it wouldn't even re-"
    scene hauntedhouse31 with hpunch
    play sound "audio/monsterGrowl.mp3"
    "Asshole" "AHHHHHH!"
    show hauntedhouse32 with d3
    play sound "audio/tick.mp3"
    p "(STOP!)"
    show hauntedhouse33
    p "(Why isn't time stopping?! I said STOP!)"
    show hauntedhouse34 with d3
    play sound "audio/monsterGrowl2.mp3"
    p "(Hold on, they stopped moving? Are these things immune to my time stop?!)"

    show hauntedhouse35 with dis
    play sound "audio/fleshStab.mp3"
    show hauntedhouse36 with hpunch

    ""
    scene hauntedhouse37 with d5
    cam "[p] start time again!"
    $ camillaRitual = True
    cam "You're only putting more lives in danger if you stop time! The humans can't run!"
    show hauntedhouse38 with d3
    play sound "audio/tick.mp3"
    p "Start!"
    show hauntedhouse39 with d3
    cam "I'm sure you guys have a ton of questions but for now we need to run!"
    show hauntedhouse40 with d3
    p "Wait! We have to find [j] and [n]! [j]'s drunk and playing some game with friends she met at the bar! [n] is in the city!"
    hide hauntedhouse40 with d3
    cam "Someone is heading to their locations right now, they'll send me a signal when she's safe!"
    cam "Let's go!"

label runningAwayFromMonsters:
    scene redsky1 with fade
    cam "We're running out of time!"
    show redsky2
    e "W-w-why is the sky turning red?"
    p "(What about [c]? She can probably handle herself better than [j] right now but still, I need to find her!)"
    show redsky3 with d3
    cam "[am], [p] and 2 of the sisters have been secured, where are you?!"
    am "{i}I'm near, it won't be long!{/i}"

    show redsky4 with hpunch
    c "HELP! SOMEBODY!"

    show redsky5
    p "It's [c], she's in danger!"
    show redsky6
    p "I'm coming!"


    show redsky7 with flash
    play sound "audio/explosionPunch.mp3"
    show redsky8 with vpunch
    p "(That should do it.)"

    show redsky9 with dis
    c "..."

    p "(Oh right, I never told her about my powers... Now's not the time though, I need to get her to safety with [e] and [m] so that I can look for mom next.)"
    p "I'm glad you're ok [c]! I'll explain everything later but for now we have to get you somewhere safe!"
    p "(Wherever that is... I'm just blindly following [cam] at this point.)"
    show redsky10
    c "O-Ok, thank you [p]!"
    show redsky11 with dis
    cam "Let's go! Our ride's almost here!"



    scene jessiewasted1 with fade
    j "(This ground is comfy, maybe I'll just sleep here?)"
    show jessiewasted2 with dis
    j "(Wow, the alcohol is making me think the sky is red. Drinking is crazy.)"
    "Miriam" "Uhmm guys? You see this too right?"
    "Chrysanthemum" "Yeah the sky is red!"
    "Rosie" "Oh shit! I just thought my eyes were bleeding from when Miriam hit me!"
    a "I don't think that's how that works..."
    "Miriam" "What is that thing, is it a dog?"
    "Rosie" "That's a big fucking dog!"
    show jessiewasted3 with d3
    j "Hehe, doggy..."
    hide jessiewasted3 with d3
    a "It looks more like a lizard... I think we should go guys, something doesn't feel right."
    play sound "audio/distantExplosion.mp3"
    "*Gunshots in the distance*"
    "Girls" "EEEK!"
    show jessiewasted3 with d3
    j "Fireworks?"
    hide jessiewasted3 with d3
    "Rosie" "It's charging at us!"
    "Miriam" "There's no way we can outrun it, get behind me! Animals are scared of bigger animals!"
    j "(Miriam is so reliable.)"
    j "(I can't wait to hang out with her tomorrow.)"
    a "[j]'s still on the floor!"
    "Rosie" "I think she's sleeping!"
    a "Seriously? Now? Of all times?!"

    scene jessiewasted4 with hpunch
    a "[j] wake up! Wake up [j]!"
    "Miriam" "I don't think it's gonna stop!"

    scene jessiewasted4 with hpunch
    play sound "audio/monsterGrowl.mp3"
    "Miriam" "AHHHHHH!!" (multiple=2)
    a "JESSIE PLEASE!!" (multiple=2)
    show jessiewasted5 with d3
    j "Look, the cow tipped..."
    "Girls" "*All screaming*"
    scene jessiewasted4 with hpunch
    a "I CAN'T CARRY YOU, I DON'T WANT YOU TO DIE!"
    show jessiewasted3 with d3
    j "Not gonna die, just sleepy..."

    show jessiewasted6
    a "(It's hopeless, It's too late for [j], but I can't just leave her here and run...)"
    show jessiewasted7 with d3
    a "(This isn't how I wanted to die... I'll be seeing you again sooner than you might have hoped, brother...)"
    j "Look, the doggy's sniffing you."
    show jessiewasted8 with d3
    j "Sit..."
    j "Good boy..."
    play sound "audio/swordStab.mp3"
    scene jessiewasted9 with hpunch

    j "... The doggiiiie!"
    show jessiewasted10 with d3
    ha "Is [j] injured?!"
    a "N-no, she's just drunk. H-how do you know her name?"
    j "Hey... I knoow yoouuu...."
    a "Are you..."
    scene black with fade
    j "(Sleeeeeeep)."
    stop music fadeout 2.0


    scene redsky12 with fade
    play ambient "audio/songs/realmOfGabriel.mp3" fadein 2.0
    cam "We've secured another student."
    show redsky13 with d3
    ha "{i}I've just secured [j] and [a]{/i}."
    am "{i}We have limited mounts guys, we can't start bringing along everyone in town.{/i}"
    p "Are they safe?!"
    ha "{i}They're both uninjured, although [j] is completely wasted and was nearly attacked by a soulrender, but it spared them.{/i}"
    p "(I'm glad they got there on time!)"
    p "Are soulrenders what you call these creatures?"
    show redsky14 with d3
    $ soulrendersDiscovered = True
    $ demonsCategoryActivate = True
    cam "Yes."
    hide redsky14 with d3
    am "{i}The beast spared her?{/i}"
    ha "{i}Sort of, [a] has demonic protection. She likely has or had family in the Order of Dagon.{/i}"
    ha "{i}The protection opened the demon's mind to orders. Apparently [j], in her drunken state, thought it was a dog and told it to sit.{/i}"
    show redsky15 with d3
    m "Tất nhiên."
    show redsky16 with d3
    cam "Your rides are here."
    show redsky17 with d3
    e "Are those..?"
    show redsky18 with d3
    m "Oh crap, griffins?!"
    cam "Don't be scared, they're domesticated, like horses."
    m "With everything going on around us, the last thing I'm about to be scared of are a few eagle-lions."

    show redsky19 with d3
    am "Get on quick, all of you!"
    show redsky20 with d3
    e "What if we fall off?!"
    show redsky21 with d3
    am "They're trained to catch you if that happens. No one's fallen off a griffin and died in the last 200 years."
    show redsky22 with d3
    m "You say that like riding a griffin is an everyday thing..."
    show redsky23 with d3
    am "Where I'm from, it is."
    scene redsky24 with d3
    cam "[p], aren't you gonna get on??"
    show redsky25 with d3
    p "I... I can't. I have to go find [n]!"
    p "Get the girls to safety, once everyone is out I'll leave with you."
    hide redsky25 with d3
    cam "We can't, that's not the plan!"
    show redsky26 with d3
    dra "{i}Then we change the plan. I know what I said, but he can easily take down soulrenders.{/i}"
    dra "{i}He may be untrained and dumb, but his abilities could prove useful.{/i}"
    p "Dumb?"
    dra "{i}Yes{/i}."
    dra "{i}You're an idiot with potential.{/i}"
    dra "{i}[cam], go with him to the forest. If we stop the ritual, the demons will be gone.{/i}"
    dra "{i}I'll meet you shortly{/i}."
    show redsky27 with dis
    am "{i}We're leaving now, I'll let you know when we make it.{/i}"
    ha "{i}Same here.{/i}"
    stop ambient fadeout 2.0
    scene black with fade


    show redsky28 with fade
    play music "audio/songs/boilingPoint.mp3"
    n "What the hell were those things!?"
    show redsky29 with d3
    to "Soulrenders, they're a nasty piece of work. This is the first time I've seen so many."
    show redsky30 with d3
    n "You've seen these things before?!"
    show redsky31 with d3
    to "Only once. They're lower demons, usually used to harvest souls for rituals."
    to "You don't know how to fight with a scythe by any chance, do you?"
    show redsky32 with d3
    n "Uhm, no?"
    show redsky33 with d3
    to "Fair enough, take this instead."
    show redsky34
    n "A flamethrower?!"
    to "Soulrenders are tough buggers with only a few weaknesses. Fire, silver, and explosions are the main ones that regular people can use."
    show redsky35
    to "Speaking of, take this too!"
    show redsky36
    n "How do you have all these weapons in your car, and how do you know about these creatures?!"
    show redsky37
    to "I'm not actually from the RCMP."
    hide redsky37
    n "You don't say..."
    show redsky37
    to "My name is [to] Krsnik and [ma] is my brother. We're shamans who save people and hunt things. It's been our family business since the birth of the Krsnik name."
    hide redsky37
    n "Why'd you get me involved in all of this?!"
    show redsky37
    to "We needed you with us. I'll explain once we're out of this clusterfuck."
    hide redsky37
    n "That's not an answer! What are my kids going to do if I get killed out here!?"
    show redsky37
    to "You aren't dying tonight, your son will make sure of that."
    to "That's enough questions, we need to go to the forest!"
    show redsky38
    n "([p]?)"

    scene redforest1 with fade
    to "[ma] is somewhere around here, we need to find him quickly and go disrupt the ritual."
    to "Don't be afraid to use the flamethrower if one of the demons attack you! Even if you start a forest fire, that could be to our advantage."
    show redforest2
    n "I-"
    to "Behind you!"
    play sound "audio/fireBurst.mp3"
    show redforest3 with hpunch


    "Soulrender" "GRRAAAAUUUGGGH"
    show redforest4
    n "Is it..."
    n "Did it work?"
    show redforest5 with d3
    to "That was perfect."
    to "More are likely on their way, we can't let our guards down."
    show redforest6 with d3
    n "..."
    show redforest7 with d3
    n "Do you hear that?"
    show redforest8 with d3
    to "Hear what?"
    scene redforest6 with d3
    "Child" "*Loudly sobbing*"
    show redforest8 with d3
    to "Fuck, it's coming from deeper in, we have to go now!"

    to "The cries of children attracts these demons like moths to a street light!"
    to "If there's any more within earshot, the child will be in danger!"



    scene redforest9 with fade
    "Child" "*Crying*"
    show redforest10 with d3
    n "It's ok now sweetie, it'll be alright."
    n "We'll get you out of here, stay with me ok? What's your name?"
    show redforest11 with d3
    lil "*Shaky voice* Lily."
    show redforest12 with d3
    n "Alright stay with me [lil], I'll make sure you don't get hurt!"
    show redforest13
    to "[n], we're surrounded!"
    to "Get your flamethrower up, we're gonna have to give it all we got!"

    show redforest14 with d3
    n "There's too many!"
    n "Stay behind me [lil]!"
    stop music
    play ambient "<from 50.6>audio/songs/callOfTheNorth.mp3" 
    show redforest15 with hpunch
    p "Mom!"
    show redforest16
    ma "*Grunt*"
    scene redforest17 with dis
    show redforest18 with hpunch
    show redforest19 with flash
    ""
    show redforest20
    n "How?"
    show redforest21 with d3
    p "There's no time, just hop on the griffin and go meet the girls!"
    hide redforest21 with d3
    n "But-"
    show redforest22 with hpunch
    dra "NOW!"
    scene redforest20
    if Natalie_path and n_love > 13:

        n "Thank you, be careful [p]..."
    else:

        n "[p], be careful..."
    show redforest21 with d3
    p "I will."

    scene redforest23 with d3
    ha "{i}We all made it safely back.{/i}"
    dra "Good we've secured the mother, she should be arriving with my griffin soon."

    show redforest24 with dis
    dra "..."
    dra "Haven't seen your kind in a while."
    show redforest25 with d3
    to "Not many Krsnik's are still breathing."
    hide redforest25 with d3
    dra "Hmph, you can come along, just don't get in our way."
    ma "*Grunts*"
    show redforest25 with d3
    to "Don't worry about us, we can handle ourselves."
    show redforest26 with d3
    cam "The coast should be clear for a little bit. We need to tell [p] the plan."
    show redforest27 with d3
    dra "We don't have time for that. [p] all you need to know is that we need to disrupt the ritual."
    dra "The soulrenders are tied to it, so if we disrupt the ritual, they get sent back to the cesspit they crawled out from."
    dra "You will obey my every command. If I say jump, you jump. If I say hit yourself, you hit yourself. Do you understand?"
    p "(I don't like the way he's treating me right now but it really doesn't seem like I have a choice...)"
    p "Alright, I'll do what you say."
    dra "Good, follow me."
    stop ambient fadeout 2.0


    scene redsummon1 with fade
    play music "audio/songs/carolOfTheBells.mp3" fadein 1.0
    da "We've completed the preparations for the summoning, call forth my horsemen!"
    show redsummon2 with d3
    "Cultists" "*Akkadian chanting*"


    show redsummon3 with d3
    da "I feel him!"
    show redsummon4 with d3
    da "Come forth my horseman!"

    show redsummon5
    da "Walk upon this world once more!"
    show redsummon6 with d3
    da "I call out to thee, [kl], the Fallen Saint!"

    show redsummon7 with d3
    kl "So it has begun..."
    show redsummon8 with d3
    kl "Your orders?"
    show redsummon9 with d3
    da "Head into the forest. I sense rats approaching."



    scene midsummon1 with d3
    cam "Draxus, do you feel that?"
    dra "They've gathered enough souls to begin summoning... Klaas is already here."
    dra "Traitorous bastard. I'll hold him off."

    show midsummon2 with d3
    dra "Krsniks, stay with me. Stay back until you see an opening to strike.."
    dra "If at all possible, we must end his pitiful existence."

    show midsummon3 with d3
    dra "[p] and [cam], since you're the quickest here, run as fast as you can when I clash weapons with him."
    dra "Head straight to the ritual site and avoid combat at all costs. You are not prepared for the enemies you will have to face there."
    dra "Go directly to the center of the ritual circle and absorb the energy of the object of power into yourself."
    show midsummon4 with d3
    dra "As soon as the ritual has stopped, use the waystone [cam]."
    dra "I will repeat myself to make sure it is clear, AVOID COMBAT AT ALL COSTS."
    scene midsummon1 with d3
    cam "Understood."
    show midsummon3 with d3
    p "I'll do my best."
    dra "Good. He's almost here, get ready."
    p "(Already?)"
    scene midsummon5 with d3
    ""
    show midsummon6 with flash
    show midsummon7 with d3
    ""
    show midsummon8 with d3
    dra "*Breath in*"
    dra "He's here."
    show midsummon9 with d3
    kl "DRAXUS!"
    show midsummon10 with hpunch
    dra "GO! NOW!"
    stop music fadeout 2.0


    play ambient "audio/songs/summonAllGods.mp3"
    scene redsummon10 with fade
    da "Hmmm, this is interesting... I certainly wasn't expecting YOU to be the one to replace Hades."
    show redsummon11 with d3
    da "A welcome surprise, to be certain."
    show redsummon12 with d3
    da "Come forth, [ce], Lord of the Wilds!"

    da "Stand by and observe, we'll head below to gather your army, but for now, simply observe."
    show redsummon13 with d3
    ce "Understood."


    stop ambient fadeout 2.0 
    play music "audio/songs/theThinLine.mp3" fadein 1.0 
    scene redsummon14 with d3
    da "Who is..?"
    show redsummon15 with d3
    da "*Sigh* I had hoped she died..."
    show redsummon16 with flashb
    da "Very well, come forth [lu]."
    show redsummon17 with d3
    show redsummon18 with d3

    lu "(Finally, I'm back.)"

    show redsummon19 with dis
    lu "Don't think I'm any happier being summoned by a bitch like you."
    show redsummon20 with d3
    da "Just guard the ritual site and keep your mouth shut."
    hide redsummon20 with d3
    lu "Mhmm."

    scene redsummon20 with dis
    da "..."
    da "Can it be?"
    show redsummon21 with d3
    da "Oh yes!"
    da "HAHAHAHA, finally!"
    da "This is what I was hoping for!"
    da "This may take longer than I'd hoped for, but I look forward to seeing YOU again!"
    lu "(Someone's approaching... they're already here?!)"


    scene redsummon22 with flash
    p "(Fuck it's so dark, I can't see it)"

    show redsummon23 with dis
    lu "They're here!"
    da "Kill them [lu]! Don't toy with them too long, I haven't forgotten your bad habits and what they've cost us."
    show redsummon24 with flashp
    p "(What the hell is going on? I can't move a muscle! I can't even speak!)"
    show redsummon25 with d3
    p "([e]?! There's no way, this has to be some kind of spell.)"
    show redsummon26 with d3
    p "(But she looks so real.)"
    show redsummon27 with d3
    lu "(It's me, dummy.)"
    lu "(Your [e] is safe for now, there's no need to panic.)"
    lu "(With the portal in its current state, you can't retrieve the object of power.)"
    lu "(You'll need to access the power of Nike right now, to cause a fracture in it.)"
    lu "(When the object appears, don't absorb its power. You'll need it for something else, trust me.)"
    p "(What-)"
    show redsummon28 with d3
    lu "(Stop, [da] thinks I'm mentally torturing you but she only has so much patience.)"
    lu "(I'll have to draw the power out of you by force. I'm sorry.)"
    scene redsummon29 with dis
    show redsummon30 with dis
    p "(What is she-)"
    show redsummon31 with flashp
    p "(AAAAAUUAUUGH!)"
    p "(It feels like all my cells are trying to separate!)"
    lu "(You've got this [p], just a little more.)"

    scene redsummon32 with flash
    play sound "audio/explosionPunch.mp3"
    p "(AAAAUUAAAAAAGH!)"
    lu "(There it is! Grab it and teleport away! Forget about me, I'll find you!)"
    $ luciMet = True
    show redsummon33 with d3
    p "[cam] get us out!"
    show redsummon34 with d3
    da "What the hell was that power!"
    show redsummon35 with d3
    lu "(Good luck [p], I'm glad I got to see you again.)"
    show redsummon36 with d3
    cam "I'm activating the waystone!"
    scene black with flash





    play music "audio/songs/royalty.mp3"
    scene 4end1 with flash
    cam "[p] we did it!"
    show 4end2 with d3
    cam "I'm glad you weren't hurt."
    show 4end3 with d3
    e "You're safe!"
    show 4end4 with d3
    e "You had me so scared..."
    show 4end5 with d3
    "Young woman" "Is this him?"
    show 4end6 with d3
    "Half-Elf Woman" "Seems to be."
    scene 4end7 with d3
    reyna "My Lord."
    show 4end8 with d3
    reyna "I am [reyna]. The Spear of Agartha."
    show 4end9 with d3
    mari "And I, [mari]. The Eyes of Agartha."
    hide 4end9 with d3
    reyna "We submit ourselves to you."
    reyna "On our honor, we will gladly fulfill any order or demand."
    show 4end9 with d3
    mari "We are an extension of your will. Do with us as you see fit."
    p "Wait, what? Me? Why?"
    show 4end10 with d3
    ha "It's time you discovered the truth of what you are [p]. You aren't just some god like [h] would have you believe."
    show 4end11
    show 4end12 with dis
    ha "Are you ready for a history lesson?"
    show 4end13 with d3
    p "[t]?"



































































    jump update5start
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
