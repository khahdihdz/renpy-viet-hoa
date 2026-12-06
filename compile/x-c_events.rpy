label speakWithChloe:

    scene swchloe1
    p "Này [c], là [p] đây! Từ hôm dự án đến giờ chưa gặp cậu, giờ có tiện không?"
    show swchloe2 with d3
    c "..."
    show swchloe3 with d3
    c "Không, không sao đâu."
    show swchloe4
    p "*Thở phào* (Nhẹ nhõm thật, mình cứ tưởng cô ấy sẽ đuổi mình đi.)"
    show swchloe5 with d3
    c "Giọng cậu nghe có vẻ nhẹ nhõm."
    hide swchloe5 with d3
    p "Đúng vậy, mình cứ tưởng cậu giận mình."
    c "Hmm..."
    show swchloe5 with d3
    c "Sao tôi có thể giận một anh chàng mặc đồ bó Power Rangers được?"
    c "Trông cậu như thằng ngốc."
    hide swchloe5 with d3
    p "Ồ tin tôi đi, tôi biết."

    show swchloe6 with d3
    c "..."
    show swchloe7 with d3
    c "Tôi chưa bao giờ giận cậu [p], chỉ là tôi bị choáng ngợp thôi."
    menu:
        "Tạ ơn trời!":
            $ c_love += 1

            show swchloe8 with d3
            c "Cậu thật sự quan tâm nhiều vậy sao? Tôi... Cảm ơn cậu."
            show swchloe9 with d3
        "(Thông cảm)":

            $ c_love += 3
            p "Tôi hiểu, tôi vẫn chưa hoàn toàn hiểu chuyện đã xảy ra."
            show swchloe9 with d3
            p "Những gì tôi thấy sẽ là quá sức với bất kỳ ai..."

    p "Tôi lo cho cậu. Khi cậu nghỉ học, tôi không biết cậu có ổn không."
    p "Tôi cũng không biết cách tiếp cận cậu sau chuyện đó nên đã cho cậu chút không gian..."
    show swchloe10 with d3
    c "Cậu đã làm đúng, đã nhiều năm kể từ lần cuối chuyện đó xảy ra và tôi khá giỏi trong việc chặn những ký ức đó một thời gian."
    scene swchloe4 with d3
    p "Nếu cậu không phiền tôi hỏi, chính xác đã xảy ra chuyện gì? Những người đó là bố mẹ cậu sao?"
    show swchloe10 with d3
    c "Phức tạp lắm..."
    show swchloe11 with d3
    c "Tôi sẽ giải thích cho cậu, nhưng không phải ở đây. Tối nay chúng ta gặp nhau được không?"
    c "Tôi nợ cậu một lời giải thích."
    menu:
        "Tất nhiên":
            $ c_love += 2
            show swchloe8 with d3
            c "Cảm ơn, lát tôi nhắn cậu để sắp xếp thời gian địa điểm."
        "Chắc tôi có thể thu xếp thời gian":

            c "Vậy hẹn gặp lại, tôi sẽ nhắn cậu để sắp xếp."

    show swchloe12 with d3
    "Announcer" "Now begins the performance round!"
    "Announcer" "Today, there will be 3 performances!"
    show swchloe13 with d3
    p "Ôi không, sắp đến lượt mình rồi!"
    show swchloe14 with d3
    c "Cậu biểu diễn à?"
    show swchloe15 with d3
    p "Ừ, cũng không có kế hoạch gì... Có mẹo gì không?"
    hide swchloe15 with d3
    c "Uhmm, đừng giữ sức chăng?"
    c "Lời khuyên đó chắc tệ lắm."
    show swchloe15 with d3
    p "Thật ra không! Hoàn hảo! Cậu vừa cho tôi một ý tưởng!"
    p "Cảm ơn [c]!"
    hide swchloe15 with d3
    c "Không có gì, chắc vậy? Chúc may mắn."
    show swchloe15 with d3
    p "Cảm ơn anh."
    jump performance

label chloeBonfire:
    play music "audio/songs/allThatYouWillBe.mp3" fadein 2.0
    play ambient"audio/fire.mp3" fadein 3.0
    scene chloebonfire1 with fade
    p "(Đống lửa trại này lớn hơn mình tưởng nhiều!)"
    show chloebonfire2
    p "(Nhưng có đúng đống lửa không nhỉ? Mình không thấy [c] đâu cả)"
    p "(Ừm nó khá lớn, chắc cô ấy ở phía sau đống lửa.)"
    show chloebonfire3
    p "(Cô ấy kia rồi!)"
    show chloebonfire4 with dis
    p "Này [c], cậu khỏe không?"
    show chloebonfire5 with d3
    c "Khá tốt, có nhiều người từ nơi khác đến không biết tôi."
    c "Thật tốt khi không bị né tránh như bệnh dịch một lần."
    show chloebonfire6 with d3
    p "Tôi có thể tưởng tượng."
    show chloebonfire7 with d3
    c "..."
    show chloebonfire8 with d3
    c "Cậu đổi trang phục à?"
    p "Tôi biểu diễn tuyệt đến mức trang phục không thể chứa nổi tôi nữa."
    hide chloebonfire8 with d3
    c "Gì cơ?"
    show chloebonfire9 with d3
    p "Uhh, nó rách rồi."
    show chloebonfire10 with d3
    c "Nghe hợp lý hơn rồi."
    show chloebonfire11 with d3
    c "Thật ra của tôi cũng vậy, tôi vấp và một dây áo bị rách. May là có ông già cho tôi mượn áo khoác để che."
    scene chloebonfire10 with d3
    c "May là tôi vẫn còn trang phục năm ngoái ở nhà."


    if Chloe_path:
        show chloebonfire12
        c "..."
        show chloebonfire13 with d3
        c "Trông hợp với cậu."
        show chloebonfire14 with d3
        p "Cảm ơn [c], và cậu trông xinh đẹp trong trang phục đó."
        show chloebonfire15 with d3
        c "Cảm ơn anh."


    show chloebonfire16 with d3
    c "Nhưng có lẽ tốt hơn nếu cậu bỏ mũ giáp ra khi nói chuyện."
    show chloebonfire17 with d3
    p "Ồ phải rồi, lỗi của tôi!"
    scene chloebonfire17 with fade

    if Chloe_path:

        show chloebonfire18 with d3
        c "Tốt hơn nhiều."
    show chloebonfire19 with d3
    c "Vậy..."
    show chloebonfire20 with d3
    c "Tôi không chắc bắt đầu giải thích chuyện hôm trước thế nào."
    show chloebonfire21 with d3
    p "Không sao, cứ bắt đầu từ đầu đi."
    hide chloebonfire21 with d3
    c "Ngay từ đầu luôn?"
    show chloebonfire21 with d3
    p "Chắc chắn!"
    hide chloebonfire21 with d3
    c "Được rồi, khi bố mẹ tôi ở bên nhau, họ rất yêu nhau. Khi một người đàn ông và một người phụ nữ yêu nhau, người đàn ông đưa-"
    show chloebonfire24 with d3
    p "Woah woah, có lẽ không phải từ đầu luôn!"
    show chloebonfire23 with d3
    c "*Khúc khích* Đừng lo, tôi chỉ trêu cậu thôi."
    p "(Đây có lẽ là lần đầu mình thấy cô ấy đùa.)"
    p "(Cô ấy có vẻ hạnh phúc hơn nhiều khi mọi người không né tránh cô ấy.)"
    show chloebonfire25 with d3
    c "Nghiêm túc đây."
    c "Tôi không có nhiều ký ức trước khi mẹ tôi mất."
    c "Nhưng tôi nhớ vài điều cho tôi ý niệm chung về bản thân mình."
    c "Tôi nhớ mẹ tôi có thể làm những điều người thường không bao giờ làm được."
    c "Nghe có vẻ điên rồ nhưng về cơ bản đó là phép thuật."
    show chloebonfire26 with d3
    p "Đừng lo nghe điên rồ, tôi rất cởi mở về những chuyện này."
    hide chloebonfire26 with d3
    c "Được rồi, bà ấy từng nói rằng một ngày khi tôi lớn, tôi cũng sẽ làm được những điều tương tự."
    c "Bà ấy hứa sẽ dạy tôi khi thời điểm đến."
    c "Bà ấy mất trước khi điều đó thành hiện thực..."
    show chloebonfire26 with d3
    p "Xin lỗi vì hỏi điều này, nhưng tôi đoán những gì tôi thấy là ký ức của cậu?"
    hide chloebonfire26 with d3
    c "Không sao, tôi đã nói sẽ cho cậu câu trả lời."
    c "Nhưng đúng vậy, đó là ký ức của tôi về cái chết của mẹ tôi."
    c "Tôi không biết nó bắt đầu từ khi nào, nhưng dần dần mỗi khi tôi nghĩ về điều gì đó tôi ước mình không nhớ, chuyện đó lại xảy ra."
    c "Một làn sương đen xuất hiện quanh tôi và người gần tôi nhất sẽ thấy điều tôi đang nghĩ."
    show chloebonfire26 with d3
    p "(Điều gì đó cô ấy ước mình không nhớ...)"
    p "Cậu có biết nguyên nhân gây ra nó không?"
    hide chloebonfire26 with d3
    c "Trong một thời gian dài tôi không chắc."
    c "Nhưng sau khi chuyện đó xảy ra với cậu, cuối cùng tôi đã bắt đầu hiểu ra."
    c "Tôi nhớ mình đã tức giận với ký ức đó, toàn bộ sự tập trung đổ dồn vào nó và tôi chỉ muốn tống nó ra khỏi đầu."
    c "As soon as I started thinking \"Get out\", that's when the haze appeared and you saw it."
    show chloebonfire26 with d3
    p "(Thật ra điều đó rất thú vị... Ichor có thể ảnh hưởng đến những thứ vô hình như suy nghĩ và ký ức không?)"
    p "(Her sole focus was on the memory while she was thinking \"Get out\" to herself... It seems like that's the only likely explanation.)"
    p "Cậu không cần trả lời nếu không muốn nói tiếp, nhưng bố mẹ cậu đã cố làm gì trong ký ức của cậu?"
    hide chloebonfire26 with d3
    c "Tôi không chắc. Nhưng tôi có thể đoán dựa trên những gì tôi nhớ."
    c "Lúc đó tôi còn nhỏ nhưng vài ký ức đó khắc sâu trong tâm trí tôi như thể mới xảy ra hôm qua."
    c "Tôi nhớ mẹ tôi bị bệnh. Bà không muốn tôi biết nó tệ đến mức nào nhưng tôi vẫn nghe lỏm được."
    c "Đó là bệnh nan y, không có cơ hội sống sót."
    c "Tôi nhớ một đêm bà cãi nhau với bố tôi, bà muốn triệu hồi một trong các Norn với hy vọng tránh được số phận, nhưng bố tôi sợ rủi ro."
    c "Dù sao bà vẫn tuyệt vọng muốn làm, tôi nhớ bà nói bà vẫn còn nhiều điều muốn dạy tôi về cuộc sống và phép thuật."
    show chloebonfire27 with d3
    c "She had yet to see me grow up and she was so sure I'd \"become someone amazing\". She wanted to be there to support and care for me."
    c "*Sụt sịt*"
    show chloebonfire28 with d3
    p "Cậu ổn không [c]?"
    hide chloebonfire28 with d3
    c "T- Tôi ổn. Tôi có thể kìm lại. {size=-20}Tôi luôn làm vậy{/size}."
    c "Dù mẹ tôi có kiến thức về phép thuật, kiến thức của bà có lẽ khá hạn chế."
    show chloebonfire28 with d3
    c "Đó có lẽ là lý do bố tôi sợ rủi ro khi làm điều lớn như cố triệu hồi một Norn."
    show chloebonfire29 with d3
    c "Bố tôi sợ là đúng."
    c "Khi họ cố triệu hồi Norn, có điều gì đó đã sai."
    c "Thực thể được triệu hồi đã chiếm lấy cơ thể mẹ tôi và nó đã làm gì đó với bố tôi."
    c "Tôi không biết chuyện gì đã xảy ra, nhưng ông ấy không còn là chính mình nữa. Tôi thậm chí khó coi ông ấy là bố tôi sau đêm đó."
    c "Ông ấy bắt đầu già đi rất nhanh và càng lúc càng hành động điên loạn theo thời gian."
    p "(Nghe như ông ấy có thể đã bị rút cạn linh hồn.)"
    c "Tôi không còn nhận ra ông ấy nữa."
    show chloebonfire30 with d3
    c "Người bố tôi từng biết là người đàn ông tốt bụng nhất thế gian. Ông làm mọi thứ trong khả năng để đảm bảo tôi hạnh phúc, an toàn và được yêu thương."
    c "Nhưng sau đêm đó, tôi không còn thấy tình yêu khi nhìn vào mắt ông ấy."
    c "Thật ra, ngoài việc già đi, ông ấy trông bình thường ở mọi nơi trừ đôi mắt."
    hide chloebonfire30 with d3
    c "Đôi mắt ông trông trống rỗng, sợ hãi, tan vỡ và giận dữ."
    c "Ông ta ngay lập tức trở nên bạo hành, bắt đầu bằng việc quát tôi khi chỉ sai một li, nhưng từ đó chỉ tệ hơn."
    c "Tôi sống với ông ta thêm 4 năm sau đó."
    c "4 năm bị bạo hành từ hạ thấp tôi, làm nhục tôi trước công chúng, và đánh đập thường xuyên."
    c "Ông ta thậm chí từng làm gãy chân tôi và từ chối đưa tôi đến bệnh viện."
    c "May là chỉ bị rạn nhẹ, nó có thể tự lành phần lớn nhưng vì vậy, tôi không thể chơi thể thao nữa."
    c "Thể thao là lối thoát duy nhất của tôi khỏi cuộc sống gia đình tồi tệ. Đó là niềm vui duy nhất tôi có khi còn nhỏ và chúng đã bị tước mất."
    scene chloebonfire31 with d3
    p "Tôi rất tiếc khi nghe điều đó [c]..."
    show chloebonfire30 with d3
    c "Đừng bận tâm, giờ tôi chỉ đọc sách thay vào đó."
    show chloebonfire32 with d5
    c "..."
    show chloebonfire33 with d3
    c "Cậu có bao giờ tò mò chuyện gì thực sự đã xảy ra với bố tôi không? Tôi có thực sự giết ông ấy như mọi người nói không?"
    hide chloebonfire33 with d3
    p "Tôi có tò mò nhưng tôi chưa bao giờ tin cậu thực sự giết ông ấy."
    show chloebonfire33 with d3
    c "Cậu sai rồi."
    c "Tôi đã làm..."
    hide chloebonfire33 with d3
    p "T- Tôi chắc chắn cậu phải có lý do chính đáng, đặc biệt sau tất cả những gì cậu đã kể."
    show chloebonfire34 with d3
    c "*Sụt sịt* Có bao giờ có lý do chính đáng để giết chính cha mình không?"
    c "Đã hơn một thập kỷ và tôi vẫn không biết việc mình làm có chính đáng không hay có lối thoát nào khác khỏi tình cảnh đó."
    c "Mọi người gọi tôi là quái vật suốt nhiều năm vì điều tôi đã làm. Có lẽ họ là nguyên nhân khiến tôi nghi ngờ, nhưng tôi chỉ là một đứa trẻ. Tôi không thấy lối thoát nào khác."
    c "Chuyện xảy ra vài tháng sau khi chân tôi lành và tôi có thể đi lại."
    c "Khả năng giữ thăng bằng của tôi vẫn hơi kém vì không được phục hồi chức năng đúng cách và bố tôi bảo tôi lấy bình cà phê thủy tinh trên quầy."
    c "Khi tôi bước tới, tôi vấp ngã và làm đổ cà phê nóng hổi lên người, làm vỡ bình cà phê."
    c "Tôi bắt đầu khóc. Lúc đó tôi mới 7 tuổi và rất đau đớn."
    c "Tôi vẫn nuôi hy vọng bố tôi có thể trở lại như xưa."
    show chloebonfire35 with d3
    c "Th... *Giọng run run* Chút hy vọng cuối cùng đó biến mất khi ông ta quát tôi và bắt đầu vung tay đánh."
    c "Phần lớn là mờ nhạt, tôi chỉ nhớ ông ta nói tôi vô dụng trong khi đánh tôi."
    p "(Thật điên rồ, bình thường bị rút cạn linh hồn có tệ vậy không? [mf] chẳng là gì so với chuyện này...)"
    c "Ông ta dừng lại và cố đi đến bàn bếp, nhưng trượt chân trên vũng cà phê và đập gáy vào quầy bếp."
    c "Ông ta không cử động nữa, tôi nghĩ ông ta vẫn còn thở và điều đó khiến tôi hoảng loạn."
    c "Tôi nghĩ chính lúc đó tôi quyết định phải giết ông ta."
    c "Một bên mắt tôi sưng không mở được nên tôi không nhìn rõ nhưng tôi thấy gì đó trên bàn bếp, cùng hướng ông ta đang đi."
    c "Khẩu súng của ông ta ở đó, ông ta có một khẩu súng ngắn nhỏ thường để trong nhà để bảo vệ chúng tôi khỏi kẻ đột nhập."
    c "Ông ta thường để nó không nạp đạn trong két có khóa an toàn nhưng với tình trạng tinh thần hiện tại, ông ta rõ ràng không còn quan tâm nữa."
    show chloebonfire36 with d3
    c "Tôi vẫn nhớ nó nặng thế nào khi tôi nắm lấy. Tôi bước tới, đặt nó vào đầu ông ta và bóp cò."
    c "*Giọng run run* Nó văng khỏi tay tôi do độ giật, nhưng viên đạn đã trúng."
    c "Tôi không nhớ chuyện gì xảy ra tiếp theo, nhưng theo những gì tôi nghe, hàng xóm nghe tiếng súng và gọi cảnh sát."
    $ chloeTrueStory = True
    c "Họ thấy tôi quỳ gối nhìn chằm chằm vào thi thể ông ta, tôi hoàn toàn không phản ứng."
    show chloebonfire37 with d3
    p "(Cô ấy đã mang theo chuyện này quá lâu, không bao giờ có thể nói với ai về nó...)"
    p "Tôi rất tiếc [c]. Cảm ơn cậu đã kể, tôi chỉ có thể tưởng tượng việc kể lại câu chuyện khó khăn thế nào."
    hide chloebonfire37 with d3
    c "*Giọng run rẩy nặng* T- Không sao, đ- đây là lần đầu tôi kể lại câu chuyện cho ai kể từ khi còn nhỏ."
    show chloebonfire37 with d3
    p "(Cô ấy rõ ràng đang rất đau khổ, kìm nén như vậy không tốt cho cô ấy...)"
    p "(Chắc chắn phải có điều gì mình có thể làm để giúp cô ấy.)"


    if Chloe_path:
        menu:
            "Ôm [c]":
                jump chloeHug
            "Đừng":

                jump chloeStoryDone
    else:

        jump chloeStoryDone


label chloeHug:
    $ chloeHugged = True
    $ c_love += 4



    p "(Có thể là mong manh, nhưng mình cần thử.)"
    scene chloebonfire39 with fade
    p "Không sao đâu [c], cậu không cần kìm nén."
    p "Cậu đã không có ai để tâm sự quá lâu rồi, cậu không thể giữ tất cả dồn nén trong lòng mãi."
    p "Nếu tôi không được gia đình hiện tại nhận nuôi, có lẽ giờ tôi cũng như cậu."
    show chloebonfire40 with dis
    p "Họ giúp tôi đối mặt với cảm xúc. Họ dạy tôi bộc lộ chúng ra."
    p "Tôi biết chúng ta chưa quen nhau lâu, nhưng dù vậy, tôi có lẽ là một trong số ít người hiểu cảm giác của cậu, ít nhất một phần."
    show chloebonfire41 with d3
    c "*Sụt sịt*"
    p "Đừng kìm nén nữa."
    p "Cậu có thể bộc lộ ra."
    show chloebonfire42 with d3
    c "*Òa khóc*"
    c "T- Tôi chỉ quá mệt mỏi với cuộc sống này."
    c "Tôi chỉ là một đứa trẻ, ông ta đánh tôi quá nhiều lần đến mức tôi không biết mình có thể làm gì nữa!"
    c "Tôi sợ cho tính mạng mình! Nếu đêm đó ông ta không trượt chân, ai biết đó có phải là đêm ông ta cuối cùng giết tôi không."
    c "Một phần trong tôi nghĩ vậy có lẽ còn tốt hơn..."
    p "[c]..."
    show chloebonfire43 with d3
    c "Bất cứ nơi nào tôi đến trong cái thị trấn tồi tệ này, mọi người nhìn tôi với ánh mắt sợ hãi, bất an hoặc ghê tởm!"
    c "Rất nhiều người tránh xa tôi ngay khi nghe tin đồn."
    c "Dù tôi có rời Walton, có cảm giác như bất cứ nơi nào tôi đến trên mặt đất này, điều tồi tệ sẽ theo sau."
    c "Cậu và [t] là những người duy nhất không né tránh tôi sau khi nghe tin đồn."
    c "Lý do duy nhất tôi vẫn ở đây là vì tôi muốn khiến mẹ tự hào nếu bà đang dõi theo từ thế giới bên kia, nhưng nhìn tôi đi, tôi là một mớ hỗn độn..."
    show chloebonfire44 with d3
    p "Tôi hiểu cậu, đừng cảm thấy tội lỗi về lựa chọn đêm đó, cậu đã làm đúng."
    p "Dù một phần trong cậu nghĩ sẽ tốt hơn nếu đêm đó người bóp cò là ông ta, hãy nhớ rằng tôi mừng vì cậu vẫn còn sống."
    p "Tôi không nghĩ chỉ mình tôi, chắc chắn [t] cũng đồng ý."
    show chloebonfire45 with d3
    p "Có rất nhiều người sẵn sàng chấp nhận cậu, tôi chỉ nghĩ cậu chưa có cơ hội gặp họ."
    p "(Mình thực sự nghi ngờ có thể giải quyết tổn thương tinh thần của cô ấy trong tối nay.)"
    p "(Nếu mình ít nhất có thể khiến cô ấy cảm thấy được lắng nghe một lần và cho cô ấy chút hy vọng nhỏ nhoi, thì mình nghĩ điều đó có thể tốt cho cô ấy.)"

    scene chloebonfire46 with d3
    c "Tại sao ai lại muốn nói chuyện với tôi?"
    c "Cứ nhìn tôi đi, tôi u ám, xấu xí, và có thái độ tệ hại mỗi khi có người mới cố nói chuyện với tôi."
    show chloebonfire47 with d3
    p "[c], trong 3 điều cậu vừa liệt kê, 2 điều có thể thay đổi và 1 điều hoàn toàn không đúng."
    show chloebonfire49 with d3
    c "Ý cậu là sao?"
    show chloebonfire48 with d3
    p "Cậu nói cậu u ám và có thái độ tệ khi làm quen người mới. Đó là 2 điều cậu có thể thay đổi."
    p "Cậu như vậy là dễ hiểu khi đã trải qua quá nhiều chuyện đau thương, nhưng không nhất thiết phải mãi như vậy."
    p "Lý do duy nhất cậu như vậy là vì cậu học cách không tin người khác đến mức chẳng ích gì khi làm quen hay nói chuyện với họ."
    p "Tôi có thể giới thiệu cậu với những người tôi thân thiết và cậu sẽ thấy không cần quá nghi ngờ người khác."
    p "Cậu sẽ không thay đổi những điều cậu không thích về bản thân trong chớp mắt nhưng không sao, cậu không cần thay đổi quá nhanh để vẫn đang tiến bộ."
    p "Mở lòng với tôi như cậu đã làm là bước đầu tốt trong quá trình đó!"
    hide chloebonfire48 with d3
    c "Cậu nghĩ vậy sao..?"
    show chloebonfire48 with d3
    p "Tất nhiên."
    p "Dù cậu không thay đổi những điều đó, tôi vẫn nghĩ cậu là người tuyệt vời."
    show chloebonfire50 with d3
    p "Thứ hai, cậu không hề xấu xí."
    p "Có lẽ cậu nghĩ vậy vì những người xung quanh đã làm hỏng lòng tự trọng của cậu, nhưng cậu là một cô gái xinh đẹp!"
    p "Ý nghĩ đầu tiên của tôi về cậu khi tôi thấy cậu và chúng ta chưa nói chuyện là tôi thấy cậu dễ thương."
    show chloebonfire51 with d3
    c "Cậu không phải chỉ nói vậy để tôi cảm thấy tốt hơn chứ?"
    show chloebonfire52 with d3
    p "Nhìn vào mắt tôi [c]."

    p "(Ước gì cô ấy không nghĩ tệ về bản thân, cô ấy tuyệt đẹp! Đôi mắt cô ấy còn làm tim mình rung động.)"
    p "Cậu xinh đẹp [c], cậu có đôi mắt đẹp, phong cách dễ thương, khuôn mặt xinh và còn nhiều nữa."

    p "Tôi nói từ trái tim, hãy tự tin vào bản thân và cậu sẽ thấy ảnh hưởng của cậu lên mọi người."
    show chloebonfire53 with d3
    c "..."
    show chloebonfire54 with d3
    c "Cảm ơn [p], tôi thực sự mừng vì đã gặp cậu."
    c "Tôi cứ tưởng mình sẽ về nhà với cảm giác tệ hại sau khi kể cho cậu tất cả."

    c "Tôi thậm chí không định kể cho cậu chuyện sau ký ức cậu thấy, nhưng có điều gì đó ở cậu..."

    menu:
        "Hôn":
            $ c_love += 2

            scene chloebonfire55 with dis
            ""
            show chloebonfire56 with d3
            ""
            show chloebonfire57
            "Kids" "Yaaay! They kissed! They kissed!"
            show chloebonfire61
            p "Khoan, gì cơ?" (multiple=2)
            c "*Giật mình*" (multiple=2)
            show chloebonfire58
            "Grandfather" "Come on kids, don't ruin their moment!"
            show chloebonfire54
            c "*Khúc khích*"
            c "Cảm ơn lần nữa về tối nay [p]."
            c "Tôi phải đi đây, tôi đã ngán đám đông cả ngày rồi."
            c "Nhưng trước khi đi... Cậu... có nghĩ thỉnh thoảng chúng ta có thể đi chơi cùng nhau không?"
            show chloebonfire53 with d3
            p "Chắc chắn! Chúng ta có thể thử lại vào hôm khác nếu cậu muốn, lần này không bị gián đoạn."
            hide chloebonfire53 with d3
            c "Tôi cũng muốn vậy."
        "Tạm thời kìm lại":




            ""
            show chloebonfire59
            "Kids" "Awww, they didn't kiss!"
            show chloebonfire61
            p "Khoan, gì cơ?" (multiple=2)
            c "*Giật mình*" (multiple=2)
            show chloebonfire60
            "Grandfather" "Come on kids, don't ruin their moment!"
            show chloebonfire54
            c "*Khúc khích*"
            c "Cảm ơn lần nữa về tối nay [p]."
            c "Tôi phải đi đây, tôi đã ngán đám đông cả ngày rồi."
            c "Nhưng trước khi đi... Cậu... có nghĩ thỉnh thoảng chúng ta có thể đi chơi cùng nhau không?"
            show chloebonfire53 with d3
            p "Chắc chắn!"
            hide chloebonfire53 with d3
            c "Tôi mừng khi nghe vậy."
    scene chloebonfire12
    c "..."
    show chloebonfire13 with d3
    c "Vậy đó, hẹn gặp lại nhé?"
    show chloebonfire38 with d3
    p "Hẹn gặp lại!"
    show chloebonfire63
    ""
    show chloebonfire64
    "Grandfather" "I'm sorry the kids interrupted you, but my oh my, that was beautiful!"
    show chloebonfire65 with d3
    p "*Cười lo lắng* Vậy chính xác ông đã nghe được bao nhiêu?"
    hide chloebonfire65 with d3
    "Grandfather" "We got here when she started talking about the coffee pot, I'm saddened to hear about how she's been treated since then."
    "Grandfather" "She seems like such a sweet girl, people can sure be cruel..."
    "Grandfather" "You did an amazing job cheering her up though, I was not expecting her to leave this bonfire with a smile."
    show chloebonfire65 with d3
    p "Cảm ơn, tôi chỉ nói từ trái tim. Tôi không chắc lời mình nói có đúng không nhưng ít nhất cảm thấy đúng khi nói."
    hide chloebonfire65 with d3
    "Grandfather" "Don't you worry about that son, she knows exactly what you meant and I daresay she could feel the care in your words."
    "Grandfather" "Anyway, I have to get back to the kids before one of them dives head first into the fire. Enjoy the rest of the festival!"
    show chloebonfire65 with d3
    p "Cảm ơn! Ông cũng vậy!"
    jump festivalBackToGirls



label chloeStoryDone:
    scene chloebonfire34 with d7
    c "Xin lỗi [p] nhưng tôi phải đi, tôi cần ở một mình."
    c "Hẹn gặp lại."
    show chloebonfire38 with dis

    if Chloe_path:
        p "(Mình cảm thấy tệ, chắc chắn phải có điều gì mình có thể làm để cổ vũ cô ấy...)"
    else:
        p "(Mình cảm thấy tệ, nhưng mình không thể làm gì hơn cho cô ấy. Nếu chúng mình thân hơn thì có lẽ kết thúc đã khác...)"

    jump festivalBackToGirls
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
