label tellBellaNightmare:
    scene bellabednightmare16
    p "Em..."
    if patch:
        p "Em thấy bố... Ông ấy chết trên giường, y hệt như chuyện đã thực sự xảy ra."
    else:
        p "Em thấy bố em... Ông ấy chết trên giường, y hệt như chuyện đã thực sự xảy ra."
    p "Nhưng lần này không chỉ có mình ông ấy."
    p "Anh cũng ở đó, nằm cạnh ông ấy."
    p "Em cũng đã khiến anh bị giết."
    p "Những giọng nói bắt đầu thì thầm với em, nói rằng sự tồn tại của em mang đau khổ đến cho những người em yêu."
    p "They were telling me I was cursed and to \"end it\"."
    show bellabednightmare15 with d3
    bella "Em cảm thấy sao về những gì chúng nói?"
    p "..."
    p "(Đó là câu hỏi khó...)"
    hide bellabednightmare15 with d3
    p "Em..."
    p "Em biết chúng sai..."
    p "Nhưng em không thể phủ nhận một phần trong em cảm thấy chúng đúng."
    p "Quá nhiều người đã chết vì ở gần em."
    p "Dù em có suy nghĩ logic đến mấy cũng không quan trọng..."
    p "Nếu em không ở đó, sẽ không ai bị giết."
    show bellabednightmare17 with d3
    bella "Vậy đó là cảm giác của em..."
    show bellabednightmare18 with d3
    p "Xin lỗi [bella], em không muốn làm chị buồn, nhưng em cũng không muốn nói dối..."
    hide bellabednightmare18 with d3
    bella "Đừng tự trách mình về mọi thứ [p], nước mắt của chị là của chị!"
    bella "Em không {i}khiến{/i} chị khóc..."
    bella "Cũng như em không giết ai cả."
    if patch:
        bella "Bố mẹ đã biết rủi ro của việc họ làm."
    else:
        bella "Bố mẹ em đã biết rủi ro của việc họ làm."
    bella "Chị yêu họ, nhưng nếu ai có lỗi thì là họ."
    bella "Hành động và phản ứng của mọi người là của riêng họ."
    bella "Em không thể chịu trách nhiệm cho mọi chuyện xảy ra."
    show bellabednightmare19 with d3
    bella "Hãy nhìn vào điều tốt em mang đến cho cuộc sống của người khác."
    bella "Được đoàn tụ với em đã khiến chị hạnh phúc hơn bất kỳ lúc nào kể từ khi em sinh ra."
    bella "Chị sẽ đi qua địa ngục và trở về nếu điều đó có nghĩa là có em trong đời... Và nếu chị làm vậy, đó là lựa chọn của chính chị."
    bella "Từ những gì chị nghe được khi nói chuyện với gia đình mới của em, chị biết họ cũng sẽ chọn như vậy."
    bella "Họ đã có thể trở về Walton và từ chối tập luyện, nhưng họ vẫn ở đây."

    show bellabednightmare20 with d3
    p "Họ đã không phải học chiến đấu ngay từ đầu, nếu em không ở đây."
    hide bellabednightmare20 with d3
    bella "Em nói đúng."
    show bellabednightmare20 with d3
    p "Em đúng á?"
    hide bellabednightmare20 with d3
    bella "Đúng vậy, họ sẽ không phải học chiến đấu nếu họ cắt em ra khỏi cuộc sống của họ."
    bella "[n] đã có thể tránh nhận nuôi em, sau khi đọc lịch sử gia đình em."
    bella "Nhưng cô ấy vẫn nhận nuôi em, và giờ họ ở bên em là có lý do."
    bella "Em là người đáng để chiến đấu vì."
    bella "Em quý giá với họ, và họ sẵn sàng liều mọi thứ để giữ em bên cạnh."
    show bellabednightmare20 with d3
    p "Em chưa bao giờ nghĩ theo cách đó..."
    p "Điều đó... Ừm thật tốt khi nghe..."
    p "Cảm ơn [bella]."
    menu:
        "Ôm cô ấy":
            scene bellabednightmare23 with d3
            p "Em vẫn lo, nhưng lời chị nói đã trút bỏ gánh nặng lớn khỏi lòng em."
            bella "Nếu em để ý hơn đến những người xung quanh, em sẽ thấy rõ điều đó."
            bella "Lời nói của họ, và quan trọng hơn, hành động của họ sẽ cho em thấy họ thực sự cảm thấy thế nào."
            bella "Khi chúng ta nói mọi chuyện với các cô gái, em có để ý phản ứng ngay lập tức của [n] là gì không?"
            p "Cô ấy thì..."
            bella "Cô ấy muốn biết làm sao để bảo vệ em."
            bella "Chị nhìn quanh, và không ai trong số họ có vẻ sẵn sàng bỏ chạy."
            p "Em..."
            p "Em may mắn vì cô ấy nhận nuôi em."
            p "Em sẽ tệ hơn nhiều nếu không có các cô gái bên cạnh. Đó là điều em chắc chắn..."
            p "Chị cũng mừng vì được đoàn tụ với em. Chị không hiểu nó, nhưng điều gì đó ở em khiến chị yên tâm..."
            p "*Ôm chặt hơn*"
            bella "Woah, cẩn thận em sắp ngã rồi!"
            jump bellaFirstKiss
        "Đừng ôm":

            show bellabednightmare21 with d3
            bella "Chị mừng vì có thể giúp."
            bella "Sắp trưa rồi, em nên đi gặp họ đi."
            show bellabednightmare22 with d3
            bella "Với lại, [cam] sẽ sớm về và chị khá chắc cô ấy sẽ giữ em cho riêng mình một lúc."
            scene black with fade
            jump seeFamFreeRoam




label bellaFirstKiss:
    play sound "audio/clothes1.mp3"
    show bellabednightmare24 with hpunch
    bella "*Khúc khích*"
    show bellabednightmare25 with d3
    p "Xin lỗi, chị không cố ý làm em ngã hahaha."
    show bellabednightmare26 with d3
    bella "Đừng bao giờ xin lỗi vì đã ôm em!"
    bella "Vào đây!"
    show bellabednightmare27 with d3
    p "(Cô ấy thơm quá...)"
    if patch:
        p "(Mình không nên nghĩ về em gái mình như vậy, nhưng mình không thể kìm được.)"
    p "(Mình bắt đầu cương rồi. Không ổn, mình cần dừng cái ôm này trước khi nó-)"
    p "(Chết tiệt! Muộn rồi, chắc chắn cô ấy cảm nhận được...)"
    p "(Cô ấy sẽ nghĩ gì đây..?)"















    show bellabednightmare36 with d3
    p "Xin lỗi về chuyện đó..."
    bella "..."
    show bellabednightmare37 with d3
    bella "Không sao đâu. Nó là... ờ... chỉ là cương cứng buổi sáng thôi."
    bella "Cứ coi như chuyện đó chưa xảy ra đi..."
    show bellabednightmare21 with fade
    bella "Em nên đi gặp các cô gái đi, sắp trưa rồi."
    bella "Họ sẽ mừng vì em đã trở lại."
    bella "[cam] cũng sắp về rồi... Cô ấy sẽ giữ em bận rộn một lúc, nên đi đi!"
    bella "Có thể lát chị sẽ tham gia cùng, còn giờ chị có vài việc phải làm..."
    p "Được rồi, em sẽ đi xem các cô gái."
    stop music fadeout 2.0
    scene black with fade
    jump seeFamFreeRoam
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
