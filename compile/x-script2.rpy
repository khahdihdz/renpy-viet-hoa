label v2_start:
    " "
    scene expression ("vs.webp")
    with fade
    play music "audio/songs/questioning.mp3"
    e "(I don't get it...)"
    e "(Since when does [p] keep secrets from me?)"
    show expression ("vs1.webp")
    with dissolve
    e "(And why is he telling Melanie but not me)"
    show expression ("vs2.webp")
    with dissolve
    e "(I'm supposed to be his best friend but it's almost like he's avoiding me...)"
    show expression ("vs3.webp")

    e "..."
    show expression ("vs4.webp")
    with dissolve
    e "(Hold on, am I jealous that Melanie is spending time with him?)"
    scene expression ("vs5.webp")
    with dissolve
    e "(Nah that can't be... I'm just sad he's not opening up to me)"
    show expression ("vs6.webp")
    with dissolve
    e "(Of course thats it! Jealousy? Pfft)"
    show expression ("vs7.webp")
    with dissolve
    e "(And anyways what kind of powers would he even have?)"
    show expression ("vs8.webp")
    e "(It's not like magic is real!)"
    e "..."
    show expression ("vs9.webp")
    with dissolve
    e "(But why not me..?)"
    scene expression ("black.webp")
    with fade
    " "
    show expression ("book.webp")
    with fade
    p "(When Yggdrasil enters its final days, the Norns will guide the way...)"
    p "..."
    p "(Why can't this author just end this chapter clearly?)"
    p "(What do they mean by the final days? How are the Norns going to guide the way exactly?)"
    p "(I didn't learn much but at least I know a few things.)"
    show expression ("book1.webp")
    with dissolve
    p "(The Norns are 3 women who live at the bottom of Yggdrasil and are the demi-goddesses of destiny.)"
    p "(And something bad is supposed to happen to Yggdrasil apparently?)"
    p "(If they're demi-goddesses of destiny why do they need me?)"

    p "(At least I've only scratched the surface of the book.)"
    p "(Hopefully the rest of the book doesn't just leave me with more questions...)"
    scene expression ("book2.webp")
    with dissolve
    p "(I need to get to bed though, I don't wanna be exhausted for school)"
    show expression ("black.webp")
    with fade
    p "(I just hope I can get some answers soon...)"
    stop music fadeout 2.0
    " "
    play sound "audio/door.mp3"
    e "[p] get up your alarm didn't ring!"
    p "What...?"
    play sound "audio/impact.wav"
    scene expression ("ewaket.webp")
    with flash
    e "EEEEEEK!"
    show expression ("ewake.webp")
    with dissolve
    p "What! What's wrong, what's going on?"
    show expression ("ewake1.webp")
    with dissolve
    e "Nothing... Just take care of that before coming out!"
    play sound "audio/door.mp3"
    show expression ("ewake2.webp")
    with dissolve
    " "
    show expression ("ewake3.webp")
    p "(How did that even get out?)"
    p "(First Jessie, now Emily?)"
    p "(At this rate all of Walton is gonna see my dick...)"

    scene expression ("ewake4.webp")
    with fade
    play music "audio/songs/uptosomething.mp3"
    e "(That thing was huge!)"
    show expression ("ewake5.webp")
    with dissolve
    e "(Well if magic isn't real then I guess I just discovered his superpower...)"
    show expression ("ewake6.webp")
    with dissolve
    e "(But wait...)"
    e "(Does that mean...)"
    e "(Him and Melanie..?)"
    show expression ("ewake7.webp")
    with dissolve
    e "(No way!)"
    stop music fadeout 2.0
    scene expression ("black.webp")
    with fade
    play sound "audio/door.mp3"
    show expression ("morn.webp")
    p "Good morning everyone!"
    play music "audio/songs/summer.mp3" fadein 2.0
    show expression ("morn1.webp")
    n "Good morning sweetie!"
    n "I was just telling Melanie and Jessie about how I decided to try dating again."
    show expression ("morn2.webp")
    with dissolve
    m "I still don't understand why you would wanna do that..."
    show expression ("morn3.webp")
    with dissolve
    j "Come on sis! Mom deserves to find a nice man and be happy!"
    show expression ("morn4.webp")
    with dissolve
    m "Do you really think mom is gonna find a half-decent man?"
    m "Men nowadays are all assholes!"
    p "But-"
    if m_love > 3:
        scene expression ("morn6.webp")
        with dissolve
        m "Except you, you're alright."
        p "That's a relief..."
    else:
        scene expression ("morn5.webp")
        with dissolve
        m "No buts, dickhead."
        p "(What did I do?)"
    show expression ("morn7.webp")
    with dissolve
    j "They're not all assholes..."
    scene expression ("morn1.webp")
    with dissolve
    n "There are plenty of dicks out there, but there are also good men like [p], I'll just have to be careful."
    show expression ("morn2.webp")
    with dissolve
    m "I guess... I mean, you are a good judge of character, just don't bring home a bad guy."
    show expression ("morn3.webp")
    with dissolve
    j "You see? She'll be fine!"
    m "I hope so..."
    menu:
        "Đồng ý với [m]":
            scene expression ("morn8.webp")
            with dissolve
            $ n_love -= 1

            p "I kind of agree with [m], be careful mom, some men can be sneaky."
            show expression ("morn9.webp")
            n "Don't worry, I'm not a kid, I know how to gauge people."
            p "Sorry, I didn't mean it that way."
        "Ở bên [n]":


            scene expression ("morn8.webp")
            with dissolve
            $ n_love += 1

            p "Even if things don't turn out as you'd like, the girls and I will be there for you!"
            p "If Melanie turns out to be right, you won't have lost anything!"
            show expression ("morn10.webp")
            with dissolve
            n "Thank you [p], either way, we'll at least have one man in the house."
            p "Haha thank you."
    show expression ("morn11.webp")
    with dissolve
    p "By the way, where did [e] go?"
    show expression ("morn12.webp")
    with dissolve
    n "She left early, I guess she wanted to get to school early."
    p "(Is she trying to avoid me after what happened this morning?)"
    hide expression ("morn12.webp")
    with dissolve
    p "I'll try to catch up to her then, see you guys later!"
    stop music fadeout 3.0
    play sound "audio/door.mp3"
    scene expression ("cm1.webp")
    with fade
    play ambient "audio/forestfield.mp3" fadein 1.0
    " "
    stop ambient fadeout 1.0
    show expression ("sm.webp")
    with fade
    play music "audio/songs/school.mp3" fadein 2.0

    p "(I should check in our class to see if [e] is there.)"
    show expression ("sm1.webp")
    with dissolve
    p "(Oh hey it's [t]!)"
    show expression ("sm2.webp")
    with dissolve
    menu:
        "Nói chuyện với cô ấy":

            scene expression ("sm3.webp")
            with dissolve
            p "Hey [t]! How are you?"
            show expression ("sm5.webp")
            with dissolve
            t "Not too bad, the start of the year is always stressful but I think I'm handling it well!"
            if c_love > 2:
                show expression ("sm6.webp")
                with dissolve
                t "Oh by the way I talked to Chloe last night to ask her how her return to school was going!"
                show expression ("sm7.webp")
                with dissolve
                t "She talked a bit about you, it's the first time in a while I've seen her with a smile, even if it was a small one."
                $ t_love += 1

                show expression ("sm8.webp")
                with dissolve
                t "So I wanted to thank you, people can be heartless but I'm glad that you're showing her not everyone is like that."
                show expression ("sm9.webp")
                with dissolve
                p "It was nothing, from the few times I've talked to her she seems like a good person."
                p "I know what it's like to feel ostracized by society, if I can, I'd like to bring some hope back into her life like my family did for me."
            else:
                scene expression ("sm10.webp")
                with dissolve
                t "Oh by the way I spoke to [c] last night about her first day back in school."
                $ t_love -= 1

                show expression ("sm11.webp")
                with dissolve
                t "Can you please be a little nicer to her?"
                show expression ("sm12.webp")
                with dissolve
                t "She's a good girl but she really doesn't have it easy around here..."
                hide expression ("sm12.webp")
                with dissolve
                t "You told me you've been through something similar so I hoped you'd understand her situation..."
            show expression ("sm13.webp")
            with dissolve
            t "You never told me what happened though, do you mind if I ask you what happened?"

            menu:
                "Nói hết với cô ấy":
                    $ t_love += 2

                    scene expression ("sm14.webp")
                    with dissolve
                    p "Sure, I don't mind."
                    show expression ("sm15.webp")
                    with dissolve
                    p "So when I was 4, both my parents were killed in a robbery gone wrong."
                    p "Ever since then, every family I went to live with died in a tragedy."
                    show expression ("sm16.webp")
                    with dissolve
                    p "Some of them were freak accidents, others were house fires and one of the families were killed by their baby sitter who had a psychotic break."
                    p "After that, some rumors started to go around that I was cursed and anyone who took me in would die in some kind of tragedy."
                    p "I believed the rumors myself... But that all ended when my current family adopted me."
                    show expression ("sm17.webp")
                    with dissolve
                    p "My new mom Natalie and her daughters were all incredibly nice to me and brought light back into my life!"
                    p "Without them I'd probably be the same as Chloe to be honest."
                    show expression ("sm18.webp")
                    with dissolve
                    t "Wow"
                    t "I knew you had gone through something bad when you said you had past trauma but that was something else..."
                    t "I'm glad you told me though, it must not be easy to tell that story to just anyone."
                    show expression ("sm19.webp")
                    with dissolve
                    p "It's not too bad, anyways I've noticed you seem to like having an active role in your students' lives, so I figured you were probably a nice and trustworthy person."
                    show expression ("sm20.webp")
                    with dissolve
                    t "You flatter me too much, what kind of Vice-Principal would I be if I didn't care about my students?"
                    show expression ("sm21.webp")
                    with dissolve
                    p "Most VP's don't bother doing that, that's what makes you different."
                    hide expression ("sm21.webp")
                    with dissolve
                    t "Well thank you, I'm glad someone appreciates it."
                "Nói ngắn gọn":



                    scene expression ("sm15.webp")
                    with dissolve
                    p "I don't really like to talk about it much..."
                    p "Basically ever since I was 4, everyone in my life kept dying and everyone thought I was cursed."
                    show expression ("sm18.webp")
                    with dissolve
                    t "Oh that's terrible, I'm sorry you had to go through that."
                    show expression ("sm17.webp")
                    with dissolve
                    p "It's alright, it's all in the past now."
            scene expression ("sm8.webp")
            with dissolve
            t "As much as I would like to continue this conversation, I have to get to my morning meeting."
            t "Take care [p], have a nice day!"
            show expression ("sm9.webp")
            with dissolve
            p "Thank you, you too!"
            show expression ("sm22.webp")
            with dissolve
            p "(It was nice talking to her, I should go check on [e] now though...)"
        "Chỉ chào thôi":

            scene expression ("sm3.webp")
            with dissolve
            $ Tamia_path = False
            p "Hi [t]!"
            show expression ("sm4.webp")
            with dissolve
            t "Hey [p], have a nice day!"
            p "You too!"
    scene expression ("sm23.webp")
    p "(So the class should be just around the corner...)"
    show expression ("sm24.webp")
    p "(There it is!)"
    p "(Hopefully [e] is inside!)"
    stop music fadeout 2.0
    show expression ("sm25.webp")
    p "([mf] is already here?)"
    p "(And he's talking to [e]?)"
    mf "*Muffled*... science... do...... I..."
    show expression ("sm26.webp")
    with dissolve
    play music "audio/songs/north.mp3" fadein 2.0
    mf "Oh hi there [p]! I was just getting to know your sister here!"
    show expression ("sm27.webp")
    with dissolve
    mf "I don't know how your mother managed to raise you kids so well alone but she can pat herself on the back!"
    mf "Both of you seem to be quite smart with a good head on your shoulders!"
    scene expression ("sm28.webp")
    with dissolve
    e "Hahah thank you sir"
    show expression ("sm29.webp")
    with dissolve
    p "(How does he know [n] raised us alone? I never told him and it seemed like him and [e] were talking about school.)"
    p "Thank you sir, but how did you know we were raised by a single mom?"
    show expression ("sm30.webp")
    with dissolve
    mf "Oh you know, school files!"
    mf "You're the first new students from out of town so I was curious what kind of people would be joining us."
    p "(Somethings fishy, but I won't be getting any answers if I just start accusing him, I'll let it slide for now...)"
    mf "I gotta go get some things in the office to get ready for class so I'll leave you two for a bit."
    show expression ("sm31.webp")
    with dissolve
    e "Alright see you later [mf]!"
    p "See you later sir!"
    stop music fadeout 2.0
    show expression ("sm32.webp")
    with dissolve
    e "*Sigh of relief*"
    play music "audio/songs/school.mp3" fadein 2.0
    show expression ("sm33.webp")
    with dissolve
    e "He seems nice and all but something bothers me and I can't quite figure out what it is..."
    show expression ("sm34.webp")
    with dissolve
    p "Same here, isn't it kinda strange how he knew about our home situation?"
    hide expression ("sm34.webp")
    with dissolve
    e "Kind of, but I mean it's entirely possible he saw it on our school records, he might just be an odd man."
    show expression ("sm34.webp")
    with dissolve
    p "Yeah I guess..."
    p "..."
    show expression ("sm35.webp")
    with dissolve
    e "..."
    show expression ("sm36.webp")
    with dissolve
    e "About this morning..."
    p "Yeah I was hoping we could talk about that..."
    menu:
        "Bạn xâm phạm quyền riêng tư của tôi":
            $ e_love -= 1
            scene expression ("sm37.webp")
            with dissolve

            p "Why did you just come in like that?"
            show expression ("sm38.webp")
            with dissolve
            e "Gì cơ?"
            hide expression ("sm38.webp")
            with dissolve
            p "You invaded my privacy, you could have at least knocked!"
            show expression ("sm39.webp")
            with dissolve
            e "I'm sorry ok... I didn't think your dick would be hanging out like that."
            show expression ("sm40.webp")
            "Classmate" "Gì cơ?"
            show expression ("sm41.webp")
            p "Gì cơ?"
            e "..."
            show expression ("sm42.webp")
            with dissolve
            e "Forget about it, I'll knock next time..."
            show expression ("sm43.webp")
            with dissolve
            p "Cảm ơn anh."
        "Tôi xin lỗi":

            scene expression ("sm44.webp")
            $ e_love += 1


            with dissolve
            p "I'm sorry you saw that, I should try to be more careful."
            show expression ("sm45.webp")
            with dissolve
            e "Well I appreciate the thought, but I'm the one who went into your room."
            show expression ("sm46.webp")
            with dissolve
            e "Besides, I'm more shocked than grossed out."
            p "(What?)"
            e "I wasn't expecting it to be so big."
            show expression ("sm47.webp")
            with dissolve
            e "I guess you could say it's your secret power hahah."
            scene expression ("sm48.webp")
            with dissolve
            "Classmate" "What's so big?"
            show expression ("sm49.webp")
            with dissolve
            e "Uhh his ass?"
            show expression ("sm50.webp")
            with dissolve
            "Classmate" "Well I saw his ass yesterday, he is kinda thicc I guess."
            show expression ("sm51.webp")
            with dissolve
            p "Thanks?"
            show expression ("sm52.webp")
            with dissolve
            e "Anyways we're all good if that's what you're worried about."
            show expression ("sm53.webp")
            with dissolve
            p "Perfect I just wanted to clear that up."
            p "(What did she mean when she said that's my secret power?)"
        "Không sao":

            scene expression ("sm54.webp")
            with dissolve
            $ e_love += 2

            p "It's alright, I don't really mind that you saw it."
            show expression ("sm55.webp")
            with dissolve
            e "Really? I mean you clearly don't have anything to be ashamed of but I was worried you might be mad."
            show expression ("sm56.webp")
            with dissolve
            p "No it's fine, anyways I know you've never seen one before so it's educational for you!"
            show expression ("sm57.webp")
            with dissolve
            e "Oh would you shut up! If I wanted to learn anything I'd go online!"
            scene expression ("sm58.webp")
            with dissolve
            p "When you've got the real thing right here?"
            show expression ("sm59.webp")
            with dissolve
            e "Umm well yes, I mean it's not like I can touch it anyways..."
            show expression ("sm60.webp")
            with dissolve
            "Classmate" "Touch what?"
            show expression ("sm61.webp")
            with dissolve
            e "Uhh, the sky?"
            hide expression ("sm61.webp")
            with dissolve
            "Classmate" "Technically you're always touching the sky."
            "Classmate" "The sky is just air and you touch air all the time unless you're in space."
            "Classmate" "Where the sky begins and ends is all relative."
            scene expression ("sm62.webp")
            with dissolve
            p "See [e]? You CAN touch it after all."
            show expression ("sm63.webp")
            with dissolve
            e "Ha ha very funny."
    scene expression ("sm64.webp")
    with dissolve
    " "
    show expression ("sm65.webp")
    with dissolve
    mf "Simon, spit that gum out before I have another aneurysm please."
    show expression ("sm66.webp")
    with dissolve
    "Simon" "Ok sir."
    stop music
    " "
    " "
    play sound "audio/impact.wav"
    show expression ("sm67.webp")
    with flash

    mf "WHY IS IT STILL IN YOUR GODDAMN MOUTH!"
    e "*Sighs*"


    play music "audio/songs/school.mp3" fadein 2.0
    scene expression ("lunch.webp")
    with fade
    mf "Alright have a good lunch everyone!"
    show expression ("lunch1.webp")
    with fade
    e "Let's go meet up with [j]! She told me yesterday that she wanted to introduce her new friend [a] to us!"
    show expression ("lunch2.webp")
    with dissolve
    p "Oh that's right! She'll probably be in the cafeteria then I guess?"
    show expression ("lunch3.webp")
    with dissolve
    e "Yeah we should head there."
    show expression ("lunch4.webp")
    with dissolve
    m "Hey guys are you heading to the cafeteria?"
    show expression ("lunch5.webp")
    with dissolve
    p "Yeah we're gonna meet [j]'s new friend."
    show expression ("lunch6.webp")
    with dissolve
    e "You coming?"
    show expression ("lunch7.webp")
    with dissolve
    m "Sure, she'll probably be coming around the house once in a while so I might as well get to know her."
    scene expression ("lunch8.webp")
    with dissolve
    e "Great!"
    e "How did your classes go this morning?"
    show expression ("lunch9.webp")
    m "Could have been better."
    m "Some guy tried to hit on me today."
    show expression ("lunch10.webp")
    with dissolve
    $ melanieBeatDownStory = True
    e "Oh no, did you send a guy to the hospital already? We just moved here!"
    hide expression ("lunch10.webp")
    with dissolve
    m "You know I hate when they think they're worth my time."
    m "But no, I held back, I don't want trouble on my second day here."
    show expression ("lunch10.webp")
    with dissolve
    e "Thank god..."
    stop music fadeout 3.0
    play ambient "audio/caf.ogg"
    scene expression ("lunch11.webp")
    with fade
    e "Hey Jessie! Mind if we join you?"
    show expression ("lunch12.webp")
    with dissolve
    j "Sure come! Sit!"
    show expression ("lunch13.webp")
    with dissolve
    e "Ooooo I like your top!"
    show expression ("lunch14.webp")
    with dissolve
    $ ariaMet = True
    a "Oh thank you! You too!"
    $ a_love = 0
    menu:
        "Tự giới thiệu":
            scene expression ("lunch15.webp")
            with dissolve
            $ a_love += 1


            p "Hey, you must be [a], I'm [p], nice to meet you!"
            show expression ("lunch16.webp")
            with dissolve
            a "So you're the famous [p] that [j]'s always talking about!"
            show expression ("lunch17.webp")
            with dissolve
            j "Not all the time..."
        "Chờ được giới thiệu":



            scene expression ("lunch18.webp")
            with dissolve
            j "Yay you guys are finally meeting!"
            j "This is [p]!"
            show expression ("lunch16.webp")
            with dissolve
            a "Ahh the famous [p] you're always talking about."
            j "Uhhh"
    scene expression ("lunch19.webp")
    with dissolve
    j "This is Emily."
    show expression ("lunch20.webp")
    with dissolve
    j "and she's Melanie."
    show expression ("lunch21.webp")
    with dissolve
    a "It's nice to meet you all!"
    $ amet = True
    show expression ("lunch13.webp")
    with dissolve
    e "It's nice to meet you too."
    show expression ("lunch18.webp")
    with dissolve
    j "I was just talking to [a] about maybe having her come over for supper what do you guys think?"

    menu:
        "Ừ đó là ý hay":
            scene expression ("lunch22.webp")
            with dissolve
            $ a_love += 1

            p "Sure, I think that's a great idea! We can get to know [a] better and it'll be fun!"
            $ j_love += 1

            show expression ("lunch23.webp")


            " "
            show expression ("lunch24.webp")
            e "I think it's a good idea too!"
            scene expression ("lunch25.webp")
            with dissolve
            m "I don't see why she shouldn't come."
            show expression ("lunch21.webp")
            with dissolve
            a "Thank you everyone, I'll be coming over tonight then!"
            show expression ("lunch16.webp")
            with dissolve
            p "Wait [j] did you tell mom yet?"
            show expression ("lunch18.webp")
            with dissolve
            j "Don't worry, I asked her and she thinks it's a great idea!"
        "Chúng tôi bận":

            p "(How am I ever gonna find the time to research the three Norns if she comes over?)"
            $ a_love -= 1
            scene expression ("lunch26.webp")
            with dissolve

            p "I don't know, we're a little busy and I don't think mom would be okay with it."
            $ j_love -= 1
            show expression ("lunch27.webp")

            j "What? We're not busy? I spoke to my mom this morning and she said it would be alright."
            scene expression ("lunch24.webp")
            e "She should come!"
            show expression ("lunch25.webp")
            with dissolve
            m "I agree."
            show expression ("lunch14.webp")
            with dissolve
            a "Thanks guys! I'm coming!"
    scene expression ("lunch25.webp")
    with dissolve
    m "What are you guys planning to do tonight?"
    show expression ("lunch20.webp")
    with dissolve
    j "We're probably gonna play some games but other than that I was thinking I might bring her to the beach!"
    show expression ("lunch14.webp")
    with dissolve
    a "I usually go to the main beach, the one [j] told me her and [p] went to seems really cool though!"
    a "I hadn't heard of it before but I googled it and apparently it's called Poseidon's cove."
    a "I don't know why no one goes there."
    if Jessie_path:
        p "(Wait she told her about when we went to the beach?)"
        p "(I really hope she didn't go into too much detail...)"
    scene expression ("lunch26.webp")
    with dissolve
    j "And [p] could come be our guide so we don't get lost!"
    p "I guess that could be fun."
    show expression ("lunch29.webp")
    with dissolve
    t "Hi everyone!"
    if t_love>4:
        show expression ("lunch30.webp")
        with dissolve
        t "Hi [p]."
    hide expression ("lunch30.webp")
    with dissolve
    t "I was wondering if I could borrow [a] for a minute."
    t "I need to speak with her, it's important."
    show expression ("lunch31.webp")
    with dissolve
    a "Uhh sure I guess."
    scene expression ("lunch32.webp")
    with dissolve
    a "I'll be right back."
    show expression ("lunch33.webp")
    with dissolve
    j "No worries, we'll be waiting here!"
    hide expression ("lunch 33.webp")
    with dissolve
    a "Perfect!"
    scene expression ("lunch34.webp")
    with dissolve
    p "(I wonder why she needs to speak with her, it looks pretty serious.)"
    show expression ("lunch35.webp")
    with dissolve
    e "That was strange..."
    show expression ("lunch37.webp")
    with dissolve
    m "It's probably nothing, I wouldn't worry too much."
    show expression ("lunch36.webp")
    with dissolve
    j "She's a good student, I doubt she's in trouble, we'll just have to wait and see."
    e "I guess..."
    show expression ("lunch38.webp")
    with dissolve
    p "While we wait can you elaborate on what happened in class to the guy who tried hitting on you [m]?"
    scene expression ("lunch39.webp")
    with dissolve
    j "Did she send a guy to the hospital again?"
    show expression ("lunch40.webp")
    with dissolve
    m "Hahah no don't worry!"
    show expression ("lunch41.webp")
    with dissolve
    m "At least not yet..."
    " "
    scene expression ("lunch42.webp")
    with fade
    e "So you didn't send him to the hospital, just the school therapist... that's not much better."
    show expression ("lunch43.webp")
    with dissolve
    m "Not my fault he's a pussy..."

    show expression ("lunch45.webp")
    j "Oh I just got a text from mom!"
    stop music fadeout 3.0
    scene expression ("lunch44.webp")
    with dissolve
    j "She told me to let you guys know she won't be home tonight, she got called in to work early because they have an emergency..."
    show expression ("lunch46.webp")
    m "An emergency?"
    hide expression ("lunch46.webp")
    j "Apparently the town's only crime scene investigator was killed last night!"
    p "That's terrible..."
    show expression ("lunch47.webp")
    e "Isn't that the guy mom was moving here to help?"
    hide expression ("lunch47.webp")
    j "Yeah... I guess she doesn't really have a choice to start early, she's the only CSI left in Walton now..."
    p "(I hope she'll be alright...)"
    show expression ("lunch46.webp")
    m "At least this'll distract her from that silly idea of hers..."
    scene expression ("lunch48.webp")
    j "What? Dating?"
    show expression ("lunch49.webp")
    e "Wait since when does mom want to date?"
    show expression ("lunch50.webp")
    with dissolve
    m "Oh right you weren't there this morning."
    scene expression ("lunch51.webp")
    with dissolve
    t "Hey guys I'm sorry to interrupt."
    show expression ("lunch52.webp")
    with dissolve
    j "It's ok!"
    show expression ("lunch53.webp")
    with dissolve
    t "Thank you, [a] is going home right now, but she told me I could tell you guys the reason why. She feels bad just leaving you suddenly..."
    scene expression ("lunch54.webp")
    with dissolve
    e "Is she ok?"
    show expression ("lunch55.webp")
    with dissolve
    play music "audio/songs/nostalgic_sad.mp3" fadein 2.0
    $ ariaBrotherDead = True
    t "[a] is ok, but her older brother John was killed last night...The body was just identified..."
    j "Oh no..."
    hide expression ("lunch55.webp")
    with dissolve
    e "A second person was killed last night?"
    p "(Could her brother have been the CSI..?)"
    show expression ("lunch55.webp")
    with dissolve
    t "Someone else died?"
    hide expression ("lunch55.webp")
    with dissolve
    m "Our mother just texted us that the local CSI was murdered last night."
    show expression ("lunch55.webp")
    with dissolve
    t "Ohhhh I see... [a]'s older brother was the CSI..."
    show expression ("lunch52.webp")
    with dissolve
    j "That's terrible..."
    show expression ("lunch51.webp")
    with dissolve
    t "I have to go handle some stuff, please try to help [a], keep her mind off things if you can."
    menu:
        "Bạn có thể tin tưởng chúng tôi!":
            $ t_love += 1
            scene expression ("lunch56.webp")
            with dissolve

            p "You can count on us, we'll do what we can to help!"
            t "Cảm ơn [p]"
        "Giữ im lặng":
            scene expression ("lunch52.webp")
            with dissolve
            j "We'll do what we can [t]!"
            show expression ("lunch53.webp")
            with dissolve
            t "Thank you [j]"
    show expression ("lunch48.webp")
    j "I'll try to call [a], we should invite her tonight and have a sleepover, it'll help change her thoughts!"
    show expression ("lunch57.webp")
    e "That's a great idea [j]!"
    show expression ("lunch58.webp")
    with dissolve
    m "You're too sweet."
    scene expression ("lunch59.webp")
    j "I'll go call her right now."
    show expression ("lunch60.webp")
    with dissolve
    stop music fadeout 3.0
    " "
    show expression ("lunch61.webp")
    m "And I have to go get changed, I have a gym class at the school pool today."
    show expression ("lunch62.webp")
    with dissolve
    p "Lucky! we haven't had one yet."
    show expression ("lunch63.webp")
    with dissolve
    play music "audio/songs/uptosomething.mp3" fadein 2.0
    m "Mhmm, you just want to see [e] in a swimsuit."
    menu:
        "Thú nhận":
            $ e_love += 1
            scene expression ("lunch64.webp")
            with dissolve

            p "Guilty as charged."
            show expression ("lunch65.webp")
            e "Gì-"
        "Phủ nhận":

            $ e_love -= 1
            scene expression ("lunch64.webp")
            with dissolve

            p "What? Of course not!"
            show expression ("lunch66.webp")
            with dissolve
            m "Don't play innocent."

            m "And you!"

    show expression ("lunch67.webp")
    with dissolve
    m "Don't play dumb, have you seen yourself? Of course he wants to see you!"
    m "I personally don't get why you're so opposed to it but whatever..."
    scene expression ("lunch68.webp")
    with dissolve
    e "I'm not opposed to it, it's just not right..."
    show expression ("lunch67.webp")
    with dissolve
    m "Says who?"
    stop music fadeout 3.0
    e "..."
    scene expression ("lunch69.webp")
    play music "audio/songs/introvert.mp3" fadein 2.0
    e "Well of course you think it's ok! I know you two have been fooling around..."
    p "(What is she talking about?)"
    show expression ("lunch70.webp")
    with dissolve
    m "What are you trying to say?"
    hide expression ("lunch70.webp")
    with dissolve
    e "I overheard you two when you came back from the \"library\"."
    e "You were talking about [p] having a power, I didn't know what you guys meant at first but when I saw his dick by accident this morning I finally understood."
    show expression ("lunch70.webp")
    with dissolve
    m "You saw his what?"
    m "And for your information I've never seen his dick in my life!"
    m "..."
    show expression ("lunch71.webp")
    with dissolve
    m "Was it big?"
    show expression ("lunch72.webp")
    with dissolve
    e "It was huge!"
    scene expression ("lunch73.webp")
    with dissolve
    p "Hellooo, I'm right here."
    show expression ("lunch74.webp")
    with dissolve
    e "So you guys haven't... you know..."
    show expression ("lunch75.webp")
    with dissolve
    m "No? We haven't."
    show expression ("lunch76.webp")
    with dissolve
    e "But then what did you mean by powers?"
    p "(She's onto us, what do we even tell her...I can't just say \"haha yeah I have powers and we saw three naked demi-goddesses\".)"
    m "..."
    show expression ("lunch77.webp")
    with dissolve
    m "Ok ok you caught us..."

    p "(What is she saying! I really hope she has a plan!)"
    scene expression ("lunch78.webp")
    with dissolve
    e "I knew it..."
    e "Why though?"
    show expression ("lunch79.webp")
    with dissolve
    m "Come on, you know how hard it is to find a good guy, and you know us girls have our needs."
    m "What's so wrong with having them met by [p]."
    p "(God I wish... But hold on, she might be doing me a favour, let's see where this goes...)"
    hide expression ("lunch79.webp")
    with dissolve
    e "I guess..."
    show expression ("lunch80.webp")
    with dissolve
    e "But why didn't you tell me?"
    e "That's what hurts the most about this, do you really think I'm so close-minded that I wouldn't understand?"
    p "(She understands? [m] you angel!)"
    p "(I swear, if [e] ends up fucking me one day because of this, I will owe you my life)"
    e "You used to tell me everything..."
    show expression ("lunch81.webp")
    with dissolve
    p "I'm sorry uhh, I was just scared to tell you..."
    hide expression ("lunch81.webp")
    with dissolve
    e "Please just tell me next time, I understand why you guys do it, it's hard to trust people nowadays."
    show expression ("lunch81.webp")
    with dissolve
    p "I will, I'll be more honest with you from now on..."
    hide expression ("lunch81.webp")
    with dissolve
    e "I'll meet you back in class, I'll let you two talk for a bit."
    show expression ("lunch81.webp")
    with dissolve
    stop music fadeout 2.0
    p "Alright I'll see you later!"
    scene expression ("lunch82.webp")
    with dissolve
    p "..."
    show expression ("lunch83.webp")
    with dissolve
    p "That was a risky move."
    show expression ("lunch84.webp")
    with dissolve
    m "Definitely but it was worth it."
    show expression ("lunch85.webp")
    with dissolve
    m "We can't tell her the truth right now and you have yet to tell me what your powers are."
    m "Besides, what are we supposed to tell her about her eye? That the source of all her childhood bullying comes from some demi-goddesses and they use it to watch us?"
    show expression ("lunch86.webp")
    with dissolve
    p "We don't know if that's why she has that though."
    hide expression ("lunch86.webp")
    with dissolve
    m "We don't, but we can't take the risk of just telling her like that..."
    $ emilyEyeChange = True
    m "I don't know if you noticed but her eye stopped being blue for a while, something is going on with her."
    show expression ("lunch86.webp")
    with dissolve
    p "Wait did it?"
    hide expression ("lunch86.webp")
    with dissolve
    m "Yep."
    m "Besides, I know you've always had your eye on her."
    show expression ("lunch86.webp")
    with dissolve
    p "Gì cơ?"
    hide expression ("lunch86.webp")
    with dissolve
    m "I'm your big sister after all, I can read you like an open book."
    m "After this talk she'll see you differently, don't fuck it up because I just gave you the chance you've always wanted."
    m "You know how little sisters get about what their big sisters have."
    show expression ("lunch86.webp")
    with dissolve
    p "I-"
    p "Cảm ơn anh..."
    show expression ("lunch87.webp")
    with dissolve
    hide expression ("lunch86.webp")
    m "No problem little bro."
    if m_love > 4:
        show expression ("lunch89.webp")
        with dissolve
        m "And since she already thinks we're fooling around..."
        show expression ("lunch90.webp")
        with dissolve
        m "Why should I hold back anymore."
        p "How did I ever get lucky enough to have you in my life."
        m "Well get ready to see them a whole lot more now."
        p "(This week is incredible!)"

    m "I gotta go get changed now for real though."
    scene expression ("lunch86.webp")
    with dissolve
    p "Alright see you later."
    show expression ("lunch88.webp")
    with dissolve
    p "(So much for giving mom a break, she's already right back into the thick of it...)"
    p "(And is [e] really gonna see me differently now?)"
    p "(I mean, making her think [m] is sleeping with me will definitely make her look at me differently but I don't know if it'll have all that much effect...)"
    p "(Hold on, all the girls in [m]'s class are changing into swimsuits right now.)"
    p "..."

    menu:
        "Dừng thời gian và đi xem":
            p "(Fuck it, who's gonna stop me.)"
            p "(I'm still not used to having my powers, I keep forgetting I can basically do what I want when I want.)"
            p "(But if I have this power, then I might as well use it!)"
            stop ambient fadeout 1.0
            jump Pool_Changing
        "Đừng làm":
            stop ambient fadeout 1.0
            p "(It's not worth it, I'll just go to class)"

label End_day2:
    scene expression ("black.webp")
    with fade
    play sound "audio/school_bell.wav"
    " "
    play music "audio/songs/school.mp3"
    show expression ("class12.webp")
    with fade
    mf "Have a nice day everyone!"
    show expression ("emilyac.webp")
    with fade
    p "Hey [e]! So do you still want to go out and see the town?"
    show expression ("emilyac1.webp")
    with dissolve
    e "No, I don't think this is the best time. [a]'s brother was recently killed and I don't feel too safe wandering around..."
    e "I also don't want mom to worry about us so she can focus on work."
    scene expression ("emilyac2.webp")
    with dissolve
    p "I get it don't worry, let's just go take it easy at home then, someone's gotta make dinner since mom is out!"
    p "And it clearly won't be [j] or [m]."
    show expression ("emilyac3.webp")
    with dissolve
    e "You neither, unless you wanna burn down the house!"
    show expression ("emilyac4.webp")
    with dissolve
    p "I'm not that bad!"
    show expression ("emilyac5.webp")
    with dissolve
    e "No but if [a] comes it'll probably help her to have a good meal, which I will make for her."
    hide expression ("emilyac5.webp")
    with dissolve
    p "Alright alright you've got a point, lets head back then."
    show expression ("emilyac5.webp")
    with dissolve
    e "One step ahead of you!"
    stop music fadeout 2.0
    scene expression ("black.webp")
    with fade
    " "
    play music "audio/songs/chill_indie.mp3" fadein 2.0
    show expression ("emilyac6.webp")
    with fade
    e "Hey [m]!"
    show expression ("emilyac7.webp")
    with dissolve
    m "What's up?"
    show expression ("emilyac8.webp")
    with dissolve
    e "Did you hear back from [j]?"
    hide expression ("emilyac8.webp")
    with dissolve
    m "Yeah I crossed her on my way out of school, she said she was going to [a]'s house to go get her."
    show expression ("emilyac8.webp")
    with dissolve
    e "So she's coming after all?"
    hide expression ("emilyac8.webp")
    with dissolve
    m "I think so."
    show expression ("emilyac8.webp")
    with dissolve
    e "I'll start making dinner then, that way she won't have to wait too long to eat!"
    hide expression ("emilyac8.webp")
    with dissolve
    m "I'll leave that to you, she's already had to suffer enough with what happened to her brother, she doesn't need to suffer through my cooking."
    show expression ("emilyac8.webp")
    with dissolve
    e "Cảm ơn anh."
    show expression ("emilyac9.webp")
    with dissolve
    m "No problem, I'm gonna go study, you should come help me [p]."
    p "(What does she mean help her study?)"
    show expression ("emilyac10.webp")
    with dissolve
    e "Is that code for fucking..?"
    p "(Ohhh, she probably just wants to see what we can find out about the Norns.)"
    scene expression ("emilyac7.webp")
    with dissolve
    m "Yup, are we that obvious?"
    show expression ("emilyac8.webp")
    with dissolve
    e "Just go do your thing..."
    show expression ("emilyac9.webp")
    with dissolve
    m "Thanks, come on [p]."
    p "Oh, uh, ok."
    play sound "audio/door.mp3"
    scene expression ("emilyac11.webp")
    with fade
    p "Sooo... Is this for work or pleasure?"
    show expression ("emilyac12.webp")
    with dissolve
    m "Work you dimwit, we're still not any closer to figuring out what's going on."
    hide expression ("emilyac12.webp")
    with dissolve
    p "Fair enough..."
    show expression ("emilyac12.webp")
    with dissolve
    m "I took your book while you still weren't here, I'll read over the chapters you already read to see if you missed anything."
    m "You just google stuff or something before [a] and [j] arrive."
    hide expression ("emilyac12.webp")
    with dissolve
    p "Fine..."
    play sound "audio/cellphone_click.ogg"
    scene expression ("emilyac13.webp")
    with fade
    "*Clicks cellphone shut*"
    p "Well the internet is kinda useless, all I'm finding are strange fanfictions of norse mythology."
    show expression ("emilyac14.webp")
    p "You wouldn't believe what I found... In one of them they put a-"
    show expression ("emilyac15.webp")
    with dissolve
    m "The Norns put a carrot up Odin's ass in an asgardian orgy?"
    hide expression ("emilyac15.webp")
    with dissolve
    p "You saw that?"
    show expression ("emilyac15.webp")
    with dissolve
    m "I saw them all, people on the internet are weird..."
    m "I liked the one where they shapeshifted into female world serpents to suck off Jormungandr and prevent Ragnarok."
    hide expression ("emilyac15.webp")
    with dissolve
    p "Where the hell did you see that?"
    show expression ("emilyac16.webp")
    with dissolve
    m "I don't know, I went a little too deep into Wattpad when I saw how much content there was about them."
    m "Which is a mistake I haven't made since I was 14 trying to find good Twilight erotic fan fiction."
    hide expression ("emilyac16.webp")
    with dissolve
    p "I'm not even gonna ask what else you found..."
    show expression ("emilyac15.webp")
    with dissolve
    m "Good idea."
    hide expression ("emilyac15.webp")
    with dissolve
    p "I'm guessing that site influenced your exhibitionism kink..."
    show expression ("emilyac16.webp")
    with dissolve
    m "Bingo."
    e "[m]! [p]! [j] and [a] are here!"
    hide expression ("emilyac16.webp")
    with dissolve
    p "Let's go see how [a] is doing."
    show expression ("emilyac15.webp")
    with dissolve
    m "Go ahead I'll meet you there soon."
    hide expression ("emilyac15.webp")
    with dissolve
    stop music fadeout 2.0
    p "Ok just be quick because dinner is probably almost ready."
    play sound "audio/door.mp3"
    play music "audio/songs/nostalgic_sad.mp3" fadein 2.0
    scene expression ("aa.webp")
    with fade
    e "Did you eat yet? I made dinner in case you hadn't had the time with everything going on."
    show expression ("aa1.webp")
    with dissolve
    a "I only had a few snacks but I'm not too hungry..."
    show expression ("aa4.webp")
    with dissolve
    j "Thank you [e]."
    show expression ("aa2.webp")
    with dissolve
    p "Hey [a], I hope you're doing alright."
    show expression ("aa3.webp")
    with dissolve
    a "Could be better."
    show expression ("aa5.webp")
    with dissolve
    j "You're handling it pretty well all things considered..."
    j "I know you're probably not too hungry right now because emotions can mess with your stomach, but it'll do you some good to at least eat a bit!"
    scene expression ("aa1.webp")
    with dissolve
    a "You're right... Thank you for dinner by the way."
    show expression ("aa.webp")
    with dissolve
    e "No problem, I understand how it must feel."
    e "I was younger than you when our father died so I don't remember as much but I do remember how painful it was."
    e "We'll do whatever we can to help you through this, just count on us!"
    show expression ("aa5.webp")
    with dissolve
    j "[e]'s right! Whatever you need we'll be there to help! I'm sure mom and [m] will agree."
    a "..."
    show expression ("aa6.webp")
    with dissolve
    a "Thank you guys, I'm really glad I met you before this all happened."
    a "I don't have anyone else I can rely on like this..."
    show expression ("aa7.webp")
    with dissolve
    e "I'm sure your parents will be there for you even though they're going through the same thing!"
    hide expression ("aa7.webp")
    with dissolve
    a "Not really, we're not really close..."
    a "My brother was my best friend and the only person I can truly call family."
    a "Well could..."
    show expression ("aa7.webp")
    with dissolve
    e "I'm sorry I didn't know..."
    hide expression ("aa7.webp")
    with dissolve
    a "Don't worry, I appreciate what you guys are doing for me."
    menu:
        "Chúng ta nên ăn":
            scene expression ("aa8.webp")
            with dissolve
            p "We should eat before it gets cold!"
            show expression ("aa10.webp")
            with dissolve
            m "Yeah, I'm starving."
            e "Ahhh [m] finally makes it!"
            m "Sorry I took a while, I hope we can help you feel a little better tonight [a]."
            show expression ("aa11.webp")
            with dissolve
            a "Thank you, you guys are already helping."
            a "We should probably eat though, it looks like [e] put in a lot of effort for this meal."
            show expression ("aa12.webp")
            with dissolve
            e "I hope it's good!"
            j "Your meals are always good, don't worry!"
        "Trấn an cô ấy":
            scene expression ("aa8.webp")
            with dissolve
            $ a_love += 1

            p "Like [e] and [j] said, if there's anything we can do for you, just let us know."
            show expression ("aa9.webp")
            with dissolve
            a "Thank you I will."
            show expression ("aa7.webp")
            with dissolve
            e "On that note let's go eat!"
            show expression ("aa10.webp")
            with dissolve
            m "Thank god, I'm starving!"
            e "You're finally here...I put in a lot of work, let's not let it get cold!"
            stop music fadeout 3.0

label Natalie_work1:

    $ dan = "Daniel"
    show expression ("black.webp")
    with fade
    play ambient "audio/office.mp3"
    "At the police station."
    scene expression ("nw.webp")
    with fade
    " "
    show expression ("nw1.webp")
    with dissolve
    "Police Chief" "Hi you must be [n]!"
    show expression ("nw2.webp")
    "Police Chief" "We spoke briefly on the phone before you came here, it's nice to meet you!"
    show expression ("nw3.webp")
    n "Oh yes! You must be Daniel! It's nice to meet you too!"
    show expression ("nw4.webp")
    with dissolve
    dan "I just wish you could have started working here under better conditions, I'm sorry about that."
    hide expression ("nw4.webp")
    with dissolve
    n "Yeah... John seemed like a nice guy from what I've heard about him."
    show expression ("nw4.webp")
    with dissolve
    dan "He really was..."
    dan "At least you seem to be fitting in pretty well."
    dan "Before you came in this morning, everyone was worried what kind of person was going to replace him."
    dan "Everyone seems to like you so far so that's really good! We value having a good work environment here, the job is stressful enough as is."
    n "I'm glad to hear that."
    hide expression ("nw4.webp")
    with dissolve
    n "Everyone has been kind to me, I'm happy you guys hired me!"
    show expression ("nw4.webp")
    with dissolve
    dan "No problem! You're highly qualified, when we heard you were back on the job market after some budget cuts in the Oakbrooke precinct, we jumped at the opportunity!"
    hide expression ("nw4.webp")
    with dissolve
    n "Well thank you still! I have 4 kids to take care of, it would have been rough if I hadn't found a good job so quickly."
    show expression ("nw4.webp")
    with dissolve
    dan "I have a few kids myself, I can understand that feeling."
    dan "Anyways I came here to check on how the investigation is going on your end!"
    dan "Our detectives seem to think it was a robbery that degenerated into a physical altercation and then murder..."
    dan "Does that hold up on your end?"
    show expression ("nw5.webp")
    with dissolve
    n "I went down to the morgue in the station earlier to get a closer look at the corpse and I found some anomalies."
    show expression ("nw6.webp")
    with dissolve
    dan "How so?"
    scene expression ("nw7.webp")
    n "If I had relied on only the pictures that the detectives supplied me I'd have come to the same conclusion as them."
    n "But when I took a closer look at the body, I noticed some obvious things that were left out of the report."
    show expression ("nw8.webp")
    with dissolve
    dan "I'm listening."
    show expression ("nw9.webp")
    with dissolve
    n "7 of John's fingers were broken and all of his fingernails were missing."
    show expression ("nw10.webp")
    with dissolve
    dan "And this was left out of the report?"
    hide expression ("nw10.webp")
    with dissolve
    n "It was"
    n "Now I'm sure you already know, but during fights you don't usually break so many fingers. Of course you can break them if you punch wrong but 7 of them?"
    n "Even if he managed to break all 7 of them through the fight, that doesn't explain the missing fingernails."
    n "Another detail I noticed is that the bruising on his knuckles don't seem to have been caused by the fight."
    show expression ("nw10.webp")
    with dissolve
    dan "What do you mean?"
    scene expression ("nw11.webp")
    n "From a quick analysis we can see that the bruises on the knuckles are yellow which indicates the bruise is at least 24 hours old."
    show expression ("nw12.webp")
    with dissolve
    n "This can maybe be excused if we say he bruises easily, but I looked at his medical records and John doesn't have any health issues that would lead to faster bruising."
    n "This would mean that the bruises occured before the alleged fight and are not a result of the fight."
    hide expression ("nw12.webp")
    with dissolve
    n "The fact there is no additional bruising on his knuckles means that at the very least, he didn't throw any punches last night."
    n "But then how did his knuckles end up bruised, and how did his fingers break?"
    show expression ("nw12.webp")
    with dissolve
    n "Who was he fighting before last night happened? Could they have come back to kill him and covered it up?"
    show expression ("nw7.webp")
    n "I don't think this was a robbery gone wrong, something else happened."
    n "And now the last question I have, how did no one hear the gunshot in the neighbourhood?"
    n "The bullet was clearly the cause of death but we have absolutely no witnesses who heard a gun last night, and based on the analysis I did of the bullet, that type of gun can't be equipped with a silencer."
    n "Although even with a silencer I'd expect somebody to have heard it..."
    show expression ("nw8.webp")
    with dissolve
    dan "..."
    dan "You're a damn good CSI, I'm glad I hired you."
    show expression ("nw13.webp")
    dan "I'll take a look at all this information."
    dan "I'll also be personally investingating what happened with our detectives."
    dan "Whether it was intentional or negligence on their part, this is unacceptable."
    dan "Thank you for bringing this to my attention, you're already proving to be worth well more than your salary, keep up the good work."

    scene expression ("nw14.webp")
    n "Thank you sir, but I'm simply doing my job. I'll keep doing my best and hopefully I can help you get to the bottom of this!"
    dan "Thank you, you can go home when you finish everything you feel is necessary for tonight."
    show expression ("nw15.webp")
    with dissolve
    n "Thank you sir, I'll probably stick around a while longer, there's a few other things I need to check while I'm here."
    hide expression ("nw15.webp")
    with dissolve
    dan "Alright, good luck with your investigation."
    stop ambient fadeout 2.0
    scene expression ("nw16.webp")
    with fade
    play sound "audio/deep_boom.mp3"
    " "
    show expression ("nw17.webp")

    Man "Harpo... We've got a problem."

label Dinner_done:


    if Jessie_path:
        scene expression ("dd.webp")
        with fade
        "Back home."
        p "(Emily's cooking is always amazing.)"
        p "(She's definitely wife material, the man who marries her will never have an empty stomach!)"
        p "(God I'm jealous already.)"
        play sound "audio/door.mp3"
        play music "audio/songs/romantic.mp3" fadein 2.0
        show expression ("dd1.webp")
        with dissolve
        j "Hey [p]! [a] and I decided to go down to the beach like we talked about earlier!"
        j "Wanna come?"
        menu:
            "Chắc chắn rồi":
                show expression ("dd2.webp")
                with dissolve
                p "Sure that could be fun!"
                hide expression ("dd2.webp")
                with dissolve
                j "Yay thank you!"
                j "I love going to the beach with you."
                j "Get your stuff quick and get ready!"
                show expression ("dd2.webp")
                p "Alright I'm on my way."
                jump Aria_Jessie_Beach
            "Không":

                $ Aria_path = False
                $ j_love -= 1

                show expression ("dd2.webp")
                with dissolve
                p "I can't tonight I have to get some stuff done."
                show expression ("dd3.webp")
                with dissolve
                j "Awww come on, [a]'s brother just died!"
                show expression ("dd4.webp")
                with dissolve
                p "Sorry but I can't."
                hide expression ("dd4.webp")
                with dissolve
                j "Well you're mean..."
                j "I guess we'll go alone."
            "Cảm ơn nhưng tôi xin từ chối":


                $ Aria_path = False
                show expression ("dd2.webp")
                with dissolve
                p "Thanks for offering but I can't tonight, I have some things I need to get done."
                show expression ("dd3.webp")
                with dissolve
                j "Aww alright I'll just go alone with [a]."
    else:

        scene expression ("dd5.webp")
        with fade
        j "That was really good!"
        a "Yes thank you [e]."
        show expression ("dd6.webp")
        with dissolve
        e "No problem!"
        e "What are you guys gonna do now?"
        show expression ("dd7.webp")
        j "[a] and I are gonna go to the beach."
        show expression ("dd8.webp")
        m "Have fun you two."
        hide expression ("dd8.webp")
        j "We will!"
        show expression ("dd9.webp")
        m "Well, [p] and I need to get back to studying."
        show expression ("dd10.webp")
        with dissolve
        e "Again? Seriously?"
        hide expression ("dd10.webp")
        with dissolve
        m "Yup sorry sis."
        m "Meet me in my room [p]."
        p "Alright."

label Melanie_Study_Start:
    stop music fadeout 2.0
    play sound "audio/door.mp3"
    show expression ("black.webp")
    with fade
    "Back home."
    scene expression ("Melstud.webp")
    with fade
    play music "audio/songs/melanie.mp3" fadein 2.0
    m "Here to study?"
    show expression ("melstud1.webp")
    with dissolve
    p "Yup, if we want to get anywhere we're gonna have to do research everyday."
    hide expression ("melstud1.webp")
    with dissolve
    m "I'm glad you're taking this seriously."
    m "Well let's get started."
    show expression ("melstud2.webp")
    with fade
    p "(There's still no useful information...)"
    p "(Is reading the book even worth it at this point?)"

    if Melanie_Fondle:
        jump Melanie_Cunnilingus_ask

    scene expression ("melstud3.webp")
    " "
    show expression ("melstud4.webp")
    with dissolve
    m "This is taking forever, we won't get anywhere at this rate..."
    m "It's taking too much time..."
    show expression ("melstud5.webp")
    with dissolve
    p "Yeah..."
    p "Wait, time! That's it!"
    show expression ("melstud6.webp")
    with dissolve
    m "Gì cơ?"
    show expression ("melstud7.webp")
    with dissolve
    p "It's time I tell you what my power is."
    show expression ("melstud8.webp")
    with dissolve
    m "You're ready?"
    show expression ("melstud9.webp")
    with dissolve
    p "Yes."
    hide expression ("melstud9.webp")
    with dissolve
    m "Well go on, what is it?"
    show expression ("melstud9.webp")
    with dissolve
    p "I can stop time."
    scene expression ("melstud10.webp")
    with dissolve
    m "For real?"
    show expression ("melstud9.webp")
    with dissolve
    p "Yep."
    show expression ("melstud9.webp")
    with dissolve
    m "I guess that explains how you saved [e]."
    hide expression ("melstud9.webp")
    with dissolve
    p "That's when I discovered I had the power."
    show expression ("melstud9.webp")
    with dissolve
    m "So you had never done something like that before?"
    hide expression ("melstud9.webp")
    with dissolve
    p "Not to my knowledge."
    m "..."
    show expression ("melstud9.webp")
    with dissolve
    m "Can you keep time flowing for other people when you stop it?"
    p "(That's an interesting idea but I don't know if it would work.)"
    hide expression ("melstud9.webp")
    with dissolve
    p "I've never tried it but it could work if I try."
    show expression ("melstud9.webp")
    with dissolve
    m "Give it a shot!"
    show expression ("melstud11.webp")
    play sound "audio/tick.mp3"
    p "Stop."
    show expression ("melstud12.webp")
    with dissolve
    p "(How do I even do this... Would it work if I think of time starting for her?)"
    p "(Here goes nothing.)"
    play sound "audio/tick.mp3"
    p "On."
    show expression ("melstud13.webp")
    with dissolve
    m "Did it work?"
    hide expression ("melstud13.webp")
    with dissolve
    p "I don't know how but yes."
    show expression ("melstud13.webp")
    with dissolve
    m "This is pretty cool!"
    hide expression ("melstud13.webp")
    with dissolve
    p "Now get back to reading, let's get this over with!"
    stop music fadeout 2.0

label Book_Timestop:
    stop music fadeout 2.0
    " "
    play music "audio/songs/dramatic_epic.mp3" fadein 2.0
    m "What's happening with the book?"
    scene expression ("jade.webp")
    with fade
    p "Gì cơ?"
    show expression ("jade1.webp")
    with flash
    m "Back away from it we don't know what'll happen!"
    scene expression ("jade2.webp")
    with flash

    p "Oh crap!"
    play sound "audio/magic_surge.mp3"
    stop music
    play music "audio/songs/norn.mp3"
    scene nornsumm with flash

    u "Breathe..."
    v "Rise..."
    s "Ascend..."
    scene expression ("jade3.webp")
    with flash


    s "It's nice to finally be able to speak again"
    p "(Why is this place so familiar...)"
    s "I guess you've found the book at last."
    show expression ("jade4.webp")
    with dissolve
    $ objectOfPowerLearned = True
    s "What you currently have is an object of power."
    s "Only you can absorb the power they contain."
    s "Others can only wield a portion of their power."
    s "That's only if they have the strength to do so, and unlike you, the power does not stay within them eternally."
    s "I've summoned you here through the energy pouring from the book."
    $ jadeBookExplained = True
    s "The book was created using the remains of a Jade Book, hence why it contains the godly energy it has."
    show expression ("jade5.webp")
    with dissolve
    p "(Why can't I speak?)"
    hide expression ("jade5.webp")
    with dissolve
    s "Don't try talking, it's futile for now."
    s "These objects of power are the key to awakening your true strength."
    s "Find them, activate your powers near them and their power will be yours."
    s "Each object will give you a new power, this one increases your physical abilities beyond what is attainable by mere mortals."
    show expression ("jade6.webp")
    with dissolve
    s "Destiny will guide you to them, trust in us."

    scene expression ("jade7.webp")
    with flash
    m "[p]! [p]! Are you ok!"
    show expression ("jade8.webp")
    with dissolve
    p "What's going on?"
    hide expression ("jade8.webp")
    with dissolve
    m "You tell me!"
    m "Some sort of magic energy surrounded you and you just fainted!"
    p "(Oh right I saw [s]...)"
    show expression ("jade8.webp")
    with dissolve
    p "I saw one of them..."
    show expression ("jade9.webp")
    with dissolve
    m "The Norns?"
    show expression ("jade10.webp")
    with dissolve
    p "Yes, [s] to be specific."
    show expression ("jade11.webp")
    with dissolve
    m "Did you get some answers? What happened?"
    hide expression ("jade11.webp")
    with dissolve
    p "A bit I guess, but now I have even more questions..."
    show expression ("jade11.webp")
    with dissolve
    m "Tell me everything!"
    scene expression ("black.webp")
    with fade
    stop music fadeout 5.0
    "*Explaining everything to [m]*"
    show expression ("jade12.webp")
    with fade
    m "So objects of power..."
    m "A Jade Book though?"
    m "Isn't that a Daoist artifact, not norse?"
    show expression ("jade13.webp")
    with dissolve
    p "It is, something doesn't make sense here..."
    p "Strangely enough, I could hear her clearly this time but I still couldn't speak..."
    hide expression ("jade13.webp")
    with dissolve
    m "We've been looking purely into norse mythology so far... What if we need to look into all mythologies?"
    show expression ("jade13.webp")
    with dissolve
    p "That would explain why a Jade Book existed, even if it was remade, maybe as a disguise?"
    p "If all mythologies have a piece of the truth, how do we know what was man made or fact?"
    hide expression ("jade13.webp")
    with dissolve
    m "More importantly how do we find the objects of power?"
    show expression ("jade13.webp")
    with dissolve
    p "[s] said destiny would guide me so I'm guessing we'll come across some, like what happened with the book."
    hide expression ("jade13.webp")
    with dissolve
    m "Ok but how come you can harness their energy? What's so special about you?"
    show expression ("jade13.webp")
    with dissolve
    p "I have no idea..."
    m "..."
    hide expression ("jade13.webp")
    with dissolve
    m "You mentioned that she said your physical abilities are enhanced now, we should test that right away to see what's going on."
    show expression ("jade13.webp")
    with dissolve
    p "I don't know, I don't feel any different."
    hide expression ("jade13.webp")
    with dissolve
    m "That doesn't matter right now, let's go outside and see what you can do."
    show expression ("jade13.webp")
    with dissolve
    p "We might as well."
    play sound "audio/door.mp3"

    scene expression ("jade14.webp")
    with fade
    play music "audio/songs/epic.mp3" fadein 4.0
    p "So what should I start wi-"
    show expression ("jade15.webp")
    with dissolve
    play sound "audio/punch.mp3"


    show expression ("jade16.webp")
    with flash

    p "What did you do that for?"
    p "(And why doesn't it hurt?)"
    m "Chết tiệt!"
    show expression ("jade17.webp")
    with dissolve
    p "Are you ok?"
    m "Of course not! I feel like I just punched a brick wall!"
    p "You didn't have to punch me!"
    hide expression ("jade17.webp")
    with dissolve
    m "I know but it looked like a fun way to test your new abilities..."
    m "At least now we know you're practically invulnerable to normal people's attacks..."
    show expression ("jade18.webp")
    with dissolve
    m "Try running or something to see if you're faster!"
    show expression ("jade19.webp")
    with dissolve
    p "Em chắc là em ổn chứ?"
    show expression ("jade20.webp")
    with dissolve
    m "Yes just go!"
    hide expression ("jade20.webp")
    with dissolve
    p "Ok I guess..."

    scene expression ("jade21.webp")
    with dissolve
    " "
    show expression ("jade22.webp")
    with dissolve
    p "(I'm actually pretty fast!)"
    show expression ("jade23.webp")
    with dissolve
    p "(Probably around 100km/h I'm guessing?)"
    show expression ("jade24.webp")
    with dissolve
    " "
    show expression ("jade25.webp")
    with dissolve
    p "(This is awesome! I can save so much money on gas and cars in the future.)"
    show expression ("jade26.webp")
    with dissolve
    " "
    show expression ("jade27.webp")
    with dissolve
    m "Thật phi thường!"
    scene expression ("jade28.webp")
    with dissolve
    m "Are you winded at all?"
    show expression ("jade29.webp")
    with dissolve
    p "Not really."
    hide expression ("jade29.webp")
    with dissolve
    m "Wow! We need to find more objects of power, you're becoming ridiculously powerful!"
    show expression ("jade30.webp")
    m "Try lifting that police car over there!"
    scene expression ("jade28.webp")
    p "I'm pretty sure if they come back I could get in trouble for that..."
    show expression ("jade31.webp")
    with dissolve
    m "Time is still stopped dumbass."
    show expression ("jade32.webp")
    with dissolve
    p "Oh... true."
    scene expression ("jade33.webp")
    with fade
    " "
    show expression ("jade34.webp")
    with fade

    m "Why am I not even surprised anymore..."
    p "Holy shit look at me!"
    show expression ("jade35.webp")
    with fade
    m "You do realize we won't be able to hide this from the family much longer..."
    show expression ("jade36.webp")
    m "At this rate you'll accidentally do something incredible in front of them."
    show expression ("jade37.webp")
    with dissolve
    p "Yeah... I kind of feel bad hiding this from them."
    p "How are we gonna explain this though?"
    hide expression ("jade37.webp")
    with dissolve
    m "I don't know... I'll figure something out..."
    m "We should get some rest though, we don't know if what just happened will have any repercussions on your body."
    p "(I hadn't thought of that, hopefully it'll be alright.)"
    show expression ("jade37.webp")
    with dissolve
    p "You're right, I need some time to process all this..."
    hide expression ("jade37.webp")
    with dissolve
    m "Let's go back inside, and don't forget to turn time back on."
    show expression ("jade37.webp")
    with dissolve
    p "Oh right!"
    show expression ("jade38.webp")
    play sound "audio/tick.mp3"
    p "On."
    scene expression ("jade36.webp")
    with dissolve
    m "That's better, now go get some rest."
    show expression ("stalker.webp")
    with fade
    "..."
    show expression ("black.webp")
    with fade
    stop music fadeout 3.0

    scene expression ("anig.webp")
    with fade
    p "(I can't sleep...)"
    p "(I think someone is up, I'll go check it out.)"
    show expression ("anig1.webp")
    with fade

    play music "audio/songs/nostalgic_sad.mp3" fadein 4.0
    p "(Oh it's [a].)"
    show expression ("anig2.webp")
    p "Hey [a] how are you feeling?"
    show expression ("anig3.webp")
    with dissolve
    a "Not great... I couldn't sleep so I came to watch some tv, I hope I didn't wake you?"
    hide expression ("anig3.webp")
    with dissolve
    p "No don't worry I couldn't sleep either..."
    show expression ("anig3.webp")
    with dissolve
    a "Are you ok?"
    hide expression ("anig3.webp")
    with dissolve
    p "Don't worry about me."
    show expression ("anig3.webp")
    with dissolve
    if a_love > 6 and Aria_path:

        a "Well... wanna join me?"
        menu:
            "Tôi rất muốn":
                $ a_love += 1

                hide expression ("anig3.webp")
                with dissolve
                p "Sure I'd love to, it might help me get back to sleep better after."
                show expression ("anig3.webp")
                with dissolve
                a "Come over then."
                jump Watching_tvaria
            "Tôi không thể":

                $ a_love -= 1

                hide expression ("anig3.webp")
                with dissolve
                p "Sorry but I can't, I have a big day at school tomorrow."
                show expression ("anig3.webp")
                with dissolve
                a "Oh alright... Goodnight [p]."
                hide expression ("anig3.webp")
                with dissolve
                p "Chúc ngủ ngon [a]."
                jump Back_to_bed

    a "I'm gonna try to sleep now, goodnight [p]."
    hide expression ("anig3.webp")
    with dissolve
    p "Chúc ngủ ngon [a]."
    stop music fadeout 5.0

label Back_to_bed:
    play sound "audio/door.mp3"
    scene expression ("anig.webp")
    with fade
    p "(Hopefully now I can sleep.)"

    if not Aria_path:
        p "(I hope [a] feels better soon.)"
        p "(I have other things to handle though, apparently I'm super human now?)"
        p "(I could already stop time but this is getting crazy...)"
        jump Beginning_day3
    p "(That was incredible though!)"
    p "(She was so tight I could barely hold back from cumming too soon!)"
    p "(Hopefully I get to do that again soon!)"

label Beginning_day3:
    scene expression ("black.webp")
    with fade
    play music "audio/songs/school.mp3" fadein 2.0
    "In class the next day."
    show expression ("chloepw.webp")
    with fade
    mf "...This brings us to the first take-home project! I need you guys to get in teams of 2 for it."
    show expression ("chloep.webp")
    with dissolve
    p "(Perfect! I'll finally be able to talk to Chloe more!)"
    mf "I'll hand out the sheets and explain the project when you guys are ready, just figure out who you'll be working with first then get back to your seats."
    show expression ("chloep1.webp")
    e "We're still on for getting into teams with different people?"
    show expression ("chloep2.webp")
    with dissolve
    p "Yes."
    hide expression ("chloep2.webp")
    with dissolve
    e "Alright let's find some teammates then!"
    p "(I doubt anyone went to [c] so she's pretty much guaranteed to be free.)"
    scene expression ("chloep3.webp")
    with fade
    p "Hey have you found a partner yet?"
    show expression ("chloep4.webp")
    with dissolve
    c "No I usually do these alone..."
    show expression ("chloep5.webp")
    with dissolve
    p "Alright we can be together then!"
    show expression ("chloep6.webp")
    with dissolve
    c "Are you sure?"
    hide expression ("chloep6.webp")
    with dissolve
    p "Yes why not?"
    show expression ("chloep6.webp")
    with dissolve
    c "Alright then."
    hide expression ("chloep6.webp")
    with dissolve
    p "Where and when do you want to work on it?"
    show expression ("chloep6.webp")
    with dissolve
    c "We can go to my apartment I guess."
    c "It'll be quiet there and we can actually focus."
    hide expression ("chloep6.webp")
    with dissolve
    p "You live alone in an apartment?"
    show expression ("chloep6.webp")
    with dissolve
    c "Yeah...That's why I got the job in the library, bills won't pay themselves."
    hide expression ("chloep6.webp")
    with dissolve
    p "(So I guess her dad really isn't in her life... She couldn't have killed him could she..?)"
    show expression ("chloep7.webp")
    with dissolve
    c "..."
    show expression ("chloep8.webp")
    with dissolve
    c "Don't worry I won't kill you."
    hide expression ("chloep8.webp")
    with dissolve
    p "I wasn't worried about that, I was mainly wondering how you manage to make it work, you know, school and work."
    p "(I should try to stay away from the rumours for now.)"
    p "(I don't want to make her feel worse about herself...)"
    show expression ("chloep9.webp")
    with dissolve
    c "It's not too bad actually, I can get a lot of my homework done during work."
    c "You saw it yourself, it's pretty dead in there most of the time..."
    c "Anyways, I'd like to get started on it as soon as we can, can you meet me at my place tomorrow?"
    show expression ("chloep10.webp")
    with dissolve
    p "Sure! Where do you live?"
    hide expression ("chloep10.webp")
    with dissolve
    c "The address is 176 Maban street, apartment 3 meet me there at 16:00."
    show expression ("chloep10.webp")
    with dissolve

    p "Will do! See you then!"
    hide expression ("chloep10.webp")
    with dissolve
    c "See ya."
    stop music fadeout 3.0
    scene expression ("black.webp")
    with fade
    play sound "audio/school_bell.wav"
    "Back home."
    scene expression ("nask.webp")
    with fade
    play music "audio/songs/summer.mp3" fadein 2.0
    p "Oh hey [n]! I didn't see you yesterday or this morning! You're off work now?"
    show expression ("nask1.webp")
    with dissolve
    n "Yes, the investigation wasn't as simple as we would have liked so I worked overtime and slept at work."
    show expression ("nask2.webp")
    with dissolve
    p "Did your bosses make you stay?"
    show expression ("nask3.webp")
    with dissolve
    n "No, he told me I could leave but I had to stay, I just had too many things I needed to check."
    n "My back is killing me now from sleeping at my desk."
    hide expression ("nask3.webp")
    with dissolve
    p "I know you take your job seriously and all but you need to take care of yourself a bit."
    show expression ("nask3.webp")
    with dissolve
    n "I know but something about this case is different... It doesn't help that it's the only other CSI so I'm kind of worried I might be at risk..."
    n "And when [j] texted me that it was her friend [a]'s brother, I had to look into it even harder."
    n "My plans to date are up in flames for now, I won't have the time to meet anyone new now..."
    menu:
        "Đưa cô ấy đi chơi":
            $ n_love += 2

            scene expression ("nask4.webp")
            with dissolve
            p "You deserve to at least have a good night to relax!"
            p "You might not be able to date but I can at least take you out!"
            show expression ("nask5.webp")
            with dissolve
            n "You don't need to do that..."
            hide expression ("nask5.webp")
            with dissolve
            p "No but you deserve it."
            n "..."
            show expression ("nask5.webp")
            with dissolve
            n "Cảm ơn anh..."
            hide expression ("nask5.webp")
            with dissolve
            p "How about tomorrow night?"
            p "I have a project to work on but I should be free afterwards."
            show expression ("nask5.webp")
            with dissolve
            n "Tomorrow night works for me!"
            n "Unless more bodies are mysteriously discovered again..."
            hide expression ("nask5.webp")
            with dissolve
            p "Let's hope not then!"
        "Xin lỗi":
            $ Natalie_path = False
            hide expression ("nask3.webp")
            with dissolve
            p "Sorry about that"
            show expression ("nask3.webp")
            with dissolve
            n "It's ok, I'll deal with it for now."
    n "I have to get supper ready for you and the girls now."
    show expression ("nask6.webp")
    with dissolve
    p "Alright I'll go do some homework."
    show expression ("nask7.webp")
    with dissolve
    n "Good luck sweetie!"
    hide expression ("nask7.webp")
    with dissolve
    stop music fadeout 4.0
    p "Thanks mom!"

    scene expression ("black.webp")
    with fade
    "That night, in a local strip club."
    play music "audio/songs/feelings.mp3"
    show expression ("strip.webp")
    with fade
    " "
    show expression ("strip1.webp")
    Man "I still don't understand what we're doing here."
    Man "Don't we have better things to be doing?"
    Man "Like dealing with that nosy CSI?"
    show expression ("strip2.webp")
    with dissolve
    h "Everyone needs some downtime Jake."
    h "Even gods."
    h "Enjoy the peace you have right now."
    h "It won't last much longer..."
    show expression ("strip3.webp")
    with dissolve
    "Jake" "If you say so..."
    show expression ("strip4.webp")
    with dissolve
    "Jake" "Are you really sure he has that core thing or whatever?"
    show expression ("strip5.webp")
    with dissolve
    "Jake" "He just looks like some useless guy."
    show expression ("strip6.webp")
    with dissolve
    h "Don't talk about that here, but yes, although I wouldn't expect you to understand."
    h "Get yourself a dance, blow off some steam."
    "Jake" "Fine..."
    scene expression ("strip7.webp")
    myst "Hey there."
    myst "You look tense, want me to..."
    show expression ("strip8.webp")
    with dissolve
    myst "Help you relax?"
    show expression ("strip9.webp")
    with dissolve
    "Jake" "Uh- I-"
    show expression ("strip10.webp")
    h "He's not good with women as you can see."
    h "Go easy on him."
    scene expression ("strip8.webp")
    myst "Oh?"
    myst "I think he needs the full service then."
    myst "You're in need of a confidence boost."
    myst "Come with me, I know a spot."
    show expression ("strip9.webp")
    with dissolve
    "Jake" "Uh- Ok ma'am."
    show expression ("strip11.webp")
    with dissolve
    myst "Ma'am? I'm probably younger than you but fine I guess."
    show expression ("strip12.webp")
    with fade
    " "
    show expression ("strip13.webp")

    h "..."

    stop music fadeout 3.0
    play ambient "audio/songs/feelings_outside.ogg"
    scene expression ("slice.webp")
    with fade
    " "
    show expression ("slice1.webp")
    with dissolve
    " "
    show expression ("slice2.webp")
    with dissolve
    " "
    show expression ("slice3.webp")
    with dissolve

    "Jake" "So uhhh, what are we doing exactly."
    show expression ("slice4.webp")
    with dissolve
    myst "I'm checking to make sure we won't be jumped by a hobo."
    show expression ("slice5.webp")
    with dissolve
    myst "Just relax and it'll be over before you know it..."
    scene expression ("slice6.webp")
    " "
    show expression ("slice7.webp")
    with dissolve


    " "
    show expression ("slice8.webp")
    "Jake" "Are we gonna-"
    play music "audio/songs/feelings_cut.mp3"
    stop ambient
    scene expression ("slice9.webp")
    with flash
    play sound "audio/blood.wav"

    " "
    show expression ("slice10.webp")
    with flash
    " "
    show expression ("slice11.webp")
    with flash
    myst "Hmph..."
    show expression ("slice12.webp")
    with dissolve




    "Mysterious woman" "Of course you chose this place as your cover."
    "Mysterious woman" "Are you done playing around? We need to talk."
    show expression ("slice13.webp")
    with dissolve
    myst "Harpo is here."
    myst "I heard them mention the core... Is [p] really in Walton?"
    hide expression ("slice13.webp")
    with dissolve
    "Mysterious woman" "He is"
    "Mysterious woman" "Although with the time disturbances, I doubt I really had to confirm it for you."
    myst "..."
    "Mysterious woman" "I checked his place out last night... I think he just absorbed his first object of power."
    show expression ("slice13.webp")
    with dissolve
    myst "It's too soon..."
    myst "I needed more time."
    hide expression ("slice13.webp")
    with dissolve
    "Mysterious woman" "You need to get to him."
    "Mysterious woman" "At least become part of his life again."
    "Mysterious woman" "If we don't act quick they'll do to him what they did to us."
    myst "..."
    show expression ("slice13.webp")
    with dissolve
    myst "[h] has been reckless since Ishtar died."
    myst "But I can't deny he's been efficient."
    hide expression ("slice13.webp")
    with dissolve
    "Mysterious woman" "He hasn't had much of a choice, the Elder Ones, or what's left of them, are relying on him."
    "Mysterious woman" "Dagon's also amassed new followers, it's only a matter of time before another great shift happens."
    "Mysterious woman" "[p] will be in the center of it all."
    show expression ("slice13.webp")
    with dissolve
    myst "I would have preferred to wait a bit but it seems I have no choice..."
    myst "What is he going to think though..."
    myst "In his head I'm supposed to be dead..."
    hide expression ("slice13.webp")
    with dissolve
    "Mysterious woman" "Just go see him again, we need him on our side as soon as possible."
    show expression ("slice13.webp")
    with dissolve
    myst "Fine..."
    hide expression ("slice13.webp")
    with dissolve
    "Mysterious woman" "I'll make this mess vanish... You just do your thing."
    scene expression ("slice14.webp")
    " "
    show expression ("slice15.webp")
    with dissolve

    " "
    show expression ("slice16.webp")
    myst "(What is [p] going to think...)"
    show expression ("slice17.webp")
    with dissolve
    myst "(Will he even care?)"
    stop music fadeout 3.0
    " "

    scene expression ("black.webp")
    with fade
    "In class the next day."
    show expression ("2end.webp")
    with fade
    mf "And when the persians attacked Egypt, they used the Egyptian cat laws against them by strapping cats to their shields so that no Egyptian would dare attack the Persians."
    mf "As you might have guessed, the Persians won that-"
    show expression ("2end1.webp")
    with dissolve
    play sound "audio/bingbong.wav"
    "*Intercom buzzes*"
    play music "audio/songs/royalty_instru.mp3" fadein 2.0
    t "Hello [mf]? Could you send [p] down to the school entrance? We have an important visitor for him."
    show expression ("2end2.webp")
    with dissolve
    mf "Yes no problem [t]!"
    show expression ("2end3.webp")
    with dissolve
    mf "If [t] deemed it important I guess I can't argue against her decision, go see what's going on."
    show expression ("2end4.webp")
    with dissolve
    p "Uhh ok."
    p "(Visitor? I don't know anyone in town and I doubt [n] would come like this...)"
    play sound "audio/door.mp3"
    scene expression ("2end5.webp")
    with fade
    t "Hey [p]! Sorry to disturb you in class but someone came here to see you!"
    t "I don't usually allow this but she told me about... Well her relation to you and well..."
    t "See for yourself."
    p "(What's going on?)"
    show expression ("2end6.webp")
    " "
    show expression ("2end7.webp")
    p "(Who is this girl? Have I met her before?)"
    show expression ("2end8.webp")
    who "Hey [p], it's been a while."
    show expression ("2end9.webp")
    with dissolve
    p "Who-"
    p "(Wait a minute... It can't be...Those eyes...)"
    p "Camilla?!"
    $ camillaMet = True
    play sound "audio/deep_boom.mp3"
    jump Flashback_One
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
