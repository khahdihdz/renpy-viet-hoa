
init python:
    renpy.music.register_channel("ambient", "sfx", True)
    config.overlay_screens.append('Girls_menu')
    patch = False




screen Girls_menu:
    imagebutton:
        action ShowMenu("menuChoice")
        idle "gui/menu/menuPortalIdle.png"
        hover "gui/menu/menuPortalHover.png"
        focus_mask None

style beastiaryTB is text:
    size 26







transform buttonScale:
    on hover:
        linear 0.05 zoom 1.075
    on idle:
        linear 0.05 zoom 1.0





define dis = Dissolve(1.0)
define flash = Fade(0.4, 0, 0.4, color="#FFFFFF")
define flashb = Fade(0.4, 0, 0.4, color="#880808")
define flashp = Fade(0.4, 0, 0.4, color="#ff00ea")
define d1 = Dissolve(0.1)
define d3 = Dissolve(0.3)
define d5 = Dissolve(0.5)
define d7 = Dissolve(0.7)
define d15 = Dissolve(1.5)


image emilyProfileImage = "gui/menu/girlBackgrounds/emily[emilyOutfit].png"
define emilyOutfit = "Overalls"
image melanieProfileImage = "gui/menu/girlBackgrounds/melanie[melanieOutfit].png"
define melanieOutfit = "PinkTop"
image jessieProfileImage = "gui/menu/girlBackgrounds/jessie[jessieOutfit].png"
define jessieOutfit = "RedTop"
image natalieProfileImage = "gui/menu/girlBackgrounds/natalie[natalieOutfit].png"
define natalieOutfit = "GreenTop"
image camillaProfileImage = "gui/menu/girlBackgrounds/camilla[camillaOutfit].png"
define camillaOutfit = "BlackTop"
image bellaProfileImage = "gui/menu/girlBackgrounds/bella[bellaOutfit].png"
define bellaOutfit = "GreyTop"
image ariaProfileImage = "gui/menu/girlBackgrounds/aria[ariaOutfit].png"
define ariaOutfit = "GreyTop"
image chloeProfileImage = "gui/menu/girlBackgrounds/chloe[chloeOutfit].png"
define chloeOutfit = "BlackTop"
image tamiaProfileImage = "gui/menu/girlBackgrounds/tamia[tamiaOutfit].png"
define tamiaOutfit = "PinkDress"
image auroraProfileImage = "gui/menu/girlBackgrounds/aurora[auroraOutfit].png"
define auroraOutfit = "BlueOutfit"
image marianneProfileImage = "gui/menu/girlBackgrounds/marianne[marianneOutfit].png"
define marianneOutfit = "WitchDress"
image reynaProfileImage = "gui/menu/girlBackgrounds/reyna[reynaOutfit].png"
define reynaOutfit = "BattleSuit"
image skuldProfileImage = "gui/menu/girlBackgrounds/skuld[skuldOutfit].png"
define skuldOutfit = "BlueDress"
image verdandiProfileImage = "gui/menu/girlBackgrounds/verdandi[verdandiOutfit].png"
define verdandiOutfit = "Armor"
image urdiProfileImage = "gui/menu/girlBackgrounds/urdi[urdiOutfit].png"
define urdiOutfit = "PinkDress"
image tiaProfileImage = "gui/menu/girlBackgrounds/tia[tiaOutfit].png"
define tiaOutfit = "PurpleDress"
image maddieProfileImage = "gui/menu/girlBackgrounds/maddie[maddieOutfit].png"
define maddieOutfit = "Armor"
image titaniaProfileImage = "gui/menu/girlBackgrounds/titania[titaniaOutfit].png"
define titaniaOutfit = "Lingerie"


define th = Character("Thoth", color="#21490e")
define lu = Character("Luci", color="#ea00ff")
define ce = Character("Cernunnos", color="#007685")
define da = Character("Dagon", color="#311552")
define cro = Character("Croatoan", color="#221818")
define kl = Character("Klaas", color="#c40000")
define lil = Character("Lilly", color="#ccbd34")
define dra = Character("Draxus", color="#151766")
define me = Character("Prometheus", color="#850000")
define e = Character("Emily", color="#57feff")
define m = Character("Melanie", color="#23238b")
define j = Character("Jessie", color="#ff0000")
define n = Character("Natalie", color= "#990012")
define c = Character("Chloe", color = "#c48189")
define a = Character("Aria", color = "#f5ad42")
define t = Character("Tamia", color = "#fade")
define mf = Character("Mr. Fickles")
define conwork = Character("Contest Worker")
define b = Character("Boss")
define Man = Character("Man")
define g = Character("Girl")
define mom = Character("Mom", color = "#ec42f5")
define pr = Character("Mr. Woodcock")
define mh = Character("Ms. Bugslag")
define u = Character("Urdi", color = "#ff69b4")
define v = Character("Verdandi", color = "#8b3a3a")
define s = Character("Skuld", color = "#8470ff")
define h = Character("Harpo", color = "#fcc203")
define am = Character("Amarok", color = "#0a99ff")
define aur = Character("Aurora", color = "#0a99ff")
define myst = Character("Stripper", color = "#fc0367")
define cam = Character("Camilla", color = "#fc0367")
define wai = Character("Waiter")
define who = Character("Visitor", color = "#fc0367")
define cd = Character("Vincenzo", color = "#bd1520")
define cm = Character("Maria", color = "#eb4d58")
define ha = Character("Hannya", color = "#fade")
define ti = Character("Tia", color = "#328fa8")
define mad = Character("Maddie", color = "#328fa8")
define od = Character("Officer Dooley", color="#57feff")
define to = Character("Toby", color="#57feff")
define ma = Character("Martin", color="#57feff")
define mystMan = Character("Mysterious Man", color = "#328fa8")
define fr = Character("Layla", color = "#328fa8")
define reyna = Character("Reyna", color = "#3cc7ee")
define mari = Character("Marianne", color = "#9330b1")
define sieg = Character("Siegbert", color = "#ce6c2b")
define bella = Character("Bella", color = "#9b5f7b")
define tita = Character("Titania", color = "#9800c7")
define testi = Character("Testicles", color = "#335164")
define jen = Character("Jenny", color = "#335164")
define dong = Character("Lu", color = "#68a8cf")
define asm = Character("Asmodeus", color = "#850808")
define p = " "

define Emily_path = True
define Natalie_path = True
define Melanie_path = True
define Jessie_path = True
define Chloe_path = True
define Aria_path = True
define Tamia_path = True
define Camilla_path = True
define Tia_path = True
define Bella_path = True
define Tita_path = False
define Aurora_path = True
define Maddie_path = True

define tia_love = 0
define e_love = 0
define j_love = 0
define m_love = 0
define n_love = 0
define c_love = 0
define t_love = 0
define cam_love = 0
define a_love = 0
define bella_love = 10
define aurora_love = 0
define maddie_love = 0
define tita_love = "Unclear"



define femdomEnabled = False
define powerRangerTime = False
define pfamily = False
define panime = False
define psingle = False
define camschool = False
define camtravel = False
define camhastravelled = False
define camfamily = False
define spokeWithChloe = False
define Melanie_Fondle = False
define ndatec = False
define payed = False
define ntouch = False
define Ariaprego = False
define Nblown = False
define JessieShowerOffered = False
define JessieShowerTouchyTouchy = False
define enc_compliment = False
define survivedThreeRounds = False
define cmet = False
define amet = False
define cammet = False
define ammet = False
define tmet = False
define jchange = False
define monsters = False
define oldOnes = False
define godSlayer = False
define tiaTold = False
define officeSnooped = False
define kitchenSnooped = False
define bedroomSnooped = False
define deskSearched = False
define bookshelfSearched = False
define snoopedTia = False
define pantiesTaken = False
define journalTaken = False
define poseStruck = False
define natHugged = False
define chloeHugged = False
define spokeWithChloe = False
define bellaFind = False
define bellaEnemies = False
define agarthaTalk = False
define camTam = False
define holyGrailTalk = False
define reynaPregnancy = False
define natalieQuartermasterDone = False
define jAndMTrainingDone = False
define ecAndmariDone = False
define aAndtTalk = False
define ariaPregnancyAborted = False
define lillyKarateTraining = False



define oldSave = True

define nornFirstMeeting = False
define melanieBeatDownStory = False
define ariaMet = False
define ariaBrotherDead = False
define emilyEyeChange = False
define jadeBookExplained = False
define chloeApartment = False
define nikeSandalAbsorbed = False
define gasStationSushi = False
define chloeTrueStory = False
define camillaRitual = False
define luciMet = False
define agarthaFound = False
define festivalTalk = False
define chloeMet = False
define camillaMet = False
define laylaMet = False
define nornsMet = False
define tiaMet = False
define ichorLearned = False
define objectOfPowerLearned = False
define firstOnesDiscovered = False
define orderOfDagonDiscovered = False
define soulrendersDiscovered = False
define demonsCategoryActivate = False
define humanoidCategoryActivate = False
define godsDiscovered = False
define immortalsDiscovered = False

define beastmenDiscovered = False
define elvesDiscovered = False
define reynaMet = False
define marianneMet = False
define lillyMet = False
define bellaMet = False
define emilyConnection = False
define emilyTruePower = False
define arioMagicPantsObtained = False

image main_cam = Movie(channel="main_menu", play="gui/main_cam.webm")
image main_marianne = Movie(channel="main_menu", play="gui/main_marianne.webm")
image main_luci = Movie(channel="main_menu", play="gui/main_luci.webm")
image Melanie_blowy = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/Melanie_blowy.webm")
image Melanie_handy = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/Melanie_handy.webm")
image melanie_cuni = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/Melanie_cuni.webm")
image melanie_cuni2 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/Melanie_cuni2.webm")
image nblowie1 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/nblowie1.webm")
image nblowie2 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/nblowie2.webm")
image Ariacouchd = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/Ariacouchd.webm")
image Ariacouch = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/Ariacouch.webm")
image nornsumm = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/nornsumm.mpeg")
image smoke = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/smoke.mpeg")
image ehandy = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/ehandy.webm")
image eReverseCowgirl = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/eReverseCowgirl.webm")
image eReverseCowgirl2 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/eReverseCowgirl2.webm")
image eReverseCowgirl3 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/eReverseCowgirl3.webm")
image ePutIn = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/ePutIn.webm")
image eReverseCowgirl = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/eReverseCowgirl.webm")
image eSlow = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/eSlow.webm")
image eDone = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/eDone.webm")
image Amarokintro = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, loop = False, image = "amint.jpg", play = "images/Amarokintro.webm")
image TamWalk = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, loop = False, image = "tamwalk1.jpg", play = "images/tamwalk.webm")
image camsuck = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/camsuck.webm")
image camsuck2 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/camsuck2.webm")
image jm1 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/jmv1.webm")
image jm2 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/jmv2.webm")
image MelanieEmilyShopSuck1 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/MandEBlowy1.webm")
image MelanieEmilyShopSuck2 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/MandEBlowy2.webm")
image EmInsert = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, loop = False, image = "emn65.webp", play = "images/ePutIn.webm")
image Spirit = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, loop = False, image = "spirit1.jpg", play = "images/spiritTalk.webm")
image jHandy1 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/jHandyPolice.webm")
image jBlowy1 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/jHandyPolice2.webm")
image reynaWash1 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, loop = False, image = "reynabath5.webp", play = "images/reynaWash1.webm")
image reynaWash2 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, loop = False, play = "images/reynaWash2.webm")
image reynaWash3 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/reynaWash3.webm")
image reynaWash4 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/reynaWash4.webm")
image reynaWash5 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, loop = False, image = "reynaBath20.webp", play = "images/reynaWash5.webm")
image reynaWash6 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/reynaWash6.webm")
image reynaWash7 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/reynaWash7.webm")
image reynaWash8 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/reynaWash8.webm")
image reynaWash9 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/reynaWash9.webm")
image fairyQueenHugjob = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/fairyQueenHandy.webm")
image fairyQueenFuck1 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/fairyQueenFuck1.webm")
image bellabednightmareVideo = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, loop = False, image = "bellabednightmareVidPic.webp", play = "images/bellabednightmareVid.webm")
image emilyWallFuck1 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/emilyExperimentWallFuck.webm")
image emilyWallFuck2 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/emilyExperimentFuck2.webm")
image emilyWallFuck3 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/emilyWallFuck3.webm")
image dominatingMarianneFuck1 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/dominatingMarianneFuck1.webm")
image dominatingMarianneFuck2 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/dominatingMarianneFuck2.webm")
image dominatingMarianneFuck3 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/dominatingMarianneFuck3.webm")
image dominatingMarianneFuck4 = Movie(size=(1920, 1080), xpos=0, ypos=0, xanchor=0, yanchor=0, play = "images/dominatingMarianneFuck4.webm")

image Bear:
    "camp50.webp" with hpunch
    0.7
    "camp51.webp" with hpunch
    0.7
    repeat

image chloeCrystalBall:
    "girlsaptitudetests11.webp" with dis
    1.0
    "girlsaptitudetests12.webp" with dis
    1.0
    repeat


image splash = "splash.jpg"

label splashscreen:
    play sound "audio/Kompany_impact.mp3"
    scene expression ("black.webp")
    with Pause(1)



    show splashscreen with dissolve
    with Pause(2)

    scene black with dissolve
    with Pause(1)

    return

label start:



    stop music fadeout 2.0

    "CẢNH BÁO: Trò chơi này lấy cảm hứng từ các nhân vật thần thoại và câu chuyện từ các tôn giáo và nền văn hóa trên khắp thế giới."
    "Các chi tiết và câu chuyện đã được chỉnh sửa để phù hợp với cốt truyện và bối cảnh của trò chơi."
    "Không có thay đổi, mô tả hay phát ngôn nào trong trò chơi nhằm xúc phạm, chế giễu hay báng bổ bất kỳ ai hoặc bất kỳ tôn giáo nào."

    "(Nội dung từ 0.1-0.2 đang được viết lại và dựng lại hoàn toàn để cải thiện mọi thứ. Bản làm lại sẽ có trong phiên bản 0.6.)"
    "(Nếu bạn không thích phần đầu và không muốn tiếp tục, tôi hiểu, hãy chờ bản 0.6 trong trường hợp đó. Cốt truyện chung sẽ giống nhau nhưng những thay đổi và sửa lỗi trong bản làm lại sẽ rất lớn.)"
    "Một số nhân vật thay đổi mô hình trong nội dung hiện tại, mô hình của họ ở đầu game sẽ được đổi thành những mô hình đó. (Trò chơi đang phát triển và cải thiện theo thời gian, mọi thứ đôi khi sẽ thay đổi để tốt hơn.)"


    "Tất cả nhân vật trong trò chơi này đều từ 18 tuổi trở lên."
    "Mọi thứ trong trò chơi này đều là hư cấu, mọi sự trùng hợp ngoài đời thực hoàn toàn là ngẫu nhiên."
    "Trước khi trò chơi bắt đầu, bạn có từ 18 tuổi trở lên không?"
    menu:
        "Có":
            jump Game_Begins
        "Không":
            return



label Game_Begins:
    $ oldSave = False
    $ player = renpy.input("What is your name? (Type it in)")

    $ player = player.strip()

    if player == "":
        $ p = "Frank"
        $ persistent.p_name = "Frank"
    else:
        $ p = player
        $ persistent.p_name = player

label GameActuallyBegins:
    scene act1 with fade
    pause 2.0
    scene black with fade
    p "The earliest memory I can recall... is also the first one I wish I couldn't recall."
    play music "audio/songs/horror.mp3"
    play sound "audio/glass.mp3"
    show smoke with fade
    p "I remember waking up one night due to loud crashes and screaming I could hear coming from the living room."
    p "I was terrified and ran quickly to my parents room for reassurance."
    p "That's where I found him..."

    p "At 4 years old I found my father lifeless, his body hanging over the bed..."
    p "I didn't understand what was happening."
    p "I tried tapping his head to wake him up but the second my hand touched the bloody crater in his head it finally dawned on me, he was dead.."

    p "I ran away uncontrollably crying, which is when I came across my mother who was still conscious and alive, although she may have been better off if she wasn't."
    play sound "audio/glass.mp3"
    queue sound "audio/female_scream.mp3"
    p "Her skull was shattered and she was letting out inhuman screams while 2 men stood behind her. With her last moments of consciousness she saw me and screamed to run away."
    p "And run away I did."

    p "My aunt lived 2 houses away and I was able to get there safely and hide under their porch until morning came."
    p "I don't remember much else from that night, all I know is that my aunt and uncle took me in and I lived with them for a while."
    p "The murders were deemed a failed burglary, my father was a wealthy man after all but something feels off about the case to everyone."
    p "Living with my aunt and uncle wasn't too bad, they were very kind people, they took good care of me and gave me whatever I needed."
    p "Which made it even more painful when it happened again."
    p "Every family I moved in with, died in a terrible tragedy for the next 7 years and I became known as the cursed boy."
    p "The longest I lived with a family before they died was 8 months."
    stop music fadeout 1.0
    scene black with fade

    p "At least until Natalie took me in."
    show expression ("Op_1.webp")
    with fade


    play music "audio/songs/life.mp3"
    p "She was a single mom of 3 girls and still decided to take the risk of adopting me since I needed help."
    p "Natalie and her family took me in despite all the rumors and they've treated me like family since day 1."
    p "Looking back, the years of my life I spent with them have been without a doubt the best."
    p "I'm really close to them now and I even consider Natalie to be my mom and her daughters my sisters."
    show expression ("Op_2.webp")
    p "Melanie is the oldest of the 3 girls."
    p "She can be a bit uhh... Violent and cold, but deep down, she's a kind girl and a great older sister."
    show expression ("Op_3.webp")
    p "Emily is the middle child, she's the same age as me."
    p "We've been best friends ever since Natalie decided to take me in."
    p "She's a beautiful girl but a little naive and gullible at times."
    show expression ("Op_4.webp")
    p "Last but not least is our little sister Jessie."
    p "When we were younger she was always jealous of Emily's bond with me but she never got into fights with her about it."
    p "She's way too sweet for that, instead she would always draw pictures for me and give me gifts, hoping that it would help her become my favourite."
    p "The truth is I don't have a favourite, Emily may be my best friend but that doesn't mean I care about the others less."
    p "They all took me in and treated me like a brother in my darkest times, there's nothing I wouldn't do for these girls."
    play sound "audio/knocking.wav"
    scene
    stop music
    show expression ("op5.webp")
    with flash
    play sound "audio/door.mp3"

    e "[p]! Đi nào, em đi mua sắm và cần anh xách túi!"
    scene opb with d5
    p "(Except that.)"

    p "You're a big girl you can handle it yourself."
    show op6 with d5
    e "Anh vừa gọi em béo à! Anh bị sao vậy?!"
    show opa with d5
    p "No I di-"
    hide opa with d5
    e "*Giọng run run* Anh biết em cũng đã tập luyện rất chăm chỉ để giữ dáng mà..."
    show opa with d5
    p "No no no! I just meant you're grown up."
    p "(I didn't know she was this sensitive about her weight!)"
    p "Fine I'll go with you..."
    show op5 with d5
    e "Yay đi thôi!"
    show opb with d5
    p "Did you just guilt me into coming?"
    hide opb with d5
    e "Duh! Anh nên hiểu em hơn thế chứ!"
    show opb with d5
    p "*Sighs*"

label shoot:
    $ e_love = 0
    play sound "audio/cash.mp3"
    scene expression ("shoot1.webp")
    with fade
    "3 giờ đau khổ sau..."
    e "Chắc em nên mua cho mình một bộ bikini mới!"
    show shoot1a with d5
    p "No! That's enough, I can barely carry what you've bought up to now."
    hide shoot1a with d5
    e "Được rồiiii, dù sao cũng muộn rồi, chắc mình nên về ăn tối."
    show shoot1a with d5
    p "Hallelujah!"
    show expression ("shoot2.webp")
    with d5
    e "Đi chơi với em đâu có tệ đến thế!"
    show shoot2a with d5
    p "No, but this is slavery."
    hide shoot2a with d5
    e "Im đi!"
    show shoot2a with d5
    p "(I didn't notice earlier, but isn't that outfit new? Why did she need to come shopping?)"
    p "(It does look really cute though, she's grown up into a fine woman.)"
    p "(I wonder what she looks like under-)"
    p "(Stop it, you haven't had these thoughts for years, don't start again, you can never be together it won't work.)"
    show expression ("shoot3.webp")
    with d5
    e "Aloooo, gọi trái đất, [p] ơi?"
    e "Anh bị sao vậy, tự dưng im lặng và làm mặt kỳ quái?"
    e "Anh vừa lạc vào xứ [p]land à?"
    show shoot3a with d5
    p "(Ah yes, [p]land, my imaginary world I used to think I could go to as a kid.)"
    p "(Looking back, it was clearly just a place my subconscious made up to cope with my trauma...)"

    menu:
        "Tôi đang ngắm em":
            p "Sorry I just realized you look beautiful in that outfit and was admiring you."
            e "Hahah được rồi vậy anh muốn gì?"
            e "Anh hiếm khi khen em trừ khi cần gì đó."
            show expression ("shoot4.webp")
            with d5
            $ e_love += 1

            p "No, I mean it."
            show expression ("shoot5.webp")
            with d5
            e "Awww, cảm ơn anh! Ý nghĩa lắm đó!"
        "Không có gì":


            p "Oh it's nothing don't worry."
            hide shoot3 with d5
            e "Được rồi nếu anh nói vậy..."

    scene shoot3a with d5
    p "Isn't that outfit new though? Why did you need to come shopping and get so much stuff if you have plenty of clothes already?"
    show shoot6a with d5
    e "Em muốn chắc chắn mình xinh đẹp khi đến trường!"
    e "Chúng ta sẽ có khởi đầu mới ở Walton, em muốn tạo ấn tượng tốt để không bị bắt nạt ở đó."
    show expression ("shoot6.webp")
    with d5
    e "Anh nhớ mọi người trêu em vì đôi mắt khác màu nhiều thế nào không..."
    show expression ("shoot7.webp")
    with d5
    p "They were just jealous of your eyes, yours are unique and beautiful while they were all normal!"
    p "Don't worry about it, you'll be alright and I'll help you make friends!"
    hide shoot7 with d5
    e "Cảm ơ-"

    "Coi chừng hắn có súng!"
    scene shoot8 with d3
    play music "audio/songs/shoot.mp3"
    show expression ("shoot9.webp")
    with flash

    p "(Not again.)"
    p "(This can't be happening again!)"
    p "(I was finally happy, why God!)"
    p "EMILY!!"

    play sound "audio/gunshot.wav"
    show expression ("shoot9.webp")
    with flash
    p "STOP!"
    play sound "audio/tick.mp3"
    show expression ("shoot10.webp")
    p "NOOOO!"
    hide expression ("shoot10.webp")
    with dissolve
    p "Emily get down!"
    hide expression ("shoot9.webp")
    with d3
    stop music fadeout 2.0
    e "..."
    p "(Hold on...)"
    p "(Nothing is moving.)"

    p "(I can still save Emily!)"
    show expression ("shoot101.webp")
    with d3
    p "(I have to be quick! who knows how long this will last!)"
    show expression ("shoot11.webp")
    with flash
    p "(Good luck walking after that one.)"

    show expression ("shoot13.webp")
    with d3
    p "(I guess now I wait.)"
    p "I hope I didn't push her too hard."
    p "(Why did a homeless man randomly attack us?)"
    p "(...)"
    p "(Hmmm.)"
    p "(There's no way she's aware of what's going on right now.)"
    menu:
        "Nhìn trộm":
            show expression ("shoot12.webp")
            with d5

            p "(Holy shit!)"
            p "(Am I sure I'm not dead, it sure feels like I'm in heaven!)"
            p "(I should put her clothes back on though, Who knows when time will start again.)"
            hide expression ("shoot12.webp")
            with d5
        "Đừng làm":
            p "(I shouldn't)"
    p "..."
    p "(This is taking a while.)"
    p "(What happens if I stay stuck like this?)"
    p "What if time never goes on again."
    play sound "audio/tick.mp3"
    p "(Wait... What was that feeling?)"

    show expression ("shoot14.webp")
    with dis
    e "AAAAAH!"
    p "Emily! Are you hurt? Are you ok?"
    show expression ("shoot15.webp")
    with d5
    Man "AHHHHHH!!! TÔI BỊ NÁT BÉT RỒI!!!"
    e "*nức nở* Sao mình lại ra nông nỗi này, mình thề là tên ngốc đó vừa bắn mình!"
    p "(I can't exactly explain to her that time stopped, she must already be overwhelmed right now!)"
    e "Tại sao chúng ta suýt bị bắn bởi một gã mặc khố!?"
    e "Hắn giấu súng ở đâu vậy??"
    show shoot15a with d5
    p "Don't worry, you're alright! I pushed you out of the way in time and knocked him out!"
    hide shoot15a with d5
    e "Nhưng em còn không cảm nhận được anh đẩy em và làm sao anh kịp hạ gục hắn!?"
    show shoot15a with d5
    p "You must be in shock, thats probably why you don't remember and uhh, I got lucky I guess?"
    show shoot15b with d3
    Man "Mày câm đi nhóc! Có đứa ỉa lên người tao lúc tao đang ngủ và đó là giọt nước tràn ly!"
    Man "Ồ, khoan đã. Ah chết tiệt, tao ỉa ra quần rồi..."
    Man "Và giờ tao bị đánh tơi tả..."
    hide shoot15b with d5
    p "(I'll just ignore him for now, he's not a threat anymore.)"
    p "It's alright Emily, you're safe now. Anyways, aren't you always bragging about how you never cry?"
    show expression ("shoot16.webp")
    with d5
    e "Hahah mày câm đi, chuyện này khác."
    show shoot16a with d5
    p "Tears are tears."
    hide shoot16a with d5
    e "Được rồi, em đã khóc, gọi cảnh sát đi kẻo gã bán khỏa thân lại cố giết chúng ta."


label Back_home:


    show expression ("return1.webp")
    with fade
    "Sau khi cảnh sát thẩm vấn."
    scene
    show expression ("returnn.webp")
    play sound "audio/door.mp3"

    n "Các con có ổn không?!"
    n "Jerry gọi cho mẹ và kể chuyện đã xảy ra."
    n "Ông ấy nói các con vẫn ổn, nhưng con biết ông cảnh sát trưởng đó đáng tin đến mức nào rồi..."
    show expression ("returnm.webp")
    hide expression ("returnj.webp")
    m "Ừm, ít nhất trông chúng vẫn ổn."
    m "Nếu gia đình mình sống sót qua đứa trẻ bị nguyền rủa, thì rõ ràng sống sót qua vài gã vô gia cư là chuyện nhỏ!"
    hide expression ("returnm.webp")
    n "Theo Jerry, đó là Chris Evans!"
    show expression ("return.webp")
    p "Geez, what happened to him?"
    hide expression ("return.webp")
    n "Fame, I guess."
    show expression ("return.webp")
    e "Don't worry, [p] saved me! He pushed me out of the way and knocked him out."
    show expression ("returnq.webp")
    m "(What?)"
    show expression ("returnj.webp")
    hide expression ("returnq.webp")
    j "Wow you were able to run at him and knock him out without being shot? That's amazing!"
    hide expression ("returnj.webp")
    p "(That would be pretty amazing, but how do I explain what actually happened?)"
    p "It's nothing, he only had 1 bullet anyways so his gun was useless afterwards!"
    "*the newscaster on in the background*" "His rifle was fully loaded but thankfully he only managed to fire one bullet."
    p "Uhh..."
    p "I got lucky?"
    hide expression ("return.webp")
    n "Whatever it was I'm just glad we're getting out of this town, I was worried sick!"
    n "This city really has fallen apart..."
    show expression ("return.webp")
    p "Thankfully its not every day we almost get shot by a famous hollywood actor!"
    show expression ("returnj.webp")
    hide expression ("returnq.webp")
    j "Alright, now that we know they're fine, lets go eat before dinner gets cold!"
    p "Perfect, I'm starving!"
    show expression ("favor.webp")
    e "Wait, [p]."
    e "Thank you for today, not just for helping me shop but you saved my life."
    show expression ("favor1.webp")
    e "I owe you a big one for that!"


    menu:
        "Xin ảnh khỏa thân":
            p "(I AM her knight in shining armor now, maybe she'd be willing?)"
            p "Well... you COULD pay me back somehow."
            show expression ("favore.webp")
            e "Really? How?"
            p "Well I couldn't help but notice your workouts have really been working for you."
            $ e_love -= 1

            p "If you send me some nudes I'd call us even."
            show expression ("favora.webp")
            e "What's wrong with you! In your dreams!"
            p "(I fucked up.)"
        "Được rồi, tôi sẽ nhớ điều đó":

            hide expression ("favor1.webp")
            e "Fair enough, we'll find something I can do for you eventually."
        "Đừng lo về chuyện đó":
            hide expression ("favor1.webp")
            $ e_love += 1

            p "Seeing you well and alive is more than enough payment for me."
            p "I've lost too many people in my life, I don't want to lose one of the people who matter most to me again."
            show expression ("favorh.webp")
            e "Thank you, I don't know what I would do without you."
            e "Besides rotting in a grave."
            show expression ("favore.webp")
            e "I'll still find a way to repay you one day though!"
            p "Hahah I'll hold you to that, but for now lets forget about it and eat."


    scene
    show expression ("din1.webp")
    with fade
    "After dinner."
    p "That was really good mom, thanks for dinner!"
    show expression ("din2.webp")
    n "Thank Jessie, she was the one who cooked today."
    show expression ("din3.webp")
    hide expression ("din2.webp")
    e "Wow I didn't know you cooked this well!"
    hide expression ("din3.webp")
    p "I expect nothing less from my little sister!"
    show expression ("din4.webp")
    j "Thanks guys, I never tried cooking before but I've watched enough Kitchen Nightmares to figure out what not to do."
    show expression ("din5.webp")
    m "Of course thats where you learned to cook."
    show expression ("din6.webp")
    e "Anyways, I had a long day today I'll go to sleep early tonight, goodnight everyone!"
    show expression ("din7.webp")
    j "And I have a little project to finish up!"
    n "Good luck sweetie!"
    j "Thanks!"
    show expression ("din8.webp")
    $ n_love = 0
    menu:
        "Đề nghị giúp rửa bát":
            $ n_love += 1

            p "I'll help you with the dishes tonight mom."
            show expression ("din9.webp")
            n "No there's no need, you had a big day and anyways Jessie cleaned most of them as she was cooking."
            n "Thank you though, I appreciate the offer."
            hide expression ("din9.webp")
            p "No problem, just tell me if you ever need help!"
        "Đi ngủ":


            p "I'll probably go to bed too, knocking out international superstars takes a toll on you!"
            show expression ("din9.webp")
            n "Alright goodnight son! Sweet dreams!"

    scene expression ("din10.webp")
    m "Wait, before you go I need to talk to you in my room."
    m "Meet me there in a few minutes, I'm gonna get ready for bed, so knock before coming in."
    show expression ("din11.webp")
    with dissolve
    p "Uhh okay."
    p "(I wonder what that's about.)"
    p "(She rarely ever lets me in her room.)"
    p "(I should probably get changed too then, she should be nearly ready by the time I'm done.)"
    $ m_love = 0
    scene
    show expression ("mqd.webp")
    with fade
    "A few minutes later."
    p "(Let's see what she wants.)"
    menu:
        "Bước vào":
            play sound "audio/door.mp3"
            show expression ("mqd2.webp")
            $ m_love -= 1

            m "What the fuck are you doing!"
            p "I'm sorry! I thought you'd be ready!"
            m "Haven't you ever heard of knocking?"
            m "Stare at me if you want but at least be polite about it!"

            m "Anyways..."
        "Gõ cửa":
            play sound "audio/knocking.wav"
            show expression ("mqd1.webp")
            $ m_love += 1

            p "Melanie?"
            m "Hold on I'm almost ready."
            "..."
            m "Come in!"
            play sound "audio/door.mp3"
            show expression ("mqd3.webp")
            with dissolve
            m "Thanks for coming, it's really important."



    show expression ("mqd4.webp")
    m "I wanted to ask you something."
    m "How did you actually manage to save Emily?"
    show expression ("mqd5.webp")
    hide expression ("mqd4.webp")
    p "I already told you I just go-"
    show expression ("mqd6.webp")
    hide expression ("mqd5.webp")
    m "If you tell me you just got lucky I'm gonna shove my foot so far up your ass it'll come out of your right eye socket."
    show expression ("mqd7.webp")
    p "Please don't..."
    hide expression ("mqd7.webp")
    m "Then tell me what actually happened."
    show expression ("mqd7.webp")
    p "Look I really just got lucky!"
    show expression ("mqd8.webp")
    hide expression ("mqd7.webp")
    m "You leave me no choice, here comes the foot!"
    show expression ("mqd9.webp")
    play sound "audio/tick.mp3"
    p "No stop!"
    show expression ("mqd10.webp")
    with dissolve
    p "Hold on did it just happen again?"
    p "Hellooooo, Melanie!"
    p "(No reaction huh.)"
    p "(Did it stop because I said stop?)"
    p "(Looking back that's how it happened last time.)"
    p "(And last time Emily didn't seem to remember anything either.)"
    p "(I've always admired how beautiful Melanie is this might be my only chance to peek.)"

    menu:
        "Nhìn trộm":

            show expression ("mqdp.webp")
            p "*Speechless*"
            p "(Whoever ends up dating her one day is gonna be the world's luckiest man.)"
            show expression ("mqdp1.webp")
            hide expression ("mqdp.webp")
            p "(I still don't understand how she's never had a boyfriend with a body as amazing as that.)"
            p "(She could easily get any man.)"
            p "(I shouldn't push my luck though.)"
            p "(I already feel guilty enough, I have to figure out a way to start time again.)"
        "Đừng làm":

            p "(She's gorgeous but I shouldn't, it wouldn't be right.)"
    scene
    show expression ("mqd10.webp")
    play sound "audio/tick.mp3"
    p "How did I turn it back on last time?"
    show expression ("mqd11.webp")
    p "(Oh crap, that feeling again!)"
    p "(Time is flowing again, maybe I have to say on to turn it back on?)"
    p "(That's the only thing now and before have in common...)"
    p "(Now where were we? Oh right, foot in the ass.)"
    show expression ("mqd12.webp")
    hide expression ("mqd11.webp")
    with dissolve
    m "Get over here you little shit!"
    show expression ("mqd13.webp")
    hide expression ("mqd12.webp")
    p "No wait!"
    p "I'll tell you soon, as soon as I can."
    show expression ("mqd5.webp")
    p "You wouldn't believe me even if I told you right now."
    p "And I don't even understand it myself, I don't wanna talk about it until I figure it out myself."
    show expression ("mqd4.webp")
    m "You'd be surprised what I might believe, but alright, just promise me if anything strange happens tonight you'll tell me."
    p "(What does she mean tonight?)"
    hide expression ("mqd4.webp")
    p "(I kinda know how to start and stop it now so I doubt anything will happen but we'll see I guess.)"
    p "I promise, if anything happens tonight I'll talk to you about it tomorrow."
    show expression ("mqd4.webp")
    m "Cảm ơn anh."
    m "You know I love you little bro, I'm just worried..."
    hide expression ("mqd4.webp")
    p "I love you too but I promise I'll tell you soon."
    p "I'll go sleep now, today has been strange."
    m "Hmph."
    p "Goodnight!"
    show expression ("mqd4.webp")
    m "Chúc ngủ ngon [p]."
    play sound "audio/door.mp3"
    scene
    show expression ("nightroom.webp")

    p "What a strange day."
    p "Where did this power come from, is it even mine?"
    p "If I can keep it a secret then I could probably do many things without any interference."
    p "I could rob banks, peek on girls, travel anywhere seemingly instantly."
    p "But is it alright if I used it that way?"
    show expression ("nightroom1.webp")
    p "Shouldn't I try to use it for the betterment of society?"
    p "I could become a real life superhero!"
    p "Instantman!"
    p "Nah that's lame."
    p "Timestopperboy!"
    p "That's even worse somehow."
    p "..."
    p "Melanie seems to be onto me somehow though, there's no way she knows exactly what's going on though right?"
    p "Unless... maybe she has powers too?"
    p "I seriously doubt it, I'm getting paranoid..."
    show expression ("nightroom2.webp")
    p "I'll just sleep on it and see what happens."
    p "It would do me some good to sleep well, with our big moving day tomorrow and school starting in 2 days."
    p "I'll need all the rest I can get."
    scene
    show expression ("black.webp")
    with fade
    " "
label First_norn_meeting:
    $ nornFirstMeeting = True
    $ nornsMet = True
    play music "audio/songs/norn.mp3"
    show nornsumm with fade

    "[p]..."
    "Breathe..."

    "Rise..."
    "Ascend..."
    p "(What is this?)"
    "Now open your eyes..."
    scene expression ("norn.webp")
    with flash

    p "(Where am I? Who are these women?)"
    show expression ("nornu.webp")
    with fade
    u "Hello..."
    u "Waiting for years..."
    p "*A feeling of peace washes over me*"
    p "(The presence of these 3 women gives me a sense of completeness, as if they filled a hole in my chest.)"
    p "(Her voice is like a gentle spring breeze flowing into my ears.)"
    p "(Although only half the words reach my ears.)"

    u "Urdi, Skuld, Verdandi..."
    u "When you were 4..."

    u "The power has always been within you..."
    show expression ("norns1.webp")
    with fade
    s "[e]'s eye..."
    s "We're watching..."

    hide expression ("norns1.webp")
    with fade
    u "We need you to become stronger..."

    u "help us..."
    u "change fate..."
    u "Goodbye..."
    stop music fadeout 5.0
    scene expression ("room1days.webp")
    with flash
    p "(What was that?...)"
    show expression ("room1day.webp")
    with dissolve
    n "[p] get ready the movers are here!"
    p "Yeah I'm getting up!"
    p "(I forgot about that...)"
    play sound "audio/truckdrive.mp3"
    show expression ("black.webp")
    with fade
    " "
    scene expression ("jbb1.webp")
    with fade
    p "(Ahh finally settled in.)"
    p "(I should probably talk to Melanie again, not right now though, for now I just wanna relax.)"

    show expression ("jbb2.webp")
    hide expression ("jbb1.webp")
    p "(I'll go see what the others are up to.)"
    show expression ("jbb3.webp")
    hide expression ("jbb2.webp")
    play sound "audio/door.mp3"
    p "(Are they all in their rooms?)"
    show expression ("jbb4.webp")
    hide expression ("jbb3.webp")
    p "(Oh there's Jessie!)"
    show expression ("jbb5.webp")
    hide expression ("jbb4.webp")
    j "Hey bro what's up!"
    show expression ("jbb6.webp")
    p "Nothing much, just walking around seeing what everyone's up to."
    hide expression ("jbb6.webp")
    j "Ahh, well Mom and Emily haven't finished unpacking yet and Melanie is out finding a new hairdresser."
    j "It's just you and me!"
    show expression ("jbb6.webp")
    p "And what are you up to?"
    show expression ("jbb9.webp")
    hide expression ("jbb6.webp")
    j "Just thinking about school tomorrow."
    j "I'm excited and a little nervous."
    hide expression ("jbb9.webp")
    j "Well, mostly excited."
    show expression ("jbb6.webp")
    p "I feel you"
    p "It'll be a lot of fun but we don't know what to expect."
    p "At least we'll have each other."
    show expression ("jbb7.webp")
    j "Yeah! What could go wrong with my big bro around!"
    hide expression ("jbb7.webp")
    p "Well you could almost get shot by Chris Evans."
    hide expression ("jbb6.webp")
    j "Almost, but you'd save me anyways so I'm not worried!"
    show expression ("jbb6.webp")
    p "For sure!"
    hide expression ("jbb6.webp")
    j "Oh hey!, I was reading online about Walton and I saw there was a beach near here!"
    j "I really wanna go there tonight, it'll feel good after all the heavy lifting we did today!"
    show expression ("jbb6.webp")
    p "You know, you're a great girl and all, but a toddler has a better sense of direction than you."
    p "Are you sure you'll be able to find it and get back home?"
    show expression ("jbb8.webp")
    j "No need to sugar coat it, that's why I wanted to ask you to come with me!"
    j "And because we haven't hung out in a while, I miss doing things with you!"
    $ j_love = 0
    menu:
        "Tôi sẽ đi cùng bạn!":
            $ j_love += 1

            hide expression ("jbb8.webp")
            p "You're right, it'll feel good after the long day we just had, and I wanted to hang out with you too anyways."
            show expression ("jbb10.webp")
            with dissolve
            j "Yay! Let's go now! Come on!"
            p "Alright let me just look up how to get there first."
            p "Oh it's only a couple streets away, we can walk there!"
            j "That's what I was saying!"
            j "Let's go before it's too late!"
            jump Jessie_Hot_Spring
        "Xin lỗi tôi bận":
            $ j_love -= 1

            p "Sorry I can't, I have to go talk to Melanie about something."
            show expression ("jbb11.webp")
            j "Oh ok, I understand..."

            j "But I was really hoping to go there today..."
            p "Alright I guess I can come if you really want."
            j "Thanks."



label Jessie_Hot_Spring:
    play music "audio/songs/romantic.mp3"
    play ambient "audio/waves.mp3"
    scene expression ("jhs1.webp")
    with fade
    j "Wow it's beautiful!"

    p "And there's no one here!"
    show expression ("jhs2.webp")
    j "Today is our lucky day!"
    j "Can you turn around? I'm gonna get changed."
    p "Right here?"
    show expression ("jhs3.webp")
    j "Well there's no changing rooms so I don't really have a choice."

    menu:
        "Đi tắm khỏa thân nào":
            jump Jessie_Hot_Spring_Nude
        "Ok":

            jump Jessie_Hot_Spring_Clothed



label Jessie_Hot_Spring_Nude:

    scene expression ("jhs2.webp")
    p "Well there's no one around, we might as well go in naked."
    show expression ("jhs4.webp")
    j "What?! We can't do that!"
    show expression ("jhs5.webp")
    p "Why not?"
    show expression ("jhs6.webp")
    j "Well I don't know... You're my brother it would be weird..."
    show expression ("jhs7.webp")
    p "It's only weird if you make it weird."
    p "Are you gonna make it weird?"
    hide expression ("jhs7.webp")
    j "Well no..."
    show expression ("jhs7.webp")
    p "Anyways like you said, I'm your brother, we used to take baths together it's nothing I haven't seen before!"
    show expression ("jhs8.webp")
    j "Well it's a little different from when we were kids but you have a point."
    j "I promise I won't make it weird then."
    show expression ("jhs9.webp")
    j "Can you just turn around while I undress? It's embarrassing..."

    menu:
        "Em không có gì phải ngại":
            scene expression ("jhs10.webp")
            $ j_love += 2

            p "You have nothing to be shy about!"
            p "You're one of the prettiest girls I know, you should be more confident!"

            show expression ("jhs11.webp")
            j "Awwn thank you, you really know how to make me feel good about myself."

            show expression ("jhs12.webp")
            p "I'm just saying it like it is."
            p "(She really does have an amazing body.)"
            p "(My little sis isn't so little anymore!)"
            j "It's getting kind of chilly, I'm going in."
            p "Ladies first"
        "Bạn làm mọi chuyện kỳ cục":
            scene expression ("jhs13.webp")
            p "Don't start making it weird already!"
            j "Ok... Sorry..."
            show expression ("jhs14.webp")
            " "
            show expression ("jhs15.webp")
            " "
            show expression ("jhs16.webp")
            " "
            show expression ("jhs17.webp")
            " "
            show expression ("jhs18.webp")
            " "
            j "It's getting kind of chilly, I'm going in."
            p "Ladies first."
        "Ok":

            scene expression ("jhs13.webp")
            $ j_love += 1

            p "Alright I'll turn around."
            j "Cảm ơn anh."
            show expression ("jhs12.webp")
            with fade
            p "Looking good sis!"
            j "Hahah thanks!"
            j "It's getting kind of chilly though, I'm going in."
            p "Ladies first."

label Jessie_Skinny_Dip:
    scene expression ("jhs19.webp")
    with fade
    j "This is for."
    show expression ("jhs20.webp")
    hide expression ("jhs19.webp")
    j "getting me naked you perv!"
    show expression ("jhs21.webp")
    j "Yay I win!"
    p "(It's ok, we both know who the real winner is right now.)"
    p "I surrender!"
    show expression ("jhs22.webp")
    with dissolve
    j "You were so right!"
    j "I've never felt so free!"
    show expression ("jhs23.webp")
    hide expression ("jhs22.webp")
    with dissolve
    p "Me neither, to be honest this is the first time I skinny dip too."
    p "I've always wanted to try it but never had an opportunity."
    show expression ("jhs24.webp")
    hide expression ("jhs23.webp")
    j "Well good thing we came!"
    j "We should do this more often, it feels amazing and I don't think many people come here!"
    p "(More opportunities to see her naked?)"
    p "(Count me in!)"
    show expression ("jhs25.webp")
    p "Yeah I'd love to!"
    p "There's an amazing view from here!"
    p "And I'm not just talking about the beach."
    show expression ("jhs26.webp")
    hide expression ("jhs25.webp")
    j "Shut up, you're the one making things weird now!"
    show expression ("jhs27.webp")
    p "Well it's not every day I get to see a beautiful girl skinny dipping."
    hide expression ("jhs27.webp")
    j "You really think so?"
    show expression ("jhs27.webp")
    p "Of course! You're perfect!"
    hide expression ("jhs27.webp")
    j "I don't know..."
    show expression ("jhs28.webp")
    with dissolve
    j "I used to be made fun of a lot because my legs and butt are too big..."
    p "(She's incredible, her ass is on another level.)"
    show expression ("jhs29.webp")
    p "If I'm being honest, you have one of the best asses I've ever seen."
    show expression ("jhs30.webp")
    hide expression ("jhs29.webp")
    p "Forget what people in Oakbrooke used to say about you, they gave us all a hard time for no reason."
    p "and now that we're here we don't have to deal with them anymore!"
    p "All that matters is us and the family, if others have it out for us we just have to ignore them."
    p "You're amazing and that's all you need to know."
    show expression ("jhs31.webp")
    j "Thank you, you just made me a lot less nervous about school tomorrow!"
    show expression ("jhs32.webp")
    hide expression ("jhs31.webp")
    j "I don't care if I don't even make friends, as long as I have you around I'll be happy!"
    scene expression ("jhs33.webp")
    with dissolve
    p "(Holy shit a naked hug!)"
    j "I'm glad I have you in my life, you always make me feel good about myself."
    p "(She's making me feel good in a way I shouldn't be feeling.)"
    p "I'm happy I have you in my life too."
    p "(If this lasts any longer I'm gonna-)"
    show expression ("jhs34.webp")
    with dissolve
    p "(Shit!)"
    p "Uhm I can explain."
    show expression ("jhs35.webp")
    hide expression ("jhs34.webp")
    j "No it's ok, I completely forgot we were naked for a second."
    j "and I didn't know I had that effect on you..."
    show expression ("jhs36.webp")
    p "(Shit it's not just half-shaft, its a full blown erection."
    hide expression ("jhs36.webp")
    j "Anyways it's time to go, they're gonna be wondering where we went off to if we stay too long!"
    p "Yeah you're right."
    p "(Did I just ruin the moment.)"
    show expression ("jhs37.webp")
    hide expression ("jhs36.webp")
    j "Let's come back sometime though and do it again!"
    j "I really enjoyed our time together!"
    p "Yeah, me too!"
    p "(I'm relieved, seems like it didn't bother her too much.)"
    stop ambient fadeout 3.0
    stop music fadeout 3.0

    show expression ("black.webp")
    with fade
    $ renpy.end_replay()
    jump Melanie_Talk





label Jessie_Hot_Spring_Clothed:
    $ Jessie_path = False
    play ambient "audio/waves.mp3"
    scene expression ("jhs38.webp")
    with fade
    j "I'm ready!"
    j "Now it's your turn to get changed!"
    show expression ("jhs39.webp")
    p "Don't worry about it I've got my swimsuit under my shorts."
    show expression ("jhs40.webp")
    with fade
    "10 minutes later"

    p "So what were you saying earlier about being nervous for school?"
    show expression ("jhs41.webp")
    hide expression ("jhs40.webp")
    j "Oh its nothing bad!"
    j "It's just that back in Oakbrooke I had trouble making friends so I'm scared it'll be the same thing in Walton."
    show expression ("jhs42.webp")
    p "Don't worry about that!"
    p "Most people in Oakbrooke were assholes."
    p "You're a great girl, I'm sure plenty of people here will want to be friends with you!"
    hide expression ("jhs42.webp")
    j "Thank you I really hope so!"
    show expression ("black.webp")
    hide expression ("jhs41.webp")
    show expression ("jhs41.webp")
    with fade
    j "It's getting kind of late, we should head back before they start worrying about us."
    show expression ("jhs42.webp")
    p "You're right, anyways we need to get to bed early to start school on the right foot tomorrow."
    p "(It feels like I missed an opportunity here...)"
    stop ambient fadeout 3.0
    $ renpy.end_replay()

label Melanie_Talk:
    scene expression ("mt.webp")
    with fade

    p "(That was a long day.)"
    p "(Everyone was already asleep by the time I got back so I'll have to talk to Melanie tomorrow I guess.)"
    p "(Hopefully I don't get anymore weird dreams ton-)"
    show expression ("mt1.webp")
    "Breathe..."
    "Rise..."
    "Ascend..."
    p "*Startled* What?!"
    show expression ("mt2.webp")
    with dissolve
    play sound "audio/door.mp3"
    m "So you've seen them then..."
    p "(Oh it's just Melanie...)"
    play music "audio/songs/melanie.mp3" fadein 1.0
    show expression ("mt3.webp")
    with dissolve
    p "How did you know about that?"
    show expression ("mt4.webp")
    hide expression ("mt1.webp")
    hide expression ("mt2.webp")
    m "You think you're the only one who's seen them?"
    m "Why do you think I told you to tell me if anything weird happens?"
    hide expression ("mt4.webp")
    p "(Where do I even begin?)"
    p "Who are they?"
    show expression ("mt4.webp")
    m "I probably don't know much more than you."
    m "I saw them a few years back and never again since then but the memory is still fresh in my mind like I can't forget."
    m "As far as I know, we're the only 2 in the family who've seen them."
    hide expression ("mt4.webp")
    p "Did you understand anything they were saying?"
    p "When I saw them I could only hear a few words here and there."
    show expression ("mt4.webp")
    m "Not really, I could only hear like 1 word out of 10."
    m "But I remember every word like if I just talked to them."
    m "One of the words was your name."
    hide expression ("mt4.webp")
    p "Me?"
    show expression ("mt4.webp")
    m "Yup."
    m "From what I could piece together, it seemed like you have some sort of power that they needed to change fate."
    m "How about you?"
    hide expression ("mt4.webp")
    p "They mentioned some sort of power being within me, and how I need to get stronger because I'm weak right now."
    show expression ("mt5.webp")
    m "Hah! So they know you pretty well!"
    show expression ("mt6.webp")
    hide expression ("mt5.webp")
    p "Ha ha! Well actually they did mention something to that effect."
    show expression ("mt4.webp")
    hide expression ("mt6.webp")
    m "Like what?"
    hide expression ("mt4.webp")
    p "I remember them saying \"We're watching\"."
    show expression ("mt4.webp")
    m "Did they say anything before or after that?"
    hide expression ("mt4.webp")
    p "Hmmm."
    p "(Now that I think about it, they did mention Emily's eye.)"
    p "(Is that how they watch us?)"
    p "They said something about Emily's eye."
    show expression ("mt7.webp")
    hide expression ("mt3.webp")
    m "No..."
    " "
    m "It can't be..."
    m "Their eyes..."
    show expression ("mt8.webp")
    hide expression ("mt4.webp")
    m "Did they look like Emily's blue eye to you..?"
    show expression ("mt3.webp")
    hide expression ("mt7.webp")
    p "Oh crap."
    p "They did."
    show expression ("mt7.webp")
    hide expression ("mt3.webp")
    m "I had a feeling..."
    hide expression ("mt7.webp")
    m "It's getting late we should continue this discussion tomorrow."
    m "We need to do some research before we jump to conclusions."
    m "Meet me at the library after our first day of school tomorrow."
    show expression ("mt3.webp")
    p "Why don't we just use the internet like normal people?"
    show expression ("mt9.webp")
    hide expression ("mt3.webp")
    m "First of all, you're not normal."
    show expression ("mt10.webp")

    p "Ouch... Well true I guess."
    show expression ("mt11.webp")

    m "And secondly, I heard the library here has a lot of books about legends and myths, all of Walton is obssessed with them actually."
    hide expression ("mt11.webp")
    hide expression ("mt.webp")
    p "Ahhh, a town of weirdos."
    hide expression ("mt10.webp")
    m "Like you're one to talk..."
    m "Just meet me there as soon as you finish and we'll see what you can dig up."
    show expression ("mt12.webp")
    p "Don't you mean we?"
    hide expression ("mt12.webp")
    m "No."
    show expression ("mt12.webp")
    p "But you-"
    hide expression ("mt12.webp")
    m "No."
    m "You know I suck with books."
    show expression ("mt12.webp")
    p "Whatever I'll meet you there."
    hide expression ("mt12.webp")
    m "Good, and if ever you're late, my foot is always prepared to be shoved up your rectum, so it's in your best interest to be punctual for once."
    show expression ("mt13.webp")
    m "Goodnight bro! Love you!"
    p "You too..."
    play sound "audio/door.mp3"
    stop music fadeout 3.0
    show expression ("mt.webp")
    with dissolve

    p "(I'll never get used to how she can go from threatening my precious, virgin ass to telling me she loves me in a blink of an eye...)"
    p "(Anyways I've got another big day coming up I better rest up.)"

    scene expression ("mbbm.webp")
    with fade

    p "(No strange dreams? Perfect, I've got enough on my plate for the day with school starting.)"
    show expression ("mbb.webp")
    with dissolve
    p "(I should try limiting how much I use my powers for now, who knows if they have any side effects.)"
    p "(I guess I can start my day like normal!)"

    p "*Takes in a deep breath*"
    p "(Nevermind... something's burning in the house...)"
    play sound "audio/door.mp3"
    show expression ("mbb1.webp")
    with dissolve
    p "Mom?"
    show expression ("mbb2.webp")

    p "Mom!"
    scene expression ("mbb3.webp")
    n "Huh? What? What time is it?"
    show expression ("mbb4.webp")
    p "Don't worry I'm the first one up."
    p "I smelled something burning and came to see what was happening."
    hide expression ("mbb4.webp")
    n "Oh dear... I guess I fell asleep while making breakfast."
    show expression ("mbb4.webp")
    p "That's not like you, what's going on?"
    show expression ("mbb5.webp")
    with dissolve
    n "Moving was really exhausting..."
    show expression ("mbb6.webp")
    p "It was exhausting for all of us but you went to sleep pretty early last night, how are you still so tired."
    hide expression ("mbb6.webp")
    n "It's nothing..."
    $ Natalie_flirt = False
    $ Natalie_encourage = False
    menu:
        "Ép trả lời":
            scene expression ("mbb6.webp")
            $ n_love += 1

            p "You know if something's bothering you, you can tell me?"
            p "You're always there for us when we need you."
            p "Let me be here for you at least this once."

            show expression ("mbb7.webp")
            n "You're right, thank you..."
            show expression ("mbb8.webp")
            hide expression ("mbb7.webp")
            n "But I don't wanna burden you with my issues."
            hide expression ("mbb8.webp")
            p "Don't worry, I wanna help!"
            show expression ("mbb8.webp")
            n "Alright then..."
            show expression ("mbb9.webp")
            hide expression ("mbb8.webp")
            n "Most of my time in my adult life up to now has been spent working and taking care of you and the girls."
            n "Which I've always loved doing, don't get me wrong!"
            show expression ("mbb10.webp")
            n "But I've never had time to date and I'm getting really lonely..."
            n "It's getting really bad and it's been keeping me up at night..."
            show expression ("mbb11.webp")
            hide expression ("mbb10.webp")
            p "(I've seen her as a mom ever since I've lived with her, it never dawned on me she was also a regular adult who needs love and attention from a man...)"
            p "I'm sorry mom I had no idea..."
            p "But you know we're all a lot older now, we can take care of ourselves."
            p "If there was ever a time to start dating, it's now."
            p "Moving here is a fresh start for all of us, including you."
            hide expression ("mbb11.webp")
            n "You're right, but I'm getting so old, my options are so limited in dating and I don't look as good as I once did."
            n "It'll be hard to find a good person, and even harder to find a good person who'll want me..."
            n "I'm starting to sag everywhere!"

            menu:
                "Khen cô ấy":
                    $ Natalie_flirt = True
                    scene expression ("mbb11.webp")
                    $ n_love += 1

                    p "I seriously doubt it."
                    p "Finding a good person will be hard, but once you find one, they'd have to be deaf and blind to not want you!"
                    p "You're an amazing person, you're incredibly attractive and you haven't aged in a decade!"
                    p "If you weren't my mom I'd have probably already tried hitting on you."
                    show expression ("mbb12.webp")

                    n "Oh my! Do you really mean it?"
                    show expression ("mbb13.webp")
                    p "I do, I'll lowkey be jealous of whoever is lucky enough to be with you."
                    hide expression ("mbb13.webp")
                    n "You're just saying that to make me feel better."
                    show expression ("mbb13.webp")

                    p "(Now I see where Jessie might get her confidence issues from, her and mom are eerily similar.)"
                    p "I'm not just saying that, I really mean it."
                    show expression ("mbb14.webp")
                    n "Thank you, I'll be lucky if I can get a man half as nice and handsome as you."
                    p "(Is she saying what I think she's saying?)"
                    p "(Maybe I should flirt subtly with her every now and then and see how she takes it.)"
                "Động viên cô ấy":
                    $ Natalie_encourage = True
                    p "Don't forget about the saying \"There's pleny of fish in the sea\"."
                    p "I have no doubt in my mind that you'll find someone who's good for you!"
                    n "Thank you son, I appreciate it."
            scene expression ("mbb15.webp")
            p "I'm sure your issues will be resolved soon, any guy you ask on a date would say yes."
            p "Literally anyone."
            show expression ("mbb16.webp")
            n "Thank you for this, I really needed it!"
            hide expression ("mbb16.webp")
            p "If you ever want to talk more, I always have time for you!"
            show expression ("mbb16.webp")
            n "I'll come to you if ever I need to then!"
            hide expression ("mbb16.webp")
            p "Perfect!"
        "Chấp nhận câu trả lời":
            show expression ("mbb16.webp")
            p "Alright then, take care of yourself!"
            show expression ("mbb15.webp")
            n "I will!"

    show expression ("mbb17.webp")
    with dissolve
    p "Anyways since breakfast is burnt, I'll grab something to eat on my way to school."
    show expression ("mbb18.webp")
    n "Sorry again about that!"
    scene expression ("mbb19.webp")
    with dissolve
    p "Don't worry it's alright, you should go back to bed and rest up, you don't start working again for another week."
    show expression ("mbb20.webp")
    n "I will, I'll just leave a note telling the girls to pick up some food on the way to school in case you don't cross paths before leaving."
    hide expression ("mbb20.webp")
    p "Sounds good, anyways I'll probably go early so I can check out the school a bit before classes begin."
    p "See you later!"
    n "Good luck sweetie!"
    scene expression ("cm1.webp")
    with fade
    play ambient "audio/forestfield.mp3" fadein 2.0
    p "(Man, I could get used to this!)"
    p "(Half of the walk to school is practically completely nature.)"
    show expression ("cm2.webp")
    with dissolve
    p "(It's a nice change of pace from where we were before, I was getting tired of being surrounded by the same buildings all the time.)"
    show expression ("cm3.webp")
    with dissolve
    p "(who's that girl? Is she alright?)"

    p "(She's got a pretty cute ass.)"
    p "(Should I help her)"

    menu:
        "Nhìn chằm chằm":

            scene expression ("cm4.webp")
            $ c_love -= 1

            g "When you're done staring at my ass, could you give me a hand?"
            p "(Crap she caught me.)"
            show expression ("cm5.webp")
            p "How did you even know I was there?"
            show expression ("cm6.webp")
            g "I have ears you know."
            show expression ("cm7.webp")
            g "Forget it, I got them all."
        "Giúp đỡ":
            show expression ("cm6.webp")
            $ c_love += 1

            p "Hey! Need any help?"

            show expression ("cm7.webp")
            g "No I'm fine but thank you!"

    play music "audio/songs/introvert.mp3"
    scene expression ("cm8.webp")
    with dissolve
    g "You new around here?"
    show expression ("cm9.webp")
    p "Yeah how'd you know?"
    hide expression ("cm9.webp")
    g "There's only one school in town, I'd have recognized you."
    show expression ("cm9.webp")
    p "Good point, good point."

    p "How did your things end up on the ground though?"
    p "Are you ok?"
    hide expression ("cm9.webp")
    g "Every town has its share of assholes."
    show expression ("cm10.webp")
    g "*Sighs* {size=-20}You'll learn that soon enough...{/size}"
    g "Don't worry about me, I'm used to it..."
    menu:
        "Hỏi cô ấy một cách quyến rũ":

            scene expression ("cm8.webp")
            $ c_love -= 1

            p "Why would anyone want to pick on a cute girl like you?"
            show expression ("cm9.webp")
            g "Flattery won't get you anywhere new guy."
            show expression ("cm10.webp")
            g "People just don't like me around here."
            hide expression ("cm10.webp")
            g "My name's Chloe by the way, {size=-20} not that you even bothered to ask...{/size}"
        "Hỏi cô ấy một cách chân thành":
            scene expression ("cm8.webp")
            $ c_love += 1

            p "Why do people treat you so badly?"
            show expression ("cm10.webp")
            g "Phức tạp lắm..."
            show expression ("cm11.webp")
            p "I've got time."
            show expression ("cm8.webp")
            hide expression ("cm11.webp")
            g "You'll know soon enough."
            hide expression ("cm8.webp")
            g "It's a small town, word gets around..."
            show expression ("cm9.webp")
            p "Alright, it's ok if you'd rather not talk about it."
            show expression ("cm8.webp")
            g "{size=-20}Thanks{/size}"
            p "(She seems to be having a tough time, maybe if I find out what's wrong I can help her?)"
            scene expression ("cm12.webp")
            with dissolve
            p "What's your name by the way?"
            show expression ("cm13.webp")
            c "Chloe"
    scene expression ("cm13.webp")
    $ cmet = True
    $ chloeMet = True
    c "If you wanna fit in around here, stay away from me..."
    c "Everyone will lose respect for you if they see me with you."
    show expression ("cm12.webp")
    p "Thanks for the advice but I don't think I'll be taking it."
    show expression ("cm14.webp")
    c "Oh well..."
    c "It's your reputation on the line, not mine..."
    show expression ("cm15.webp")
    p "Can I at least walk with you the rest of the way to school?"
    hide expression ("cm15.webp")
    c "No, I have a call to make so I'll be staying here a while."
    show expression ("cm15.webp")
    p "See you in school then!"
    hide expression ("cm15.webp")
    c "Right..."
    show expression ("cm16.webp")
    stop music fadeout 3.0
    p "(She's a tough one to talk to!)"
    p "(She seems like a nice girl deep down though...)"
    p "(Pushing me away to spare my reputation...)"
    p "(I need to find out more about her, why is she like this?)"
    p "(Hopefully I'll see her around again.)"
    stop ambient fadeout 2.0
    play music "audio/songs/school.mp3"
    show expression ("tamiameet.webp")
    with fade
    p "Woah this school's bigger than I thought!"
    "Woman" "Well we are the only school in town, we need to be big to accomodate everyone!"
    show expression ("tamiameet3.webp")
    with dissolve
    p "(Who is this woman?)"
    p "(Has she been following me for a while?)"
    p "(I should probably stop thinking out loud...)"
    show expression ("tamiameet2.webp")
    with dissolve
    hide expression ("tamiameet.webp")
    "Woman" "Oh sorry, you must not know who I am silly me!"
    t "I'm Tamia Stevens, I'm the Vice-Principal of the school!"
    $ tmet = True
    hide expression ("tamiameet2.webp")
    with dissolve
    p "Ahh nice to meet you Mrs. Stevens!"
    p "(Isn't she a little young to be VP? Aren't VP's generally pretty old?)"
    show expression ("tamiameet4.webp")
    t "Hahah it's Miss, and anyways you can call me Tamia, I don't feel comfortable being called miss."
    hide expression ("tamiameet4.webp")
    p "Sounds good, I'm [p] by the way!"
    show expression ("tamiameet1.webp")
    t "Nice to meet you [p]!"
    show expression ("tamiameet4.webp")
    hide expression ("tamiameet1.webp")
    t "We don't get new students often so when I saw you come in I figured I'd come and greet you!"
    hide expression ("tamiameet4.webp")
    p "Oh well thank you! I came in a little early to see what the school is like, I hope you don't mind."
    show expression ("tamiameet1.webp")
    t "No that's no problem at all! The school is always open to its students."
    show expression ("tamiameet5.webp")
    t "I can give you a tour if you want."

    $ t_love = 0
    menu:
        "Chắc chắn!":
            scene expression ("tamiameet6.webp")
            $ t_love += 1

            p "That would be a big help actually, thank you!"
            show expression ("tamiameet5.webp")
            t "No problem!"
            t "Let's start with the basic shape of the school, the main hallways as you can see form a square and are the same on all 3 floors."
            t "It's very practical for getting around."
            show expression ("tamiameet7.webp")
            with dissolve
            " "
            show expression ("tamiameet8.webp")
            with fade
            play sound "audio/door.mp3"
            t "Over here we have the school gym."
            t "Any and all gym classes are taken here and the changing rooms are just outside to the right."
            show expression ("tamiameet9.webp")
            with dissolve
            " "
            show expression ("tamiameet10.webp")
            with fade
            play sound "audio/door.mp3"
            t "Over here we have the cafeteria."
            t "If I'm being honest, the food here is terrible and the kitchen isn't even open half the time so don't rely on it."
            t "I'm trying to change that but the principal doesn't seem to care."
            show expression ("tamiameet11.webp")
            with dissolve
            p "(Doesn't seem like she and the principal get along much, I wonder why.)"
            show expression ("tamiameet12.webp")
            with fade
            play sound "audio/door.mp3"
            t "Over here is the school pool"
            t "It's open 24/7 for students so if ever you want to come and swim you can!"
            show expression ("tamiameet13.webp")
            with fade
            play sound "audio/door.mp3"
            t "Last but not least, here is your classroom!"
        "Không, không sao":



            p "Thanks for the offer but I'm ok, could you just show me where my class is?"
            t "Yes no problem, it's right here down the hall!"
            show expression ("tamiameet13.webp")
            with fade
            play sound "audio/door.mp3"
            t "Here it is!"
    scene expression ("tamiameet14.webp")
    with dissolve
    t "You'll see that most people are pretty friendly around here!"
    t "I'm not gonna lie, we have our bad apples like any school but in general people are friendly enough."
    show expression ("tamiameet15.webp")
    p "That's good to hear! I met a girl on my way here who seemed to have a tough time making friends in Walton."
    scene expression ("tamiameet16.webp")
    t "Did you catch her name by any chance?"
    show expression ("tamiameet17.webp")
    p "Yeah her name was Chloe."
    stop music fadeout 2.0
    show expression ("tamiameet18.webp")
    hide expression ("tamiameet17.webp")
    t "As I thought..."
    hide expression ("tamiameet18.webp")
    t "While people are friendly in general, a lot of people are scared of her..."
    show expression ("tamiameet17.webp")
    p "How come? She seemed alright to me?"
    hide expression ("tamiameet17.webp")
    play music "audio/songs/triste.mp3"
    t "I don't like gossipping, especially not about students but you're gonna hear all sorts of things so I might as well tell you myself..."
    t "8 years ago, she killed her father."
    show expression ("tamiameet17.webp")
    p "(What?!)"
    p "That's crazy, why though?"
    hide expression ("tamiameet17.webp")
    t "That's the thing, the case was incredibly hush-hush. The only reason anyone knows is because we live in a small town and word got around..."
    t "Chloe doesn't talk about it to anyone, so the rumors get worse every year, some say she did it by accident and others say she skinned her father alive..."
    t "I doubt any of the bad rumors are true though, I've known Chloe for a long time and while she doesn't like to talk to people, I've seen her behaviour, she is a kind girl."
    t "A few years ago she found an injured squirrel and took the time to bring it to the vet so they could save its life. That's just one of many things."
    t "Some people say she's compensating for her murder but that doesn't seem like something a murderer would do..."
    t "Anyways, if you could be nice to her I'd really appreciate it, she's been surrounded by the same people all her life, having new people in town is a good opportunity to show her not everyone is bad."
    show expression ("tamiameet17.webp")
    p "(Wow, I knew there'd be some kind of problem in her life but I was not expecting this!)"
    p "Don't worry, I have no intention of being mean to her."
    p "She seems like an interesting girl so I'd like to at least try talking to her."
    p "I went through some trauma too when I was younger, if anyone is in any position to help, it might be me."
    show expression ("tamiameet14.webp")
    t "I'm sorry about that but thank you! I appreciate it a lot!"
    stop music fadeout 2.0
    t "Well on that note, I'll be on my way!"
    t "If you have any questions, feel free to ask!"
    menu:
        "Không, tôi ổn":
            t "Alright then I'll see you around [p]!"
            t "Good luck on your first day!"
            scene expression ("tamiameet15.webp")
            p "Thanks!"
        "Cảm ơn":
            $ t_love += 1

            scene expression ("tamiameet15.webp")
            p "I'm alright but thank you for helping me get around and for talking to me!"
            show expression ("tamiameet14.webp")
            t "No problem, If ever you need anything, you can come see me!"
            hide expression ("tamiameet14.webp")
            p "I will!"
        "Sao bạn lại độc thân":

            $ t_love += 2

            scene expression ("tamiameet15.webp")
            p "How is a beautiful girl like you a Ms and not a Mrs?"
            show expression ("tamiameet19.webp")
            t "I don't think flirting with the VP is such a good idea..."
            t "But I'll let it slide this once because you're new."
            t "And because I liked it."
            t "Have a nice day!"
            p "(That was a ballsy move [p], thank god she took it well.)"
        "Muốn làm tình không?":

            scene expression ("tamiameet15.webp")
            p "Muốn làm tình không?"

            " "
            show expression ("tamiameet20.webp")
            with flash
            " "
            show expression ("black.webp")
            with fade

            play sound "audio/you_died.mp3" noloop
            "YOU DIED."
            "Did you think it was gonna be that easy?"
            "I'll let it slide this time."
            "But think before you act next time."
    play sound "audio/door.mp3"
    scene expression ("class.webp")
    with dissolve
    p "(Alright I guess I'm the first one in!)"
    p "(Let's wait and see what kind of people are in my class.)"
    show expression ("class1.webp")
    p "(Someone's coming in! That didn't take long.)"
    show expression ("class2.webp")
    with dissolve
    p "Emily?"
    show expression ("class3.webp")
    with dissolve
    e "Oh hey [p]! You're in my class?"
    p "I guess so, I didn't know you were coming early too?"
    scene expression ("class4.webp")
    with dissolve
    e "Yes, I saw the burnt pancakes in the garbage this morning and figured I'd just skip breakfast and come to school."
    e "I was hoping to see you on my way to class to wish you luck."
    e "I didn't know we'd be in the same class though!"
    show expression ("class5.webp")
    p "Yeah we got pretty lucky! This should make things easier if ever we can't make friends."
    hide expression ("class5.webp")
    e "Exactly!"
    e "But if ever we get group projects lets try to do them with different people."
    e "It's a great opportunity to make friends!"
    show expression ("class5.webp")
    p "What if I get stuck with some weirdo?"
    show expression ("class6.webp")
    with dissolve
    e "You ARE the weirdo, humble yourself."
    show expression ("class7.webp")
    with dissolve
    p "(Hold on Chloe is in my class!)"
    show expression ("class8.webp")
    with dissolve
    p "(Based on what I've heard, no one will want to be with her for projects, this could be my chance to get to know her better.)"
    scene expression ("class5.webp")
    p "That's a good idea, we can do that if ever we have group work."
    show expression ("class9.webp")
    e "I knew you'd come around, no one is ever gonna replace you if that's what you're worried about."
    p "Wha- I-"
    e "I'm messing with you."
    p "(She's playing me like a fiddle...)"
    scene expression ("class10.webp")
    with fade
    play sound "audio/door.mp3"
    p "-and that's why the inventor of the pringles can was buried in one."
    show expression ("class11.webp")
    with dissolve
    e "Oh! shut up, the teacher is here."
    show expression ("class12.webp")
    with dissolve
    play music "audio/songs/north.mp3" fadein 2.0
    p "(I was hoping for a hot milf, well at least he seems nice.)"
    mf "Hey guys! Nice to meet you all, I'm Mr. Fickles and I'll be your teacher for the year."
    show expression ("class13.webp")
    with dissolve
    mf "Let's make this a good one and enjoy our time together."
    p "(Oh he might be a laid-back teacher, that'd be ni-)"
    stop music
    play sound "audio/impact.wav"
    show expression ("class14.webp")
    with flash


    mf "THROW THAT FUCKING GUM OUT BEFORE I RIP YOUR GODDAMN TEETH OUT AND THROW THEM AT YOU LIKE DARTS!!"
    p "(Oh god, this'll be quite a year...)"
    scene expression ("class15.webp")
    with fade
    play sound "audio/school_bell.wav"
    mf "Thank you for the wonderful day everyone, I look forward to seeing you again!"
    show expression ("class16.webp")
    e "Yo [p], wanna go check out the town with me before going home?"
    show expression ("class17.webp")
    hide expression ("class16.webp")
    p "I'd love to but I promised Melanie I'd meet her at the library as soon as I finished."
    p "Can we reschedule to tomorrow?"
    show expression ("class18.webp")
    with dissolve
    hide expression ("class17.webp")
    e "Since when does Melanie read?"
    show expression ("class19.webp")
    with dissolve
    hide expression ("class18.webp")
    p "Why do you think she needs me there?"
    show expression ("class20.webp")
    hide expression ("class19.webp")
    e "Touché."
    show expression ("class21.webp")
    hide expression ("class20.webp")
    e "Well this is strange but I'll allow her to have you for the night, but she better return you by tomorrow!"
    show expression ("class22.webp")
    hide expression ("class21.webp")
    p "What am I? A car you're sharing?"
    show expression ("class23.webp")
    e "No, that would imply we're riding you silly."

    menu:
        "Tôi không phiền":
            scene expression ("class24.webp")
            with dissolve
            $ e_love += 1

            p "I'm fine with that."
            show expression ("class25.webp")
            e "Wha- I- Uhhh..."
            show expression ("class26.webp")
            p "Flustered are we?"
            hide expression ("class26.webp")
            e "That was not the response I was expecting."
            show expression ("class27.webp")
            hide expression ("class25.webp")
            p "There's probably a lot more about me you wouldn't expect."
            show expression ("class28.webp")
            hide expression ("class27.webp")
            e "Mhmm, like what?"
            menu:
                "Khoe về bản thân":
                    scene expression ("class28.webp")
                    $ e_love -= 1

                    p "My massive monster cock!"

                    show expression ("class27.webp")
                    e "Okayyyyy, you've gone too far."
                "Đùa để giảm căng thẳng":

                    scene expression ("class28.webp")
                    $ e_love += 1

                    p "I can speak Latvian."

                    show expression ("class29.webp")
                    e "What the fuck? Since when?"
                    show expression ("class30.webp")
                    p "Kādu dienu es tevi tik smagi izdrāzīšu."
                    hide expression ("class30.webp")
        "*Tránh*":
            p "Alrighty then."
    e "Okayyy, I'll be on my way, don't get to lonely without me!"
    e "Be careful on your way home bro."
    p "I will, you too!"

    scene expression ("class31.webp")
    with dissolve
    e "Don't worry about me, I got some pepper spray yesterday just in case!"
    e "See ya at home!"
    show expression ("class32.webp")
    with dissolve
    play sound "audio/door.mp3"
    " "
    play music "audio/songs/north.mp3" fadein 2.0
    mf "Hey! [p] right? Could I talk to you for a second?"
    show expression ("class33.webp")
    with dissolve
    hide expression ("class32.webp")
    p "(Is he about to yell at me for something dumb.)"
    p "Yes, what's up sir?"
    show expression ("class34.webp")
    hide expression ("class31.webp")
    mf "I heard you were going down to the library."
    mf "You seem like a good kid, could you bring this bag to my boss, he usually spends his evenings in the library."
    hide expression ("class34.webp")
    p "Um, sure I guess? The principal right? What does he look like?"
    show expression ("class35.webp")
    with dissolve
    mf "Not the principal exactly... But you'll recognize him easily, he has an eyepatch."
    hide expression ("class35.webp")
    with dissolve
    p "Alright I'll bring it right away then."
    show expression ("class36.webp")
    with dissolve
    mf "Thank you! I knew you were a smart kid the second I saw you!"

    p "(This feels weird... I don't really have a choice though if I don't wanna get yelled at, and anyways, it might help me get on his good side.)"
    p "Haha thank you sir, I hope you enjoy the rest of your day."
    show expression ("class37.webp")
    with dissolve
    mf "You too [p]."
    show expression ("class32.webp")
    p "(I gotta go quick before Melanie kicks my ass.)"

    scene expression ("library.webp")
    play sound "audio/door.mp3"
    p "(This place is empty... People must not read too much around here.)"
    p "(This should make my job easier, I'm guessing that's him."
    show expression ("library1.webp")
    p "Hi sir, sorry to bother you but [mf] asked me to bring this you."
    show expression ("library2.webp")
    hide expression ("library.webp")
    " "
    show expression ("library3.webp")
    b "Thanks..."
    show expression ("library4.webp")
    p "Have a nice day."

    p "(He doesn't like to talk I guess...)"
    stop music fadeout 2.0
    m "Psssst."
    scene expression ("library5.webp")
    p "(Oh there she is!)"
    show expression ("library6.webp")
    hide expression ("library5.webp")
    m "Finally, we can start!"
    show expression ("library7.webp")
    hide expression ("library6.webp")
    play music "audio/songs/chill_indie.mp3" fadein 3.0
    m "I was thinking, we could start by looking through mythology books' table of contents and look for anything related to magic eyes, since the 3 women we saw might be the reason for Emily's heterochromaia."
    show expression ("library8.webp")
    p "God that'll take forever."
    show expression ("library9.webp")
    m "Well if you have a better idea or remember anything else that could help spit it out!"
    m "I was planning on helping you look after all so don't start being annoying!"
    hide expression ("library9.webp")
    p "I don't know, they were naked?"
    show expression ("library9.webp")
    m "You do know that like half the women in mythology are naked?"
    hide expression ("library9.webp")
    p "Fine, we'll try your way..."
    show expression ("library10.webp")
    m "Here, start with this book, it looks fancy."
    show expression ("black.webp")
    with fade
    "30 minutes later."
    show expression ("library11.webp")
    p "(God this is taking forever...)"
    p "(Oh shit! I was so busy with the book that I didn't realize I had such a good view of her cleavage!)"
    show expression ("library12.webp")
    p "(I'm never gonna get tired of seeing those.)"
    show expression ("library13.webp")
    p "(I just wish she'd let me do more than just look at them.)"
    m "Are you in [p]land or just obssessed with my tits?"
    menu:
        "[p]land":
            scene expression ("library14.webp")
            $ m_love -= 1

            m "Mhmm sure, just come back down to earth and help me look for stuff."
        "Ngực":

            scene expression ("library15.webp")
            $ m_love += 1

            m "I'll take that as a compliment, but get back to work please."
            show expression ("library16.webp")
            p "You don't mind?"
            hide expression ("library16.webp")
            m "Why would I dress like this if it bothered me?"
            show expression ("library16.webp")
            p "Good to know."
        "Cả hai":

            scene expression ("library17.webp")
            $ m_love += 2

            m "Ahh, so now that you've grown up, [p]land is my tits."
            m "I didn't know you found them so distracting."
            show expression ("library18.webp")
            p "It's a little hard to focus when those two perfect melons are staring right at me."
            p "There's a reason I used to call you Melony."
            hide expression ("library18.webp")
            m "Look at them all you like, I don't really care."
            show expression ("library18.webp")
            p "You don't?"
            hide expression ("library18.webp")
            m "Nah, it makes me feel powerful, and besides, why would I dress like this if it bothered me?"
            show expression ("library18.webp")
            p "Well prepare to be stared at a whole lot more now."
            hide expression ("library18.webp")
            m "Fine by me, just don't start making it weird."
            show expression ("library18.webp")
            p "I won't, I'll just be a little distracted is all."

    if m_love > 0:
        scene expression ("library17.webp")
        m "You know what? I'll just get this over with."
        show expression ("library18.webp")
        p "Ý cậu là sao?"
        show expression ("library19.webp")
        with dissolve
        hide expression ("library18.webp")
        m "This."
        m "If you're gonna be distracted, I might as well let you cream your pants so you can focus after."
        show expression ("library20.webp")
        p "Holy shit we're in public be careful."

        p "(This is incredible, I can't believe she's showing me!)"
        hide expression ("library20.webp")
        m "There's barely anyone here... Besides, doesn't that add to the fun?"
        show expression ("library20.webp")
        p "Not gonna lie, yes..."

        menu:
            "Xem thêm":
                p "Well since you're already showing me this much, why don't we up the risk a little more?"
                if m_love > 2:
                    hide expression ("library20.webp")
                    $ m_love += 1

                    m "I like the way you think."
                    scene expression ("library21.webp")
                    with dissolve
                    p "I think I hear an angelic choir singing in the background."

                    show expression ("library22.webp")
                    m "Haha shut up!"
                    p "(Perfectly round and plump, just how I like em.)"
                    if Jessie_path:
                        p "(I can't believe Jessie showed me hers the other day and now Melanie is doing the same!)"
                        p "(All I'm missing is Emily and mom now.)"
                    else:

                        p "(If I died tonight, I'd die a fulfilled man.)"
                    m "Seen enough?"
                    hide expression ("library22.webp")
                    p "It's never enough but sadly We have to get back to work..."
                    show expression ("library22.webp")
                    m "I'll keep that in mind."
                else:
                    hide expression ("library20.webp")
                    m "Nah, you'll have to earn it."
                    p "(Awww.)"
            "Đừng quá tham":


                p "Thanks sis."
                hide expression ("library20.webp")
                m "Any time little bro."


    scene expression ("library23.webp")
    with dissolve
    m "Now, getting back to the matter at hand, I still haven't found anything even remotely close to what we're looking for..."
    show expression ("nornu.webp")
    with flash
    u "Urdi, Skuld, Verdandi."
    show expression ("library24.webp")
    with flash
    hide expression ("nornu.webp")
    p "(What was that?)"
    p "(Wait was that their names?)"
    p "Melanie! I just remembered something that could help!"
    hide expression ("library24.webp")
    m "What? What is it?"
    show expression ("library24.webp")
    p "They said something that I think was their names! Urdi, Skuld and Verdandi."
    show expression ("library25.webp")
    m "What kind of dumb names are those?"
    hide expression ("library25.webp")
    p "Who knows, I've never heard of them before."
    hide expression ("library24.webp")
    m "Go ask the librarian if she's heard of them, maybe she could help."
    m "But be careful, I've heard all around school that she's kind of crazy, I haven't met her yet and don't wanna make a judgement from rumors but just be careful."
    show expression ("library24.webp")
    p "Gì cơ?"
    show expression ("library26.webp")
    with dissolve
    hide expression ("library24.webp")
    p "Wait a minute, Chloe works here?"
    p "How didn't I realize?"
    hide expression ("library26.webp")
    with dissolve
    m "Why am I not surprised, you know her?"
    show expression ("library24.webp")
    p "I met her on my way to school, she's chill, just hard to talk to."
    show expression ("library27.webp")
    hide expression ("library24.webp")
    m "That's good, I'm glad she isn't like what all the rumors say!"
    show expression ("library28.webp")
    p "I'll go talk to her for a bit."
    scene expression ("library30.webp")
    with dissolve
    menu:
        "Nói chuyện phiếm":
            p "Hey Chloe!"
            show expression ("library32.webp")
            with dissolve
            p "How was your day?"
            show expression ("library33.webp")
            c "Meh, the usual..."
            c "I'm surprised you're still willing to talk to me."
            hide expression ("library33.webp")
            $ c_love += 1

            p "I did hear a couple rumors but none of them sounded like the nice girl I met this morning so I figured I'd ignore them."

            show expression ("library33.webp")
            c "Maybe you're not so bad after all."
            hide expression ("library33.webp")
            p "(Am I getting through to her? We'll see with time.)"
            p "What are you doing in the library though."
            show expression ("library33.webp")
            c "I work here, the school needed a librarian, and I needed a job and a quiet place to relax so I applied."
            c "Tamia gave me the job right away."
            p "(Wow Tamia really is looking out for Chloe, it's rare to see someone in a school administration take so much care of a student.)"
            c "Nobody ever comes in here except that guy over there and he's not much of a talker so this is perfect for me."
            hide expression ("library33.webp")
            p "Sorry if I'm bothering you then but I had a question."
            show expression ("library33.webp")
            if c_love > 2:

                c "Don't worry about it, you're actually pretty nice so I don't mind."
            else:
                c "It's part of the job... It happens."
            hide expression ("library33.webp")
            p "I'm doing some research on mythological figures and I heard about these women named Urdi, Skuld and Verdandi. Do you know where I could read more about them?"
            show expression ("library33.webp")
            c "Oh the three Norns, yeah, my father used to talk about them all the time."
            c "You can read about them in one of our Norse mythology books, the one you're looking for is \"Yggdrasil's Tribulations\", your friend with the eyepatch has it."
            p "(The three Norns?)"
            c "I don't know if he'll give it to you though..."
            hide expression ("library33.webp")
            p "I might as well try!"
            show expression ("library33.webp")
            c "Good luck"
            if c_love > 2:
                scene expression ("library34.webp")
                " "
                show expression ("library35.webp")
                " "
        "Vào vấn đề chính":


            p "Hey"
            show expression ("library30.webp")
            with dissolve
            p "I'm doing some research on mythological figures and I heard about these women named Urdi, Skuld and Verdandi. Do you know where I could read more about them?"
            show expression ("library31.webp")
            c "The three Norns? The book you're looking for is \"Yggdrasil's tribulations\", your friend with the eyepatch has it."
            p "(The three Norns?)"
            c "I don't know if he'll give it to you though..."
            hide expression ("library31.webp")
            p "I might as well try!"

    scene expression ("library36.webp")
    p "Hey sorry to bother you again!"
    show expression ("library37.webp")
    p "I was looking for a book called Yggdrasil's Tribulations and the librarian told me you had it, do you mind if I borrow it?"

    b "..."
    show expression ("library38.webp")
    b "Ok"
    show expression ("library39.webp")
    with dissolve
    b "Since you helped me earlier you can take it."
    p "Cảm ơn anh!"
    hide expression ("library39.webp")
    with dissolve
    b "Don't mention it."
    b "Be careful though, that book is worth more than you know."
    hide expression ("library38.webp")
    p "I will, have a nice day!"

    scene expression ("library40.webp")
    p "(I can't tell if he's nice or not...)"
    show expression ("library28.webp")
    p "Alright I got the book! We're looking for the three Norns apparently."
    show expression ("library27.webp")
    m "The three whats?"
    hide expression ("library27.webp")
    p "Norns."
    show expression ("library27.webp")
    m "Okayyy."
    m "Let's do that at home though, I'm getting hungry..."
    hide expression ("library27.webp")
    p "But we can't take this book out of here."
    show expression ("library41.webp")
    c "Yeah you can, don't worry about it."
    c "But if you don't bring it back within a month, I will castrate you."
    p "Alright thank you!"
    show expression ("library42.webp")
    m "I like this girl."
    m "Let's get going before it's too late though."

    scene expression ("rh1.webp")
    with fade
    n "Other than that, did you make any friends honey?"
    show expression ("rh2.webp")
    j "I did! My teacher assigned everyone in our class into pairs for all the future projects and let us talk for a bit."
    j "I got matched up with a girl called Aria and she's actually really nice!"
    j "I'll probably invite her over soon, I'm sure you'll love her."
    hide expression ("rh2.webp")
    n "If you like her so much then I'm sure I will too!"
    show expression ("rh2.webp")
    j "I'm gonna go do homework now, I'd like to get it done as soon as I can so I can play some games!"
    show expression ("rh3.webp")
    n "Alright good luck sweetie!"
    stop music fadeout 3.0
    if Jessie_path and j_love == 3:

        jump Jessie_Masturbation


label Return_home:
    play sound "audio/door.mp3"
    scene expression ("rh4.webp")
    with fade
    m "Now that we know what we're looking for, I'm gonna start googling some things about the Norns, to get an idea of what we're dealing with."
    show expression ("rh5.webp")
    play music "audio/songs/questioning.mp3" fadein 3.0
    p "Wait before you go, why haven't you asked me if I have any powers yet?"
    p "I mean we've talked about everything but that."
    hide expression ("rh5.webp")
    m "When we spoke the night before moving here, you told me there were some things you don't understand and that you wanted to figure out before telling me."
    m "I figured it related to whether you have powers or not, so I just wanted to respect your wish."
    m "And I trust that as soon as you feel comfortable, you'll talk to me, I am your big sister after all, you've always come to me whenever you needed advice."

    menu:
        "Nghe không giống bạn":
            scene expression ("rh5.webp")
            $ m_love -= 1

            p "Gì cơ?"
            p "That doesn't seem like something you'd do?"
            show expression ("rh6.webp")
            m "Well excuse me for respecting your wishes!"
            show expression ("rh7.webp")
            p "That's not what I meant to-"
            hide expression ("rh7.webp")
            m "Just do your reading and talk to me when you find something..."
        "Cảm ơn cô ấy":

            scene expression ("rh9.webp")
            $ m_love += 1

            p "Thank you, I'll tell you as soon as I can, I promise."
            show expression ("rh8.webp")
            m "That's all I can ask for, in the meantime lets do what we can to figure out what the fuck is happening."
            hide expression ("rh8.webp")
            p "Will do!"
        "Vuốt ve cô ấy":

            $ m_love += 2

            scene expression ("rh10.webp")
            with dissolve
            p "Thank you, I'll tell you as soon as I can, I promise."
            show expression ("rh11.webp")
            m "Just remember, if anything happens, you can come to me."
            m "We're the only two who are in on this secret for now, let's be there to give each other support."
            hide expression ("rh11.webp")
            p "You can count on me!"
    stop music fadeout 2.0
    scene expression ("rh12.webp")
    e "(Powers?)"

    show expression ("rh13.webp")
    with fade
    play music "audio/songs/chill_indie.mp3" fadein 3.0
    n "Hey [p] is that you? Can you come over here for a second?"
    show expression ("rh15.webp")
    p "Sure mom what's up?"

    if Natalie_flirt or Natalie_encourage:
        n "I decided to take your advice, I'm gonna start dating!"
    else:
        n "I decided I want to start dating again."
        show expression ("rh14.webp")
        p "Oh really? That's good news mom! You deserve to be happy!"
        hide expression ("rh14.webp")
        n "Thank you! I was checking out my options but I'm pretty limited at this age."
    scene expression ("rh17.webp")
    with dissolve
    n "I found this dating app called Timber, I'm creating an account tonight and I'll try it out to see what it's like!"
    show expression ("rh16.webp")
    p "I hope you meet someone great! You're amazing so don't be afraid to set yourself high standards!"
    p "You deserve nothing less than the best!"
    hide expression ("rh16.webp")
    n "Awwn thank you! I really hope it goes well too!"
    n "I'll let you know if I ever have a date then."
    show expression ("rh16.webp")
    p "Perfect! Keep me up to date!"
    p "(I'll try to be supportive but why does the thought of another man being with her kind of hurt?..)"
    p "(I gotta get back to the task at hand...)"
    scene expression ("rh18.webp")
    with fade
    play sound "audio/door.mp3"
    p "(Finally, let's see what the Norns are all about.)"
    show expression ("rh19.webp")
    with fade
    p "(This book seems kind of ominous, I wonder what's in here...)"
    p "(Should I read the entire book? I mean, if the Norns are real then what about everything else in here?)"
    stop music fadeout 2.0
    p "(One step at a time [p], start with the Norns and make your way from there...)"
    show expression ("black.webp")
    with fade

label First_part_end:
    play music "audio/songs/royalty_instru.mp3" fadein 2.0
    scene expression ("e.webp")
    with fade
    b "Yes..."
    show expression ("e1.webp")
    b "Yes ma'am."
    show expression ("e2.webp")
    hide expression ("e1.webp")
    b "Yes he brought it to me"
    b "I did as I was ordered, the book was given to him."
    show expression ("e3.webp")
    hide expression ("e2.webp")
    b "He has potential."
    b "The core is clearly within him."
    b "The girl too, something is different about her."
    show expression ("e4.webp")
    with dissolve
    hide expression ("e3.webp")
    b "I saw it"
    b "They are different, all 5 of them..."
    b "I understand why they were chosen."
    b "I'll keep you posted when I know more."
    b "Soon enough we will reach our goals."
    b "Gì cơ?"
    b "Oh my current mission?"
    show expression ("e5.webp")
    hide expression ("e4.webp")
    b "I had to get rougher than I'd have liked..."
    b "But the results were well worth it."
    b "Finish the job?"
    b "Được rồi."
    show expression ("e7.webp")
    with dissolve
    b "Call the cleanup crew"
    b "Make it look like a robbery gone wrong... Harpo out."
    play sound "audio/gunshot.wav"
    scene expression ("black.webp")
    with flash
    stop music fadeout 3.0
    jump v2_start
label End_game:
    scene evermorecover with fade

    me "You have reached the end of version 0.5! If you enjoyed the game please consider supporting it on Patreon!"
    me "Turn back now if you haven't saved yet."
    me "Check my website PrometheusVN.com for the latest development progress updates and for links to anything Evermore related."
    me "The Discord server is the best place to reach me for any comments, questions or to report bugs and typos!"
    me "The new Everlore and Beastiary feature will be expanded upon with every release."
    me "I plan to have them, and the girls' wallpapers all complete and implemented in 0.6 along with a rework of the games early content which will include new scenes"
    me "I will also update every scene containing the Norns to implement their new reworked designs. Dagon will go through the same process as well."
    me "This game is still in development, if you have any constructive criticism, direct it to discord where I can take a look at it, and have a discussion to improve the game."
    return























































    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
