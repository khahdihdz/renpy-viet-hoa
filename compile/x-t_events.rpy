label Tamia_school_meeting:
    play music "audio/songs/madFor.mp3"
    scene tmeet1 with fade
    p "(This is the office I'm pretty sure...)"
    show tmeet2 with d5
    t "You remembered where it was, good job!"
    show tmeet3 with d5
    p "Oh god you scared me!"
    show tmeet4 with d5
    t "I do that a lot *giggles*"
    t "I'll lead the way, you just have to note down any changes that are agreed upon and major points of discussion."
    t "There's no need to be nervous just because everyone in the room can expell you in a moments notice!"
    show tmeet5 with d5
    p "That's reassuring..."
    play sound "audio/door.mp3"
    scene TamWalk with fade
    t "I'm back with a note-taker!"
    p "(Jeez this place is fancy!)"
    p "(Is this where all the school's funding ends up?)"
    p "(Is he?)"
    scene tmeet7 with d5
    t "[p], meet the principal, [pr]."
    p "(Why is he dressed like that?)"
    show tmeet8 with d5
    pr "Welcome young man."
    show tmeet9 with d5
    p "Hello sir."
    show tmeet10 with d5
    t "And she is [mh], overseer of the general education department."
    show tmeet11 with d5
    t "She's not much of a talker."
    p "Hello ma'am."
    mh "..."
    p "You weren't kidding..."
    p "(How much hairspray did she put in her hair?)"
    scene tmeet12 with d5
    t "Yup... She never talks, so she can't negotiate her salary. That's the main reason [pr] keeps her around."
    show tmeet13 with d5
    pr "Don't start patronizing me already [t]!"
    show tmeet14 with d5
    t "*Sighs*, I had something I wanted to talk about but first, what did you call this meeting for [pr]..."
    show tmeet15 with d5
    pr "The Teachers break room is getting awfully boring, I need funding to start a petting zoo in there."
    p "(He's kidding right?)"
    hide tmeet15 with d5
    t "You're still going on about that ridiculous idea?!"
    show tmeet16 with d5
    pr "What are you calling ridiculous?! You're the one who wanted to start a girls basketball team!"
    pr "Have you ever seen girls play basketball? It's a goddamn joke!"
    pr "My idea is much more practical!"
    p "(What's going on? The meeting just started and they're already at eachothers throats?"
    show tmeet17 with d5
    t "How in the world is a petting zoo more practical than a girls basketball team?!"
    hide tmeet17 with d5
    pr "If we have 2 chickens and a goat, I can make myself a fresh omelette every morning!"
    show tmeet17 with d5
    t "Does students happiness and joy not matter to you at all?"
    scene tmeet18 with flash
    play sound "audio/impact.wav"
    pr "NOT IF THEY'RE GODDAMN GIRLS."
    p "(Who hurt him?)"
    show tmeet19 with d5
    pr "*Clears throat*"
    show tmeet20 with d5
    pr "What I meant to say is, we all know girls are terrible basketball players."
    show tmeet21 with d5
    mh "*Soft moan*"
    hide tmeet21 with d5
    pr "See, [mh] agrees. Why should we encourage them to suck at something and then give them false praise just to make them feel good?"
    show tmeet22 with d5
    t "Does it matter if they don't become all-stars? If playing together as a team makes them happy, why not let them enjoy it?"
    hide tmeet22 with d5
    pr "Joy that is unearned is as valuable as a castle made of shit."
    pr "It looks nice but it's shit."
    show tmeet23 with d5
    pr "Write that down son."
    p "(How profound.)"
    scene tmeet22 with d5
    t "*Sighs* I didn't come here to negotiate for the basketball team again."
    t "We need a new pool cleaner."
    show tmeet24 with d5
    pr "What happened to Jerry?"
    show tmeet25 with d5
    t "I had to get rid of him after I caught him COOKING METH IN THE SCIENCE LABS!"
    show tmeet26 with d5
    pr "Pish posh, that's nothing, why would you get rid of him?"
    show tmeet27 with d5
    t "We can't have these types of people around the students [pr]! You need to stop hiring random people you find in the forest!"
    hide tmeet27 with d5
    pr "I don't only hire people from the forest! I found [mh] in the coma patient ward of the Angelstone medical hospital, and she seemed nice so I brought her here!"
    pr "Anyways, if you want a proper pool cleaner who'll be funded by the school, you need to agree to my petting zoo idea!"
    show tmeet27 with d5
    t "And if I don't?"
    hide tmeet27 with d5
    pr "Then you'll pay them out of your pocket."
    show tmeet27 with d5
    t "Fine! I'm never agreeing to your petting zoo idea!"
    show tmeet28 with d5
    pr "Alright then, you can have that young man clean the pool for all I care, just figure it out yourself!"
    show tmeet29 with d5
    t "Come with me [p]! We're out of here!"
    hide tmeet29 with d5
    pr "Have a nice day young man."
    show tmeet30 with d5
    p "Uhh, you too."
    p "(What a mess.)"
    p "(I think I finally understand why [t] doesn't like the principal...)"
    scene tmeet31 with fade
    t "I'm sorry you had to see that, I didn't think it would get heated so quickly."
    t "I should have known better."
    show tmeet32 with d5
    p "It's fine, at least I finally know why you seem to hate the principal so much."
    show tmeet33 with d5
    t "Hate is an understatement."
    show tmeet34 with d5
    t "What he said though... Would you mind being our pool cleaner?"
    show tmeet35 with d5
    t "I'll find ways to pay you, don't worry about that, but we really need someone who'll do it."
    hide tmeet35 with d5
    t "If we don't clean it, it'll become a stagnant and we won't be able to use it."
    p "(It might be good to get a job in town...)"
    menu:
        "Tôi sẽ làm":
            p "Sure, I'll do it!"
            scene tmeet35 with d5
            t "Thanks [p]! Can you meet me at the pool wednesday around 6?"
            show tmeet37 with d5
            p "Sure."
            hide tmeet37 with d5
            t "Perfect, have a nice day [p]!"
            show tmeet37 with d5
            p "You too!"
        "Không, cảm ơn":

            $ Tamia_path = False
            p "I appreciate the offer but no thanks, I wouldn't have time for it."
            scene tmeet34 with d5
            t "Alright I'll find someone else, you're free to go now, have a nice day [p]."
            show tmeet32 with d5
            p "You too."
    show tmeet38 with fade
    e "Oh hey [p]! How did it go?"
    show tmeet39 with d5
    p "Oh boy..."
    stop music fadeout 2.0
    jump rev_meeting
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
