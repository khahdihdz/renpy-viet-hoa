label emily_night_camp:
    scene camp102 with d5
    p "(Cảm giác này thật kỳ diệu.)"
    show camp103 with d5
    p "(Ngắm sao với người mình yêu thực sự là điều đặc biệt.)"
    p "(Mình vừa..?)"
    p "(Ừm... Tất nhiên mình yêu cô ấy, cô ấy như em gái mình...)"
    show camp104 with d5
    p "(Nhưng đó có phải là tất cả cảm xúc của mình...)"
    p "(Mình đã chôn vùi những cảm xúc đó từ lâu...)"
    show camp105 with d5
    p "(Mình hy vọng chúng không quay trở lại...)"
    show camp106 with d5
    e "Anh ổn không, [p]? Anh im lặng quá đấy."
    menu:
        "Không có gì":
            hide camp106 with d5
            p "Ồ không có gì, chỉ ngắm cảnh thôi."
            jump Mission_Failed_Boys
        "Khen cô ấy":

            $ enc_compliment = True
            hide camp106 with d5
            p "Anh chỉ đang nghĩ bầu trời đêm đẹp biết bao."
            show camp107 with d5
            p "Và anh đang tự hỏi cái nào đẹp hơn."
            scene camp108 with d5
            e "Cái nào gì?"
            $ e_love += 2
            show camp109 with d5
            p "Bầu trời hay là em."
            show camp110 with d5
            p "Nhìn em, anh nghĩ anh đã có câu trả lời."
            e "..."

    scene camp111 with d5
    e "[p], em phải hỏi anh một điều."
    show camp112 with d5
    p "Cứ hỏi đi."
    hide camp112 with d5
    e "Khi chúng ta còn nhỏ, anh thường tặng em quà và đối xử với em như công chúa."
    e "Mọi người luôn nói anh thích em nhưng em luôn gạt đi."
    e "Em cũng thích anh, nhưng em không bao giờ nghĩ anh sẽ nhìn em theo cách đó..."
    p "([e] đã thích mình từ lâu sao?!)"
    p "(How did I never realize? I guess her and I both thought the same way about the possibility of there being an \"us\"...)"
    show camp113 with d5
    e "Nhưng có thật không? Anh thực sự từng thích em chứ?"
    menu:
        "Nói sự thật với cô ấy":
            show camp115 with d5
            p "Anh không biết em từng thích anh. Ước gì em đã nói, vì anh cũng cảm thấy như vậy."
        "Phủ nhận":

            show camp114 with d5
            p "Xin lỗi [e], anh không thích."
            hide camp114 with d5
            e "Ồ..."
            e "Ok..."
            jump Mission_Failed_Boys
    scene emn1 with dis
    e "Vậy anh có thích!?"
    show emn2 with d5
    p "Uhh ừ..."
    show emn3 with d5
    e "Anh có..."
    show emn4 with d5
    e "..."
    show emn5 with d5
    stop music fadeout 3.0
    e "Anh có... vẫn còn cảm thấy như vậy không?"
    scene emn6 with d5
    menu:
        "Tôi đồng ý":
            play music "audio/songs/halo.mp3" fadein 1.0
            p "Thành thật mà nói, có."
            p "Anh tưởng đã chôn vùi chúng từ lâu, nhưng chúng cứ trồi lên kể từ đó."
            show emn7 with d5
            p "Anh đã cố dìm chúng xuống mỗi lần nhưng vô ích..."
        "Tôi không":

            p "Anh không, anh đã chôn vùi những cảm xúc đó từ lâu vì nó không bao giờ thành, chúng ta gần như là anh em!"
            show emn3 with d5
            e "Ồ... Đúng rồi..."
            jump Mission_Failed_Boys
    scene emn8 with d5
    e "Em không muốn anh dìm chúng xuống [p]..."
    show emn9 with d5
    e "Em cũng cảm thấy như vậy."
    hide emn9 with d5
    e "Em đã phủ nhận quá lâu nhưng em không thể tiếp tục tự dối mình..."
    e "Đã đến lúc em thành thật với bản thân và với anh..."


    show emn10 with dis
    e "Em yêu anh [p]."
    show emn11 with d5
    e "Em yêu anh..."
    show emn12 with d5
    p "(Điều này đang thực sự xảy ra sao?)"
    p "(Mình đã mơ về khoảnh khắc này rất lâu và cuối cùng...)"
    show emn13 with d5
    p "Em..."
    p "Anh cũng vậy [e]."
    show emn14 with d5
    p "Anh cũng yêu em."
    scene emn15 with dis

    show emn16 with dis

    show emn17 with dis

    show emn18 with dis
    " "
    scene emn19 with dis
    show emn20 with dis
    show emn21 with dis


    scene emn22 with d5
    p "Đáng lẽ em nên nói với anh từ nhiều năm trước."
    show emn23 with d5
    e "Mọi chuyện xảy ra đều có lý do [p], có lẽ khi đó nó đã phá hỏng mối quan hệ của chúng ta."
    e "Ít nhất giờ cả hai đều biết sự thật."

    show emn24 with d5
    p "(Tim mình đang đập nhanh!)"
    show emn25 with d5
    p "(Mình không thể diễn tả thành lời cảm giác này, có hồi hộp và phấn khích nhưng còn gì đó hơn nữa...)"
    show emn26 with d5
    p "(Đây có phải là cảm giác của tình yêu?)"
    show emn27 with d5
    p "(Quá nhiều cảm xúc đang tràn ngập, mình khó mà chịu nổi.)"

    scene emn28 with d5
    show emn29 with d5
    hide emn29 with d5
    " "
    show emn30 with d5
    e "[p]..."
    scene emn31 with d5
    e "Anh đã từng... quan hệ bao giờ chưa..?"
    if Aria_path:
        show emn32 with d5
        p "(Chết tiệt, mình không còn lựa chọn, không thể nói dối cô ấy lần nữa sau khi giấu sức mạnh...)"
        p "Anh đã từng..."
        show emn33 with d5
        e "..."
        show emn34 with d5
        e "Không bất ngờ, thành thật mà nói, em cũng đoán vậy."
        show emn35 with d5
        e "Em chỉ ước chúng ta có thể là lần đầu của nhau."
        show emn36 with d5
        p "(Khoan, cô ấy muốn quan hệ với mình?)"
        p "Anh xin lỗi [e]."
        scene emn37 with d5
        e "Đừng xin lỗi [p], như em nói, mọi chuyện xảy ra đều có lý do."
        e "Em không thể mong anh giữ mình cho em nếu em còn không cho anh dấu hiệu."
        e "Miễn là chúng ta vẫn có thể ở bên nhau và không ai cướp anh khỏi em."
        show emn38 with d5
        e "Với lại... Anh vẫn có thể là lần đầu CỦA EM."
    else:

        show emn32 with d5
        p "Anh ờ, anh chưa từng."
        show emn39 with d5
        e "Thật sao?"
        show emn40 with d5
        p "Ừ."

        show emn41 with d5
        e "Anh biết không..."
        e "Em luôn mơ về việc chúng ta là lần đầu của nhau."
        e "Em không bao giờ nghĩ nó sẽ xảy ra, nhưng cuối cùng có thể."
    scene emn42 with d5
    e "Chỉ khi anh muốn!"

label efuckfirst:
    scene emn43 with d5
    p "Anh không bao giờ có thể từ chối em, [e]."
    show emn44 with d5
    " "
    show emn45 with d5
    e "Anh có thể..."
    show emn46 with d5
    e "Anh có thể tiếp tục nhìn, không sao đâu."
    scene emn47 with dis
    show emn48 with dis
    show emn49 with dis
    show emn50 with dis
    p "(Cô ấy không mặc áo ngực!)"
    show emn51 with d5
    e "Anh có... thích chúng không?"
    show emn52 with d5
    e "Chúng không phải to nhất nhưng-"
    scene emn53 with d5
    p "Anh yêu chúng [e]!"
    show emn54 with d5
    p "Chúng rất đẹp."

    show emn55 with d5
    e "Cảm ơn anh!"
    show emn56 with d5
    " "
    show emn57 with d5
    " "
    show emn58 with d5
    e "*Khúc khích*"
    show emn59 with d5
    e "Em mừng vì có thể khiến anh không nói nên lời!"
    scene emn60 with fade
    e "Anh không biết em đã muốn chơi với cái này nhiều thế nào kể từ khi thấy nó đâu."
    show emn61 with d5
    p "(Đây là mặt mình chưa từng thấy ở cô ấy, nhưng mình không phàn nàn gì.)"
    show ehandy with d5
    " "
    scene emn62 with d5
    e "Em không thể kìm nữa, em cần anh ở trong em."
    show emn63 with d5
    p "Anh sẵn sàng rồi [e], chỉ cần nhẹ nhàng, lúc đầu có thể hơi đau."
    show emn64 with d5
    e "Em sẽ tự lo phần mình vì chỉ đau một chút thôi."
    e "Đừng lo cho em, hãy tận hưởng khoảnh khắc này..."

    scene EmInsert with dis

    p "(She's so wet, this is incredible!)"

    scene eSlow with dis
    p "(It clearly hurts but she's taking it well.)"
    e "Ahhh..."
    p "Just take it nice and slow."
    p "(I'll have to be careful not to hurt her, this is her first time and with my powers, I could break her.)"
    e "It hurts less now."
    e "Ahhh..."
    e "It's starting to feel really good, I think we can speed up a bit."
    scene eReverseCowgirl with fade
    p "(She's really tight, I hope she's not overdoing it.)"
    p "(It feels incredible though!)"
    e "Ahhh!"
    scene eReverseCowgirl2 with fade
    " "
    scene eReverseCowgirl3 with fade
    " "

    e "Ahhh!"
    e "I think..."
    e "I think I'm gonna cum!"
    p "(Thank god, I couldn't hold it much longer.)"
    p "Anh cũng vậy!"
    scene eReverseCowgirl3 with flash
    scene eReverseCowgirl3 with flash
    scene eReverseCowgirl3 with flash
    e "Ahhhhh!"
    scene eDone with flash

    e "*Deep breaths*"

    scene emn66 with dis
    e "That was amazing [p]!"
    e "I'm glad I waited for you."
    show emn67 with d5
    p "You were incredible!"
    $ renpy.end_replay()
    menu:
        "Anh yêu em [e]":
            $ e_love += 2

            p "I love you [e]."
            show emn68 with d5
            e "Me too [p]."
        "Đừng nói gì thêm":

            show emn68 with d5
            e "Mhmm!"
    show emn69 with d5
    e "I wish tonight would never end..."
    show emn70 with d5
    p "Same, tonight has been incredible."
    hide emn70 with d5
    e "It really has."
    e "..."
    scene emn66 with d5
    e "Soooo..."
    show emn71 with d5
    e "What are we gonna tell the others..?"
    e "Do we keep this between us for now?"
    show emn72 with d5
    p "(Right... I don't know how everyone will take this news...)"
    p "([m] will probably be ok with it though, she's been nudging me towards [e] anyways.)"
    p "I think we can tell [m], but no one else for now."
    show emn73 with d5
    e "Right, [m] is pretty open minded about these things..."
    e "She kept on pushing me to admit my feelings back in the day."
    hide emn73 with d5
    p "Why am I not suprised, she probably wanted this to happen..."
    scene emn71 with d5
    e "You know how [m] is with guys, she probably wanted me to find myself a good guy and you're the only one she seems to approve of."
    show emn72 with d5
    p "(Why me though? I never understood that.)"
    show emn74 with d5
    " "
    show emn75 with d5
    e "Thanks for tonight [p]. I'm pretty exhausted though after what we just did, I'm gonna go sleep."
    show emn76 with d5
    p "Anh cũng vậy [e]."
    hide emn76 with d5
    e "Goodnight [p]!"
    show emn76 with d5
    p "Goodnight [e]!"
    stop music fadeout 2.0
    stop ambient fadeout 2.0
    jump ecamp2

label Mission_Failed_Boys:
    $ Emily_path = False
    scene emn77 with fade
    e "..."
    show emn78 with d5
    e "Thanks for today [p], but I'm getting tired."
    e "I'll go to sleep."
    hide emn78 with d5
    p "Alright, I'll stay outside to watch the stars a bit more."
    show emn78 with d5
    p "Goodnight [e]."
    hide emn78 with d5
    e "Chúc ngủ ngon [p]."
    stop music fadeout 2.0
    stop ambient fadeout 2.0
    jump ecamp2

label Efucked:
    scene emm3 with d5
    e "I'm really glad we came here this weekend [p]."
    show emm4 with d5
    p "Me too, although it didn't turn out how I expected."
    show emm5 with d5
    e "*Giggles* A wolf attack and you talking to animals... You're becoming a real life Disney Princess!"
    show emm6 with d5
    p "I also saved a fair maiden, that makes me more of a Disney prince if you ask me!"
    hide emm6 with d5
    e "That makes you my hero! And my little princess *Giggles*."
    show emm7 with d5
    p "*Sigh* Anyways that's not the part I was talking about, I was talking more about last night."
    show emm8 with d5
    e "Of course *Giggles*."
    show emm9 with d5
    e "I wasn't expecting it but I was really hoping you felt the same way."
    e "So we're keeping this between you, me and [m] right?"
    show emm10 with d5
    p "Right, just like we said last night."
    hide emm10 with d5
    e "Good good, I just wanted to make sure."
    scene emm11 with d5
    e "You know, if you and [m] have a thing going... You don't have to stop it for me."
    show emm12 with d5
    p "Ý cậu là sao?"
    show emm13 with d5
    e "I've kind of gotten used to sharing you with my sisters."
    e "I don't know if I said this last night but as long as I can still have you, I'm ok with that!"
    e "As long as no one steals you away from me, of course!"
    show emm14 with d5
    p "(Wow, I really wasn't expecting this from her...)"
    p "You're sure you don't mind if I see other girls too?"
    hide emm14 with d5
    e "I'm sure, as long as you don't give me an STI, you can date whoever you want."
    show emm15 with d5
    e "You could even date Mom for all I care, hahah! Everyone knows she needs a man in her life!"
    scene emm14 with d5
    p "You seriously wouldn't mind?"
    show emm15 with d5
    e "I wouldn't! Dating mom would actually be a great idea now that I think about it!"
    show emm16 with d5
    e "You could be my daddy."
    jump Camp_done


label Enofuck:
    scene emm9 with dis
    e "I'm really glad we came here this weekend [p]."
    show emm7 with d5
    p "Me too, although it didn't turn out how I expected."
    hide emm7 with d5
    e "*Giggles* A wolf attack and you talking to animals... What are you, a Disney princess?"
    show emm7 with d5
    p "I also saved a fair maiden, that makes me more of a Disney prince if you ask me!"
    hide emm7 with d5
    e "Whatever helps you sleep at night, buddy."
    jump Camp_done
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
