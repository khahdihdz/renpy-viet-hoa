label Camilla_Tattoo:
    scene expression ("camtalk55.webp")
    with dissolve
    cam "Vậy để tôi cho cậu xem."
    show expression ("camtalk56.webp")
    with dissolve
    p "Khoan, cậu đang, ờ, cởi đồ à?"
    play sound "audio/clothes1.mp3"
    show expression ("camtalk57.webp")
    with dissolve
    cam "Ừ, tôi không bận tâm lắm, dù sao cũng chẳng có gì cậu chưa thấy."
    play sound "audio/clothes2.mp3"
    show expression ("camtalk59.webp")
    with dissolve
    p "Chuyện đó lâu rồi..."
    show expression ("camtalk58.webp")
    with dissolve
    cam "Vẫn ngực đó, chỉ khác kích cỡ."
    hide expression ("camtalk58.webp")
    with dissolve
    p "Chắc vậy."
    scene expression ("camtat.webp")
    with dissolve
    cam "Vậy..."
    cam "Anh nghĩ sao?"
    show expression ("camtat2.webp")
    with dissolve
    p "(Đây không phải cách mình nghĩ buổi gặp sẽ diễn ra.)"
    p "(Nhưng mình không thể phủ nhận cô ấy trông tuyệt vời!)"
    show expression ("camtat3.webp")
    with dissolve
    cam "Tôi thấy tôi đã khiến cậu không nói nên lời."
    hide expression ("camtat3.webp")
    with dissolve
    p "Cậu xinh đẹp [cam]..."
    p "Và nghĩ rằng cậu từng rất ngây thơ."
    show expression ("camtat1.webp")
    with dissolve
    cam "Có vẻ tôi đang có tác động lên cậu."
    show expression ("camtat4.webp")
    with dissolve
    cam "Một tác động... Rất... Lớn..."
    scene expression ("camtat5.webp")
    with dissolve
    cam "Tôi xem được không?"
    p "(Lúc này mình còn không biết nghĩ gì...)"
    p "(Nếu mình khéo thì có thể thấy được nhiều hơn.)"
    show expression ("camtat7.webp")
    with dissolve
    p "Tôi cho cậu xem nếu cậu cho tôi xem."
    show expression ("camtat6.webp")
    with dissolve
    cam "Chúng ta 10 tuổi à?"
    show expression ("camtat8.webp")
    with dissolve
    p "Không, nhưng tốt khi biết cậu muốn xem đến mức nào."
    show expression ("camtat9.webp")
    with dissolve
    cam "Cứ cho xem đi."
    p "Được rồi."
    show expression ("camtat10.webp")
    with fade
    cam "*Không nói nên lời và kinh ngạc*"
    cam "Theo tôi."
    stop music fadeout 2.0
    show expression ("black.webp")
    with fade
    p "Gì-"
    cam "*Đẩy cậu*"
    p "(Chết tiệt cô ấy khỏe thật!)"
    show expression ("camtat11.webp")
    with fade
    p "Cậu đang-?"
    show expression ("camtat12.webp")
    with dissolve
    play ambient "audio/blow.mp3"
    p "Ahhh..."

    show expression ("camtat13.webp")
    with dissolve
    p "(Cái gì đã xâm chiếm cô ấy vậy?)"
    scene camsuck with d5

    p "(Nhưng chết tiệt cảm giác này tuyệt thật!)"
    " "
    scene expression ("camtat14.webp")
    with dissolve
    cam "Làm mạnh vào họng em đi [p]."

    p "Anh chắc-"

    scene camsuck2 with d5


    p "Ôi chết tiệt!"
    p "Em không trụ được lâu nữa đâu!"
    " "
    scene expression ("camtat15.webp")
    with flash
    stop movie
    hide movie
    p "Em ra đây!"
    show expression ("camtat18.webp")
    with flash
    " "
    show expression ("camtat19.webp")
    with dissolve
    " "
    show expression ("camtat20.webp")
    with dissolve
    stop ambient fadeout 2.0
    cam "*Ừng ực*"
    show expression ("camtat21.webp")
    with dissolve
    play music "audio/songs/chillHouse.mp3" fadein 4.0
    p "Tuyệt vời! Cái gì đã xâm chiếm em vậy?"
    show expression ("camtat22.webp")
    with dissolve
    cam "Đôi khi em quá hưng phấn và mất kiểm soát. Dù bình thường là với đồ chơi của em..."
    show expression ("camtat23.webp")
    with dissolve
    cam "Và anh là [p], em đã muốn làm chuyện này với anh rất lâu và được gặp lại anh thật vui."
    cam "Em mong chuyện này không làm thay đổi mọi thứ..."
    show expression ("camtat24.webp")
    with dissolve
    p "(Nghe có vẻ cô ấy cuồng dâm... Chuyện này có thể vui đây.)"
    $ renpy.end_replay()
    p "(Nhưng khoan, cô ấy đang xấu hổ sao?)"
    p "Đừng lo anh hiểu mà! Ai cũng có lúc sai trong cơn say đắm [cam]. Dù anh mong em không nghĩ đây là sai lầm."
    scene expression ("camtat25.webp")
    with dissolve
    cam "Vậy... Anh thích chứ?"
    menu:
        "Yes" if True:
            $ cam_love += 1

            show expression ("camtat26.webp")
            with dissolve
            p "Anh rất thích!"


        "No" if True:
            stop music
            play music "audio/songs/feelings_cut.mp3"
            scene expression ("udead.webp")
            with flash
            " "
            "Anh làm hỏng rồi."
            "Tua lại từ đây hoặc anh sẽ bị đưa về menu chính."
            return

    show expression ("camtat27.webp")
    with dissolve
    p "Anh không cần sợ mất kiểm soát với em."
    p "Chúng ta không còn hiểu nhau như xưa nhưng em cảm nhận được mối liên kết trước đây vẫn còn đó."
    show expression ("camtat28.webp")
    with dissolve
    cam "Em cũng vậy, đó có lẽ là lý do đây là lần đầu em mất kiểm soát với ai đó."
    hide expression ("camtat28.webp")
    with dissolve
    p "Em mừng vì anh đã trở lại trong đời em."
    show expression ("camtat28.webp")
    with dissolve
    cam "Anh cũng mừng vì em đã trở lại trong đời anh..."
    show expression ("camtat29.webp")
    with dissolve
    cam "Và khắp người em."
    show expression ("camtat30.webp")
    with dissolve
    p "Bất cứ lúc nào."
    cam "Mhmm."
    scene expression ("camtat31.webp")
    with dissolve
    cam "Chắc anh nên đưa em đến nhà bạn để làm bài tập."
    show expression ("camtat30.webp")
    with dissolve
    p "Ôi không em suýt quên!"
    show expression ("camtat29.webp")
    with dissolve
    cam "Chuẩn bị đi, chúng ta phải đi nhanh."
    stop music fadeout 3.0
    jump Chloe_Project
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
