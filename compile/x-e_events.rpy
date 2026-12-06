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

    p "(Cô ấy ướt quá, thật tuyệt vời!)"

    scene eSlow with dis
    p "(Rõ ràng là đau nhưng cô ấy chịu đựng tốt.)"
    e "Ahhh..."
    p "Cứ từ từ và nhẹ nhàng thôi."
    p "(Mình phải cẩn thận đừng làm cô ấy đau, đây là lần đầu của cô ấy và với sức mạnh của mình, mình có thể làm cô ấy gãy.)"
    e "Giờ đỡ đau hơn rồi."
    e "Ahhh..."
    e "Bắt đầu thấy thật sự dễ chịu rồi, em nghĩ chúng ta có thể nhanh hơn một chút."
    scene eReverseCowgirl with fade
    p "(Cô ấy thật khít, mình hy vọng cô ấy không cố quá.)"
    p "(Nhưng cảm giác tuyệt vời!)"
    e "Ahhh!"
    scene eReverseCowgirl2 with fade
    " "
    scene eReverseCowgirl3 with fade
    " "

    e "Ahhh!"
    e "Em nghĩ..."
    e "Em nghĩ em sắp ra rồi!"
    p "(Ơn trời, mình không thể nhịn lâu hơn nữa.)"
    p "Anh cũng vậy!"
    scene eReverseCowgirl3 with flash
    scene eReverseCowgirl3 with flash
    scene eReverseCowgirl3 with flash
    e "Ahhhhh!"
    scene eDone with flash

    e "*Thở sâu*"

    scene emn66 with dis
    e "Thật tuyệt vời [p]!"
    e "Em mừng vì đã chờ anh."
    show emn67 with d5
    p "Anh thật phi thường!"
    $ renpy.end_replay()
    menu:
        "Anh yêu em [e]":
            $ e_love += 2

            p "Anh yêu em [e]."
            show emn68 with d5
            e "Em cũng vậy [p]."
        "Đừng nói gì thêm":

            show emn68 with d5
            e "Mhmm!"
    show emn69 with d5
    e "Em ước đêm nay không bao giờ kết thúc..."
    show emn70 with d5
    p "Anh cũng vậy, đêm nay thật tuyệt vời."
    hide emn70 with d5
    e "Thật sự là vậy."
    e "..."
    scene emn66 with d5
    e "Vậy đó..."
    show emn71 with d5
    e "Chúng ta sẽ nói gì với mọi người..?"
    e "Chúng ta giữ bí mật giữa hai người thôi nhé?"
    show emn72 with d5
    p "(Phải rồi... Mình không biết mọi người sẽ đón nhận tin này thế nào...)"
    p "([m] chắc sẽ ổn thôi, cô ấy vẫn luôn đẩy mình về phía [e].)"
    p "Anh nghĩ chúng ta có thể nói với [m], nhưng tạm thời không ai khác."
    show emn73 with d5
    e "Đúng vậy, [m] khá cởi mở về những chuyện này..."
    e "Cô ấy cứ thúc em thừa nhận cảm xúc của mình hồi đó."
    hide emn73 with d5
    p "Sao anh không bất ngờ nhỉ, chắc cô ấy muốn chuyện này xảy ra..."
    scene emn71 with d5
    e "Anh biết [m] với con trai thế nào rồi, chắc cô ấy muốn em tìm cho mình một chàng trai tốt và anh là người duy nhất cô ấy có vẻ chấp nhận."
    show emn72 with d5
    p "(Nhưng tại sao lại là mình? Mình chưa bao giờ hiểu.)"
    show emn74 with d5
    " "
    show emn75 with d5
    e "Cảm ơn về tối nay [p]. Em khá mệt sau những gì vừa làm, em đi ngủ đây."
    show emn76 with d5
    p "Anh cũng vậy [e]."
    hide emn76 with d5
    e "Chúc ngủ ngon [p]!"
    show emn76 with d5
    p "Chúc ngủ ngon [e]!"
    stop music fadeout 2.0
    stop ambient fadeout 2.0
    jump ecamp2

label Mission_Failed_Boys:
    $ Emily_path = False
    scene emn77 with fade
    e "..."
    show emn78 with d5
    e "Cảm ơn về hôm nay [p], nhưng em mệt rồi."
    e "Em đi ngủ đây."
    hide emn78 with d5
    p "Được rồi, anh sẽ ở ngoài ngắm sao thêm chút."
    show emn78 with d5
    p "Chúc ngủ ngon [e]."
    hide emn78 with d5
    e "Chúc ngủ ngon [p]."
    stop music fadeout 2.0
    stop ambient fadeout 2.0
    jump ecamp2

label Efucked:
    scene emm3 with d5
    e "Em rất mừng vì chúng ta đến đây cuối tuần này [p]."
    show emm4 with d5
    p "Anh cũng vậy, dù mọi chuyện không diễn ra như anh mong đợi."
    show emm5 with d5
    e "*Khúc khích* Bị sói tấn công và anh nói chuyện với động vật... Anh đang trở thành Công chúa Disney ngoài đời thực!"
    show emm6 with d5
    p "Anh còn cứu một thiếu nữ xinh đẹp, điều đó khiến anh giống Hoàng tử Disney hơn nếu em hỏi!"
    hide emm6 with d5
    e "Điều đó khiến anh là anh hùng của em! Và công chúa nhỏ của em *Khúc khích*."
    show emm7 with d5
    p "*Thở dài* Dù sao đó không phải phần em muốn nói, em nói về đêm qua nhiều hơn."
    show emm8 with d5
    e "Tất nhiên *Khúc khích*."
    show emm9 with d5
    e "Em không mong đợi nhưng em thật sự hy vọng anh cũng cảm thấy như vậy."
    e "Vậy chúng ta giữ bí mật giữa anh, em và [m] đúng không?"
    show emm10 with d5
    p "Đúng vậy, như chúng ta nói đêm qua."
    hide emm10 with d5
    e "Tốt tốt, em chỉ muốn chắc chắn."
    scene emm11 with d5
    e "Anh biết không, nếu anh và [m] có quan hệ... Anh không cần dừng vì em."
    show emm12 with d5
    p "Ý cậu là sao?"
    show emm13 with d5
    e "Em đã quen với việc chia sẻ anh với các chị em của mình."
    e "Em không biết đêm qua em có nói chưa nhưng miễn là em vẫn có anh, em ổn với điều đó!"
    e "Tất nhiên, miễn là không ai cướp anh khỏi em!"
    show emm14 with d5
    p "(Wow, mình thật sự không ngờ điều này từ cô ấy...)"
    p "Em chắc là em không phiền nếu anh cũng gặp các cô gái khác chứ?"
    hide emm14 with d5
    e "Em chắc chắn, miễn là anh không lây bệnh cho em, anh có thể hẹn hò với bất kỳ ai."
    show emm15 with d5
    e "Anh thậm chí có thể hẹn hò với Mẹ, em không quan tâm, hahah! Ai cũng biết bà ấy cần một người đàn ông trong đời!"
    scene emm14 with d5
    p "Em thật sự không phiền chứ?"
    show emm15 with d5
    e "Em không phiền! Hẹn hò với mẹ thật ra là ý hay khi em nghĩ lại!"
    show emm16 with d5
    e "Anh có thể làm daddy của em."
    jump Camp_done


label Enofuck:
    scene emm9 with dis
    e "Em rất mừng vì chúng ta đến đây cuối tuần này [p]."
    show emm7 with d5
    p "Anh cũng vậy, dù mọi chuyện không diễn ra như anh mong đợi."
    hide emm7 with d5
    e "*Khúc khích* Bị sói tấn công và anh nói chuyện với động vật... Anh là gì, công chúa Disney à?"
    show emm7 with d5
    p "Anh còn cứu một thiếu nữ xinh đẹp, điều đó khiến anh giống Hoàng tử Disney hơn nếu em hỏi!"
    hide emm7 with d5
    e "Sao cũng được miễn anh ngủ ngon, bạn hiền."
    jump Camp_done
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
