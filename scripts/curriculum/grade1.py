"""
1-sinf uchun faol darsliklar («Alifbe», «Matematika», «Ona tili va O‘qish», «Tarbiya»)
asosida tuzilgan chuqurlashtirilgan boblar, dars bayonlari va nazorat savollari.
"""

from __future__ import annotations

from typing import Any

from scripts.curriculum.helpers import q

ALIFBE_SUBJECT: dict[str, Any] = {
    "grade_number": 1,
    "name": "Alifbe",
    "slug": "1-sinf-alifbe",
    "pdf_source": "1-sinf/Alifbe.pdf",
    "icon": "book-open",
    "color": "#4F46E5",
    "description": (
        "R. Safarova va M. Inoyatovaning 1-sinf «Alifbe» darsligi (4–79-betlar) asosida "
        "tovush va harflarni tanish, bo‘g‘inlab ravon o‘qish, tutuq belgisi hamda "
        "bolalar she’rlari va ibratli matnlar ustida ishlash kursi."
    ),
    "chapters": [
        {
            "title": "1-bob. Alifbegacha davr va ilk tovush-harflar",
            "description": (
                "Maktab qoidalari, og‘zaki nutq, gap, so‘z va bo‘g‘in tushunchalari hamda "
                "dastlabki Oo, Nn, Aa, Ii, Mm harflarini o‘qish ko‘nikmalari."
            ),
            "page_range": "4–17-betlar",
            "lessons": [
                {
                    "title": "Maktab — bilim maskani: nutq, gap, so‘z va bo‘g‘in",
                    "summary": "Partada to‘g‘ri o‘tirish, o‘quv qurollari, kutubxona va nutq birliklari bilan tanishuv.",
                    "book_page": "4–8-betlar",
                    "estimated_minutes": 12,
                    "paragraphs": [
                        (
                            "Aziz bolajon, maktab — bilim va tarbiya maskanidir! Sinfxonada partada "
                            "gavdani tik tutib, oyoqlarni polga tekizib, ko‘z bilan kitob orasida "
                            "yetarli masofa qoldirib to‘g‘ri o‘tirish salomatligimiz uchun juda muhim. "
                            "Kitob, daftar, qalam, ruchka, o‘chirg‘ich va chizg‘ich kabi o‘quv qurollarini "
                            "toza va tartibli saqlash har bir a’lochi o‘quvchining birinchi vazifasidir."
                        ),
                        (
                            "Darslikning dastlabki sahifalarida tabiat ne’matlari — sabzavotlar (sabzi, "
                            "piyoz, pomidor, bodring), poliz ekinlari (tarvuz, qovun, qovoq) va shirin "
                            "mevalar (olma, nok, uzum, anor) rasmlari orqali chiroyli gaplar tuzishni "
                            "o‘rganamiz. Maktabda kutubxona ham bor: u yerda ko‘plab qiziqarli kitoblar "
                            "saqlanadi, kitobni sevib ko‘p o‘qiydigan insonni esa «kitobxon» deb ataymiz."
                        ),
                        (
                            "Biz bir-birimiz bilan nutq orqali fikr almashamiz. Nutqimiz gaplardan tuziladi, "
                            "har bir gap esa tugallangan fikrni bildiradi. Gaplar so‘zlardan, so‘zlar esa "
                            "bo‘g‘in va tovushlardan tashkil topadi. Masalan, «mak-tab» va «ki-tob» so‘zlari "
                            "ikki nafas zarbi bilan aytilgani uchun ikki bo‘g‘inga bo‘linadi."
                        ),
                    ],
                    "key_rules": [
                        "Nutq gaplardan, gaplar so‘zlardan, so‘zlar esa bo‘g‘in va tovushlardan tuziladi.",
                        "So‘zning bir nafas zarbi bilan aytiladigan bo‘lagi bo‘g‘in deyiladi.",
                        "Kitobni ko‘p o‘qiydigan, uni avaylab asraydigan inson kitobxon deb ataladi.",
                        "Tarvuz, qovun va qovoq yerda palak otib pishadigan poliz ekinlariga kiradi.",
                    ],
                    "examples": [
                        {
                            "title": "O‘quv qurollarini topamiz (5-bet)",
                            "text": "Sumkaga faqat o‘quv qurollarini joylaymiz: kitob, daftar, qalam, ruchka, chizg‘ich. O‘yinchoqlar esa uyda qoladi.",
                        },
                        {
                            "title": "So‘z andozasi va bo‘g‘in (6–8-betlar)",
                            "text": "«Ol-ma» — 2 bo‘g‘in, «ta-om» — 2 bo‘g‘in, «ku-tub-xo-na» — 4 bo‘g‘in.",
                        },
                    ],
                    "quiz": [
                        q(
                            "«Alifbe» darsligiga ko‘ra, kitobni sevib va ko‘p o‘qiydigan inson qanday nomlanadi?",
                            "Kitobxon",
                            ["Bog‘bon", "Novvoy", "Chavandoz"],
                            "8-betda kutubxona bilan tanishuvda kitobni ko‘p o‘qiydigan kishi «kitobxon» deb atalishi tushuntirilgan.",
                        ),
                        q(
                            "Quyidagilarning qaysi qatorida faqat poliz ekinlari berilgan?",
                            "Tarvuz, qovun, qovoq",
                            ["Olma, nok, behi", "Kitob, daftar, qalam", "Sabzi, piyoz, gilos"],
                            "6-betdagi topshiriqqa ko‘ra, tarvuz, qovun va qovoq poliz ekinlari hisoblanadi.",
                        ),
                        q(
                            "So‘zning bir nafas zarbi bilan aytiladigan bo‘lagi nima deb ataladi?",
                            "Bo‘g‘in",
                            ["Tinish belgisi", "Sarlavha", "Abzas"],
                            "So‘zlar talaffuzda bir nafas zarbi bilan aytiladigan bo‘laklarga — bo‘g‘inlarga ajraladi.",
                        ),
                    ],
                },
                {
                    "title": "Ilk unli va undoshlar: Oo, Nn, Aa harflari",
                    "summary": "Tovush va harf farqi, o hamda a unlilari, n undoshi va «non», «ona» so‘zlarini o‘qish.",
                    "book_page": "9–13-betlar",
                    "estimated_minutes": 13,
                    "paragraphs": [
                        (
                            "Og‘zaki nutqda tovushlarni aytamiz va qulog‘imiz bilan eshitamiz. Yozuvda esa "
                            "tovushlarning belgisi bo‘lgan harflarni ko‘ramiz, yozamiz va o‘qiymiz. Har bir "
                            "harfning bosh (katta) va kichik shakli bor. «Oo» va «Aa» harflari unli tovushlarni "
                            "ifodalaydi: ularni aytganimizda havo og‘iz bo‘shlig‘idan hech qanday to‘siqsiz, "
                            "bemalol cho‘zilib chiqadi."
                        ),
                        (
                            "9-betda «Oo» harfi bilan ot va uning bolasi — toychoq tasvirlangan. Ot, sigir, "
                            "qo‘y, echki kabi inson parvarish qiladigan jonivorlar uy hayvonlari deyiladi. "
                            "10–11-betlarda esa «Nn» undosh harfi bilan tanishamiz. «N» tovushini aytganda "
                            "og‘izda to‘siq hosil bo‘ladi. «O» va «n» tovushlarini qo‘shib «on», «no» bo‘g‘inlarini "
                            "hamda dasturxonimiz ko‘rki bo‘lgan «non» so‘zini o‘qiymiz."
                        ),
                        (
                            "Non qanday paydo bo‘ladi? Avval dehqonlar keng dalada bug‘doy yetishtiradilar, "
                            "tegirmonda bug‘doydan un tortiladi, novvoy esa tandirda issiq va mazali non yopadi. "
                            "12–13-betlarda «Aa» harfini o‘rganib, dunyodagi eng mehribon insonni bildiruvchi "
                            "«o-na» so‘zini, shuningdek, «a-na», «a-sal» so‘zlarini va «Ana non» gapini ravon o‘qiymiz."
                        ),
                    ],
                    "key_rules": [
                        "Tovushlarni aytamiz va eshitamiz, harflarni esa ko‘ramiz, o‘qiymiz va yozamiz.",
                        "Unli tovushlar (masalan, o, a) og‘izda to‘siqqa uchramay, cho‘zib aytiladi va bo‘g‘in hosil qiladi.",
                        "Undosh tovushlar (masalan, n) talaffuz qilinganda havo oqimi og‘izda to‘siqqa uchraydi.",
                        "Gapning birinchi so‘zi doimo bosh harf bilan boshlanadi va oxiriga nuqta qo‘yiladi: «Ana non.»",
                    ],
                    "examples": [
                        {
                            "title": "Bo‘g‘in va so‘z o‘qiymiz (10–12-betlar)",
                            "text": "no, on, na, an -> non, o-na, a-na. Gap: «O-na, a-na non.»",
                        },
                        {
                            "title": "Nonning dasturxonga kelishi (11-bet)",
                            "text": "Dalada bug‘doy o‘sadi -> bug‘doydan un olinadi -> novvoy tandirda non yopadi.",
                        },
                    ],
                    "quiz": [
                        q(
                            "Tovush va harf haqidagi qaysi fikr to‘g‘ri?",
                            "Tovushlarni aytamiz va eshitamiz, harflarni esa ko‘ramiz va yozamiz",
                            [
                                "Tovushlarni daftar ustiga chizamiz, harflarni faqat eshitamiz",
                                "Barcha harflar faqat katta shaklda yoziladi",
                                "O‘zbek tilida unli tovushlar umuman yo‘q",
                            ],
                            "Nutqda tovushlar talaffuz qilinadi va eshitiladi, harflar esa tovushning yozuvdagi shaklidir.",
                        ),
                        q(
                            "Darslikning 11-betidagi suhbatga ko‘ra, tandirda mazali non yopadigan kasb egasi kim?",
                            "Novvoy",
                            ["Kulol", "Tikuvchi", "Haydovchi"],
                            "Dehqon bug‘doy yetishtiradi, novvoy esa undan xamir qorib tandirda non yopadi.",
                        ),
                        q(
                            "«O», «n», «a» harflaridan tuzilgan, bo‘g‘inlarga to‘g‘ri ajratilgan so‘zni toping.",
                            "o-na",
                            ["on-a", "o-n-a", "ona-a"],
                            "«Ona» so‘zida ikkita unli (o va a) bor, u «o-na» shaklida ikki bo‘g‘inga bo‘linadi.",
                        ),
                    ],
                },
                {
                    "title": "Ii va Mm harflari hamda bo‘g‘inlab o‘qish",
                    "summary": "Ii unlisi, Mm undoshi, kishi ismlarini bosh harf bilan yozish va transport turlari.",
                    "book_page": "14–17-betlar",
                    "estimated_minutes": 13,
                    "paragraphs": [
                        (
                            "14–15-betlarda navbatdagi unli harf — «Ii» bilan tanishamiz. «I» tovushi ham "
                            "to‘siqsiz aytiladi va mustaqil bo‘g‘in hosil qila oladi. Bu harf yordamida "
                            "qushlar yoki hayvonlar uyasini anglatuvchi «in» so‘zini hamda kiyim tikishda "
                            "ishlatiladigan uchli buyum — «ni-na» so‘zini bo‘g‘inlab o‘qiymiz."
                        ),
                        (
                            "16-betda «Mm» undosh harfini o‘rganamiz. Lablarimiz bir-biriga tegib ochilishi "
                            "bilan aytiladigan «m» tovushi «ma», «mi», «mo» bo‘g‘inlarini hosil qiladi. "
                            "Endi biz «ma-na», «ni-ma», «nom» kabi yangi so‘zlarni hamda «O-na, ni-ma?» "
                            "so‘roq gapini o‘qiy olamiz."
                        ),
                        (
                            "Darslikda «O-mi-na», «Na-i-ma», «O-mon», «Na-im», «I-mo-na» kabi chiroyli "
                            "ismlar berilgan. E’tibor bering: insonlarning ismlari gapning qayerida kelsa ham "
                            "doimo bosh (katta) harf bilan yoziladi! 17-betda esa turli kasblar va metro, "
                            "avtobus kabi yo‘lovchi tashuvchi transport turlari haqida bilib olamiz."
                        ),
                    ],
                    "key_rules": [
                        "«Ii» — unli harf bo‘lib, o‘zi yakka holda ham bo‘g‘in hosil qila oladi (masalan: Na-i-ma, I-mo-na).",
                        "«Mm» — lab undoshi bo‘lib, unlilar bilan qo‘shilib ma, mi, mo bo‘g‘inlarini tuzadi.",
                        "Kishilarning ismlari (Omina, Naima, Omon, Naim) doimo bosh harf bilan yoziladi.",
                        "Metro, avtobus va trolleybus odamlarni manzilga eltuvchi yo‘lovchi transportlaridir.",
                    ],
                    "examples": [
                        {
                            "title": "Ismlarni bo‘g‘inlab o‘qiymiz (16–17-betlar)",
                            "text": "O-mi-na (3 bo‘g‘in), Na-i-ma (3 bo‘g‘in), O-mon (2 bo‘g‘in), Na-im (2 bo‘g‘in).",
                        },
                        {
                            "title": "Kichik dialog (16-bet)",
                            "text": "— O-mon, ma-na non. — O-na, ni-ma? — Ana ni-na.",
                        },
                    ],
                    "quiz": [
                        q(
                            "«Naima» ismi nechta bo‘g‘inga bo‘linadi?",
                            "3 ta bo‘g‘inga: Na-i-ma",
                            ["2 ta bo‘g‘inga: Nai-ma", "1 ta bo‘g‘inga: Naima", "4 ta bo‘g‘inga: N-a-i-ma"],
                            "So‘zda nechta unli tovush bo‘lsa, shuncha bo‘g‘in bo‘ladi: «Na-i-ma» so‘zida 3 ta unli (a, i, a) bor.",
                        ),
                        q(
                            "Quyidagi so‘zlardan qaysi biri doimo bosh (katta) harf bilan yoziladi?",
                            "Omina",
                            ["nina", "mana", "nima"],
                            "«Omina» — qiz bolaning ismi bo‘lgani uchun hamisha bosh harf bilan yoziladi.",
                        ),
                        q(
                            "17-betda tasvirlangan, yer ostida harakatlanib yo‘lovchi tashiydigan transport turi qaysi?",
                            "Metro",
                            ["Kombayn", "Traktor", "Kran"],
                            "17-betda metro rasmi berilib, yo‘lovchi tashuvchi transport turlari muhokama qilingan.",
                        ),
                    ],
                },
            ],
            "midterm_title": "1-bob yuzasidan oraliq nazorat: Ilk tovush va harflar",
            "midterm_description": "Alifbegacha davr hamda Oo, Nn, Aa, Ii, Mm harflari yuzasidan 15 daqiqalik sinov.",
            "midterm_questions": [
                q(
                    "Biz o‘rganayotgan Oo, Nn, Aa, Ii, Mm harflari orasida qaysilari UNLI harflar hisoblanadi?",
                    "Oo, Aa, Ii",
                    ["Nn, Mm", "Oo, Nn, Mm", "Aa, Nn, Ii"],
                    "O, A va I tovushlari to‘siqsiz aytiladigan unli tovushlar, N va M esa undosh tovushlardir.",
                ),
                q(
                    "Otning bolasini nima deb ataymiz?",
                    "Toychoq",
                    ["Buzoq", "Qo‘zichoq", "Jo‘ja"],
                    "Darslikning 9-betida «Oo» harfi mavzusida ot va uning bolasi — toychoq haqida so‘z boradi.",
                ),
                q(
                    "So‘zda nechta bo‘g‘in borligini qanday oson aniqlash mumkin?",
                    "So‘zdagi unli tovushlar soniga qarab",
                    ["So‘zdagi barcha undoshlar soniga qarab", "Gapdagi nuqtalar soniga qarab", "So‘z bosh harfda yozilganiga qarab"],
                    "O‘zbek tilida har bir unli tovush bitta bo‘g‘in hosil qiladi.",
                ),
                q(
                    "Partada o‘tirib o‘qiyotganda yoki yozayotganda qaysi qoidaga amal qilish zarur?",
                    "Gavdani tik tutib, kitob va ko‘z orasida masofa saqlash",
                    ["Partaga ko‘krakni qattiq tirab egilib o‘tirish", "Kitobni ko‘zga juda yaqin tutib o‘qish", "Bir oyoqni stul ustiga bukib o‘tirish"],
                    "5-betdagi to‘g‘ri o‘tirish qoidasiga ko‘ra, umurtqa va ko‘z salomatligi uchun gavdani tik tutib o‘tirish lozim.",
                ),
            ],
        },
        {
            "title": "2-bob. Asosiy harflar va so‘z o‘qish mashqlari",
            "description": (
                "Tt, Ll, Bb, Kk, Rr, O‘o‘, Dd, Uu harflarini o‘zlashtirish, kichik hikoya va "
                "she’rlarni ravon, tushunib o‘qish."
            ),
            "page_range": "18–33-betlar",
            "lessons": [
                {
                    "title": "Tt, Ll, Bb harflari va «Bilimli bola» matni",
                    "summary": "Tt, Ll, Bb undoshlari ishtirokida so‘zlar o‘qish hamda bobo nasihatini anglash.",
                    "book_page": "18–23-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        (
                            "18–19-betlarda «Tt» undosh harfini o‘rganamiz. Bu harf bilan «ot», «o-ta», "
                            "«ta-om», «tom», «it», «ma-to», «man-ti», «tan-ta-na» kabi so‘zlarni o‘qiymiz. "
                            "Shuningdek, insonning vafodor do‘sti bo‘lgan itlar hamda chegarachilar va "
                            "qutqaruvchilarga yordam beradigan xizmat itlari haqida foydali ma’lumot olamiz."
                        ),
                        (
                            "20–21-betlarda «Ll» harfi bilan tanishamiz: «lo-la», «o-i-la», «mil-lat», "
                            "«ilm», «til», «ol-ti», «ol-tin», «tol» so‘zlarini ravon o‘qiymiz. «O-i-la» "
                            "so‘ziga diqqat qiling: unda uchta unli bo‘lgani uchun uch bo‘g‘inga (o-i-la) "
                            "ajraladi va oiladagi ota, ona, Ali hamda Lola ahil yashaydilar."
                        ),
                        (
                            "22–23-betlarda «Bb» harfi yordamida «bo-bo», «bi-no», «bo-la», «bi-lim», "
                            "«ta-bi-at», «ta-bo-bat» so‘zlarini o‘zlashtiramiz. Matnda bobo nabirasi "
                            "Tolibga Bilolni o‘rnak qilib ko‘rsatadi: «Tolib, ana Bilol. Bilol — bilimli bola. "
                            "Tolib, bilim ol!» Chunki bilim insonni ulug‘laydi va Vatanga foydali farzand qiladi."
                        ),
                    ],
                    "key_rules": [
                        "«Tt», «Ll», «Bb» — undosh tovushlarni ifodalovchi harflardir.",
                        "«O-i-la» so‘zi uchta bo‘g‘indan iborat, chunki unda o, i, a unlilari bor.",
                        "Ismlar bosh harf bilan yoziladi: Ali, Olim, Lola, Noila, Bilol, Tolib, Inobat.",
                        "Bilim olish har bir bolaning eng muhim burchi va kelajak kalitidir.",
                    ],
                    "examples": [
                        {
                            "title": "Bo‘g‘inlar sonini taqqoslaymiz (19–23-betlar)",
                            "text": "ilm (1 bo‘g‘in), bi-lim (2 bo‘g‘in), ta-bi-at (3 bo‘g‘in), tan-ta-na (3 bo‘g‘in).",
                        },
                        {
                            "title": "Matndan ibrat (23-bet)",
                            "text": "«Bilol — bilimli bola. Tolib, bilim ol.»",
                        },
                    ],
                    "quiz": [
                        q(
                            "«Oila» so‘zi bo‘g‘inlarga qanday to‘g‘ri ajratiladi?",
                            "o-i-la",
                            ["oi-la", "o-ila", "oil-a"],
                            "21-betda ko‘rsatilganidek, «o-i-la» so‘zi uchta unli sababli uch bo‘g‘inga bo‘linadi.",
                        ),
                        q(
                            "23-betdagi o‘qish matnida bobo nabirasi Tolibga qanday maslahat berdi?",
                            "«Tolib, bilim ol» deb bilim olishga undadi",
                            ["«Faqat ko‘chada o‘yna» dedi", "«Kitoblarni yig‘ishtirib qo‘y» dedi", "«Uyda uxlab dam ol» dedi"],
                            "Bobo Bilolning bilimli bola ekanini aytib, Tolibga ham bilim olishni nasihat qildi.",
                        ),
                        q(
                            "Quyidagi so‘zlardan qaysi biri bir bo‘g‘inli so‘z hisoblanadi?",
                            "ilm",
                            ["ta-om", "bi-lim", "lo-la"],
                            "«Ilm» so‘zida faqat bitta «i» unlisi bor, shuning uchun u bir bo‘g‘inli so‘zdir.",
                        ),
                    ],
                },
                {
                    "title": "Kk, Rr va O‘o‘ harflari",
                    "summary": "«Kitobman» va «Sayrga chiqamiz» she’rlari hamda O‘o‘ unli harfining imlosi.",
                    "book_page": "24–29-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        (
                            "24–25-betlarda «Kk» harfi orqali biz uchun eng qadrli so‘zlar — «ki-tob» va "
                            "«mak-tab», shuningdek «ik-ki», «ka-lit», «ka-mon» so‘zlarini o‘qiymiz. Shoir "
                            "Abdulla Turdiyevning «Kitobman» she’rida kitob o‘zini «Nurga to‘la oftobman» "
                            "deb tanishtiradi va: «Agar meni yirtsalar, biling, shunda betobman», — deya "
                            "bolalarni kitob varaqlarini yirtmaslikka, uni toza tutishga chaqiradi."
                        ),
                        (
                            "26–27-betlarda «Rr» undosh harfini o‘rganamiz: «ar-ra», «a-ri», «ro-bot», "
                            "«ka-ram», «ran-da», «na-bi-ra», «o-rol», «to-mir». Onajonlarimiz har tong "
                            "bizga mehr bilan: «Tura qol! Kitobni o‘qi! Ovqatingni yeb ol!» deya g‘amxo‘rlik "
                            "qiladilar. Shoir Kavsar Turdiyevaning «Sayrga chiqamiz» she’rida esa oppoq "
                            "bulutlar uzra samolyotda parvoz qilish zavqi tasvirlanadi."
                        ),
                        (
                            "28–29-betlarda «O‘o‘» unli harfi bilan tanishamiz! U yozuvda «O» harfi va "
                            "uning o‘ng yuqori qismidagi maxsus belgi («‘») bilan yoziladi hamda bitta unli "
                            "tovushni bildiradi: «o‘n», «o‘-rik», «o‘-tin», «ko‘l», «ko‘k», «to‘r», «bo‘-ri», "
                            "«ko‘k-lam» (bahor), «ko‘-mak» (yordam) va «O‘k-tam», «O‘t-kir» ismlari."
                        ),
                    ],
                    "key_rules": [
                        "«O‘o‘» — bitta unli tovushni ifodalovchi harf bo‘lib, «Oo» harfidan farq qiladi (masalan: on — o‘n, tor — to‘r).",
                        "Kitob — nurga to‘la oftobdir; uning varaqlarini buklash, chizish yoki yirtish mumkin emas.",
                        "«Ko‘klam» so‘zi bahor faslini, «ko‘mak» so‘zi esa yordamni anglatadi.",
                    ],
                    "examples": [
                        {
                            "title": "«O» va «O‘» ma’no farqlaydi (28-bet)",
                            "text": "on (vaqt yoki ona) — o‘n (10 soni); kol — ko‘l (suv havzasi); tor — to‘r.",
                        },
                        {
                            "title": "«Kitobman» she’ridan satrlar (25-bet)",
                            "text": "«Men kitobman, kitobman, Nurga to‘la oftobman. Agar meni yirtsalar, Biling, shunda betobman.»",
                        },
                    ],
                    "quiz": [
                        q(
                            "Abdulla Turdiyevning «Kitobman» she’riga ko‘ra, kitob qachon «betob» bo‘lib qoladi?",
                            "Agar uning varaqlarini yirtsalar",
                            ["Agar uni ko‘p o‘qisalar", "Agar uni javonga qo‘ysalar", "Agar unga jild kiydirsalar"],
                            "25-betdagi she’rda: «Agar meni yirtsalar, Biling, shunda betobman», — deyilgan.",
                        ),
                        q(
                            "Quyidagi so‘zlardan qaysi birida «O‘o‘» unli harfi qatnashgan?",
                            "ko‘klam",
                            ["komil", "karam", "kamon"],
                            "29-betda «ko‘k-lam» (bahor) so‘zi «o‘» unli harfi ishtirokida berilgan.",
                        ),
                        q(
                            "Kavsar Turdiyevaning «Sayrga chiqamiz» she’rida bolalar osmonda nimada uchadilar?",
                            "Samolyotda",
                            ["Kemada", "Poyezdda", "Velosipedda"],
                            "27-betdagi she’rda: «Osmonlarni quchamiz, Samolyotda uchamiz», — deb yozilgan.",
                        ),
                    ],
                },
                {
                    "title": "Dd va Uu harflari: «Dalada» hamda «Odobli bo‘l»",
                    "summary": "Dd undoshi, Uu unlisi, dehqon mehnati hamda tartib-intizomli bo‘lish o‘gitlari.",
                    "book_page": "30–33-betlar",
                    "estimated_minutes": 13,
                    "paragraphs": [
                        (
                            "30–31-betlarda jarangli «Dd» undosh harfini o‘rganamiz: «da-la», «don», «do‘l», "
                            "«do-ri», «do‘-kon», «da-nak», «do‘-la-na», «da-ro-mad». «Dalada» matnida "
                            "Madina keng dalaga borib, mo‘l pishgan donni kombaynda o‘rayotgan Odil amakini "
                            "ko‘rgani hikoya qilinadi. Kombayn — bug‘doyni o‘rib, donini ajratib beradigan "
                            "ulkan qishloq xo‘jaligi mashinasidir."
                        ),
                        (
                            "31-betdagi «Odobli bo‘l» matnida Damin bilan Odilning namunali xulqi maqtaladi: "
                            "«Damin bilan Odil — odobli bolalar. Odobli bolalar tartibli bo‘ladilar. Odobli, "
                            "tartibli bo‘l.» Demak, o‘quv qurollarini joy-joyiga qo‘yish, kattalarni hurmat "
                            "qilish va vaqtida dars tayyorlash odobli bolaning belgisidir."
                        ),
                        (
                            "32–33-betlarda yana bir unli harf — «Uu» bilan tanishamiz: «un», «u-ka», "
                            "«tul-ki», «tur-na», «uk-ki», «kun», «tun». Shuningdek, Umar bilan Umid "
                            "aka-uka ekanini o‘qib, o‘zaro ahil mehnat qilish oilaga quvonch keltirishini, "
                            "quyosh esa Yerga yorug‘lik va issiqlik ulashishini bilib olamiz."
                        ),
                    ],
                    "key_rules": [
                        "«Dd» — undosh harf (dala, don, do‘kon, Dilbar, Damin).",
                        "«Uu» — unli harf bo‘lib, og‘izni oldinga cho‘chchaytirib, to‘siqsiz aytiladi (un, uka, kun, tun).",
                        "Kombayn — dalada pishgan bug‘doyni o‘radigan va yanchadigan mashina.",
                        "Odobli bolalar har bir ishda sarishta va tartibli bo‘ladilar.",
                    ],
                    "examples": [
                        {
                            "title": "Qarama-qarshi ma’noli so‘zlar (32-bet)",
                            "text": "kun — tun; aka — uka; ustida — orqasida (Bulut ustida / Bulut orqasida).",
                        },
                        {
                            "title": "Ismlar imlosi (31–33-betlar)",
                            "text": "Dil-bar, Di-no-ra, A-do-lat, Da-min, Mu-ni-ra, U-mid, U-mar.",
                        },
                    ],
                    "quiz": [
                        q(
                            "30-betdagi «Dalada» matnida Odil amaki kombaynda nima o‘radi?",
                            "Pishgan don (bug‘doy)",
                            ["Paxta tolasi", "Mevali daraxt shoxi", "Polizdagi tarvuz"],
                            "«Dalada don mo‘l» matnida Odil amaki kombaynda daladagi donni o‘rishi bayon etilgan.",
                        ),
                        q(
                            "«Tulki», «turna», «ukki» so‘zlarining barchasi nimani bildiradi?",
                            "Hayvon va qushlar nomini",
                            ["O‘quv qurollari nomini", "Shahar va qishloqlar nomini", "Transport turlari nomini"],
                            "Tulki — yovvoyi hayvon, turna va ukki esa qushlar nomidir (32-bet).",
                        ),
                        q(
                            "Quyidagi harflar qatoridan faqat UNLI harflarni toping.",
                            "O, A, I, O‘, U",
                            ["T, L, B, K, R", "D, M, N, B, L", "O, T, A, R, K"],
                            "O, A, I, O‘ va U — unli tovushlarni ifodalovchi harflardir.",
                        ),
                    ],
                },
            ],
            "midterm_title": "2-bob yuzasidan oraliq nazorat: Asosiy harflar va matnlar",
            "midterm_description": "Tt, Ll, Bb, Kk, Rr, O‘o‘, Dd, Uu harflari va o‘qish matnlari bo‘yicha test.",
            "midterm_questions": [
                q(
                    "«Ko‘klam» so‘zining ma’nodoshi qaysi fasl nomiga to‘g‘ri keladi?",
                    "Bahor",
                    ["Qish", "Kuz", "Yoz"],
                    "O‘zbek tilida «ko‘klam» so‘zi tabiat ko‘karadigan bahor faslini bildiradi.",
                ),
                q(
                    "Quyidagi so‘zlardan qaysi biri uch bo‘g‘indan iborat?",
                    "ta-bi-at",
                    ["ki-tob", "mak-tab", "ko‘l"],
                    "«Ta-bi-at» so‘zida uchta unli (a, i, a) bor va u 3 bo‘g‘inga bo‘linadi.",
                ),
                q(
                    "31-betdagi «Odobli bo‘l» matniga ko‘ra, odobli bolalar qanday bo‘ladilar?",
                    "Tartibli bo‘ladilar",
                    ["Shoshqaloq bo‘ladilar", "Erinchoq bo‘ladilar", "Uyquchi bo‘ladilar"],
                    "Matnda: «Odobli bolalar tartibli bo‘ladilar. Odobli, tartibli bo‘l», — deyilgan.",
                ),
                q(
                    "«Kun» so‘ziga qarama-qarshi ma’noli bo‘lgan bir bo‘g‘inli so‘zni toping.",
                    "tun",
                    ["un", "non", "don"],
                    "32-betda «Uu» harfi mavzusida «kun» va uning ziddi «tun» juftligi berilgan.",
                ),
            ],
        },
        {
            "title": "3-bob. Harf birikmalari, yangi undoshlar va tutuq belgisi",
            "description": (
                "Yy, Ee, Gg, Ss, Hh, Pp, Qq, Jj, G‘g‘, Zz, Vv, Xx, Ff harflari, "
                "Ng, Sh, Ch harf birikmalari hamda tutuq belgisi (’) qoidalari."
            ),
            "page_range": "34–67-betlar",
            "lessons": [
                {
                    "title": "Yy, Ee, Gg, Ss, Hh harflari va «Ng» harf birikmasi",
                    "summary": "Oltinchi unli Ee, «Ng» tovushi, bayrog‘imiz ranglari, bekat odobi va mehnat maqollari.",
                    "book_page": "34–45-betlar",
                    "estimated_minutes": 15,
                    "paragraphs": [
                        (
                            "34–39-betlarda «Yy» undoshi («yurt», «yo‘l», «bay-ram»), oltinchi unli harfimiz "
                            "«Ee» («e-kin», «er-tak» va erinchoqlikdan qaytaruvchi «“Eee” dema» she’ri) hamda "
                            "«Gg» harfi («gul», «gul-don», «gi-lam», «gerb») bilan tanishamiz. Shuning bilan "
                            "o‘zbek tilidagi barcha 6 ta unli harfni (a, e, i, o, u, o‘) to‘liq bilib oldik!"
                        ),
                        (
                            "40–41-betlarda «Ng ng» harf birikmasini o‘rganamiz. U ikkita belgi (n va g) bilan "
                            "yozilsa-da, bitta yaxlit burun tovushini bildiradi: «tong», «rang», «teng», «keng», "
                            "«si-ngil», «ko‘-ngil», «bod-ring». Bo‘g‘in ko‘chirganda «ng» bir-biridan ajratilmaydi! "
                            "Shu sahifada Muxtor Xudoyqulovning «Bayrog‘imiz» she’ri orqali O‘zbekiston "
                            "bayrog‘idagi moviy, oq va yashil ranglarni, «Bekatda» hikoyasida esa Erkinning "
                            "Karim otaga joy berib duo olganini («Oltin olma, duo ol») o‘rganamiz."
                        ),
                        (
                            "42–45-betlarda «Ss» («sut», «so-at», «sa-lom» — «Odob boshi — Assalom») va "
                            "bo‘g‘iz undoshi «Hh» («hu-mo», «hu-nar», «ha-lol», «mehr», «mo-hir») harflari "
                            "berilgan. Xalqimizning «Hunar — hunardan unar», «Mehnat, mehnatning tagi — rohat» "
                            "degan dono maqollari har bir ishni halol va qunt bilan bajarishga chorlaydi."
                        ),
                    ],
                    "key_rules": [
                        "O‘zbek tilida 6 ta unli harf bor: a, e, i, o, u, o‘.",
                        "«Ng» — ikki harfdan tuzilgan bitta undosh tovush; bo‘g‘inga ajratilganda birga yoziladi: si-ngil, ko‘-ngil.",
                        "O‘zbekiston Respublikasi Davlat bayrog‘ida moviy, oq, yashil yo‘llar va qizil hoshiya chiziqlar hamda yarim oy va 12 yulduz aks etgan.",
                        "Jamoat joylarida va bekatda kattalarga joy berish — yuksak odob belgisidir («Oltin olma, duo ol»).",
                    ],
                    "examples": [
                        {
                            "title": "«Ng» harf birikmasini bo‘g‘inlash (40-bet)",
                            "text": "tong (1 bo‘g‘in, 3 ta tovush: t-o-ng), si-ngil (2 bo‘g‘in), ko‘-ngil (2 bo‘g‘in), ta-rang (2 bo‘g‘in).",
                        },
                        {
                            "title": "Xalq maqollari (41–45-betlar)",
                            "text": "«Oltin olma, duo ol», «Hunar — hunardan unar», «Mehnat, mehnatning tagi — rohat».",
                        },
                    ],
                    "quiz": [
                        q(
                            "«Singil» va «ko‘ngil» so‘zlari bo‘g‘inlarga qanday to‘g‘ri ajratiladi?",
                            "si-ngil, ko‘-ngil",
                            ["sin-gil, ko‘n-gil", "sing-il, ko‘ng-il", "s-ingil, k-o‘ngil"],
                            "40-betda ko‘rsatilganidek, «ng» bitta yaxlit tovush bo‘lgani uchun bo‘g‘in ajratishda birga qoladi: si-ngil, ko‘-ngil.",
                        ),
                        q(
                            "41-betdagi «Bekatda» hikoyasida Erkin Karim otaga qanday odob ko‘rsatdi?",
                            "O‘rnidan turib, keksa otaxonga joy berdi",
                            ["Avtobusga birinchi bo‘lib yugurib chiqdi", "Otaxonga qaramasdan o‘yin o‘ynab o‘tirdi", "Baland ovozda qo‘shiq aytdi"],
                            "Erkin Karim otani ko‘rib o‘rnidan turib joy berdi va otaxonning «Omon bo‘l, bolam» degan duosini oldi.",
                        ),
                        q(
                            "Muxtor Xudoyqulovning «Bayrog‘imiz» she’riga ko‘ra, bayrog‘imizdagi moviy rang nimaning ramzidir?",
                            "Mangu musaffo osmon va obihayot (suv) ramzi",
                            ["Qishdagi qalin qor ramzi", "Kuzgi oltin xazonlar ramzi", "Tog‘dagi qoyatoshlar ramzi"],
                            "40-betdagi she’rda: «Moviy rang — mangu osmon, Obihayot ramzidir», — deyilgan.",
                        ),
                    ],
                },
                {
                    "title": "«Sh» va «Ch» harf birikmalari hamda Pp, Qq, Jj, G‘g‘ harflari",
                    "summary": "Shaxmat o‘yini, yurt posbonlari, qurbaqa va baqa farqi hamda mehnatsevarlik.",
                    "book_page": "46–57-betlar",
                    "estimated_minutes": 15,
                    "paragraphs": [
                        (
                            "46–49-betlarda «Sh sh» harf birikmasi («shod», «osh», «ku-rash», «ku-mush») va "
                            "«Pp» harfi («pil-la», «pi-yo-la», «pos-bon», «par-ta», «ko‘p-rik») bilan tanishamiz. "
                            "«Mashhur o‘yin» matnida aql charxi bo‘lgan ikki kishilik shaxmat o‘yini haqida, "
                            "«Kemiroy» ertagida esa omborga kirib shishib ketib teshikdan chiqolmay qolgan "
                            "ochko‘z kalamush haqida o‘qiymiz. «Yurt posbonlari» matni esa ona diyorimiz "
                            "sarhadlarini sergak asraydigan harbiylarimizga hurmat uyg‘otadi."
                        ),
                        (
                            "50–53-betlarda «Qq» harfi («qu-yosh», «qa-lam», «qal-poq», «qur-ba-qa») va "
                            "«Ch ch» harf birikmasi («choy», «chi-roq», «chu-mo-li», «chaq-moq») o‘rgatiladi. "
                            "Qiziqarli ilmiy ma’lumot: qurbaqaning terisi bo‘rtmalar bilan qoplangan va u "
                            "baqadan kattaroq bo‘ladi, baqaning terisi esa silliq bo‘ladi! «Charos chaqqon» "
                            "matnida erta turib uyni sarishtalagan qizchani onasi «chaqqonim» deb erkalaydi."
                        ),
                        (
                            "54–57-betlarda «Jj» («jo‘-ja», «ja-sur», «jay-ron») hamda «G‘g‘» («g‘al-la», "
                            "«tog‘», «bog‘», «g‘o-lib», «g‘a-la-ba») harflarini o‘zlashtiramiz. 55-betda "
                            "ruchkasini unutib qo‘ygan o‘rtog‘i Jamolga ortiqcha ruchkasini bermagan qizg‘anchiq "
                            "Jasurning xatosini tahlil qilamiz, 56-betda esa «Bugun o‘qiyman, keyin o‘ynayman» "
                            "deydigan g‘ayratli boladan o‘rnak olamiz."
                        ),
                    ],
                    "key_rules": [
                        "«Sh» va «Ch» — ikki belgidan iborat bo‘lsa ham, bittadan yaxlit undosh tovushni bildiradi (osh — 2 ta tovush; choy — 3 ta tovush).",
                        "«G‘g‘» — chuqur til orqa undosh harfi bo‘lib, «Gg» harfidan farqlanadi (gul — g‘o-lib, bog‘ — tog‘).",
                        "Do‘st qiynalganda o‘quv qurolini berib turish — chin o‘rtoqlik va saxiylik fazilatidir.",
                        "G‘ayratli o‘quvchi bugungi ish va darsni ertaga qoldirmaydi.",
                    ],
                    "examples": [
                        {
                            "title": "Harf va tovush soni (46, 52-betlar)",
                            "text": "«shod» — 4 ta belgi, lekin 3 ta tovush (sh-o-d); «choy» — 4 ta belgi, lekin 3 ta tovush (ch-o-y).",
                        },
                        {
                            "title": "Dangasa bilan g‘ayratli (56-bet)",
                            "text": "Dangasa: «Bugun o‘ynayman, ertaga o‘qirman». G‘ayratli: «Bugun o‘qiyman, vazifani tugatib o‘ynayman».",
                        },
                    ],
                    "quiz": [
                        q(
                            "«Choy» so‘zida nechta tovush bor?",
                            "3 ta tovush (ch, o, y)",
                            ["4 ta tovush (c, h, o, y)", "2 ta tovush (ch, oy)", "5 ta tovush"],
                            "«Ch» harf birikmasi bitta undosh tovushni bildiradi, shuning uchun «choy» so‘zida ch, o, y — 3 ta tovush bor.",
                        ),
                        q(
                            "50-betdagi ma’lumotga ko‘ra, qurbaqa baqadan nimasi bilan farq qiladi?",
                            "Qurbaqaning terisi bo‘rtmali va o‘zi kattaroq, baqaning terisi esa silliq bo‘ladi",
                            ["Qurbaqa osmonda uchadi, baqa esa uchmaydi", "Qurbaqaning qanoti bor, baqaning shoxi bor", "Ularning orasida hech qanday farq yo‘q"],
                            "50-betda qurbaqaning terisi bo‘rtmalar bilan qoplangani va kattaroqligi, baqaning terisi silliq bo‘lishi yozilgan.",
                        ),
                        q(
                            "56-betdagi «Dangasa bilan g‘ayratli» matnida dangasa bola nima deydi?",
                            "«Bugun o‘ynayman, ertaga o‘qirman»",
                            ["«Hozir darsimni tayyorlab qo‘yaman»", "«Onamga uy ishlarida yordamlashaman»", "«Kutubxonadan yangi kitob olib o‘qiyman»"],
                            "Dangasa bola o‘qishni ertaga surib: «Bugun o‘ynayman, ertaga o‘qirman», — deydi.",
                        ),
                    ],
                },
                {
                    "title": "Zz, Vv, Xx, Ff harflari va tutuq belgisi (’)",
                    "summary": "So‘nggi undosh harflar, «Yaxshi bola» o‘giti, pushti flamingo siri va tutuq belgisi vazifasi.",
                    "book_page": "58–67-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        (
                            "58–61-betlarda «Zz» («ziy-rak», «o‘z-bek», «zeb-ra» va mehnatkash qiz haqidagi "
                            "«Zumrad bilan Qimmat» o‘zbek xalq ertagi) hamda «Vv» («va-tan», «vo-diy», «to-vus», "
                            "«vi-lo-yat») harflarini o‘rganamiz. Vatanimizni mehribon onaga qiyoslab, yangi "
                            "ekilgan nihollarni sindirmasdan mehr bilan sug‘orib parvarishlashni o‘zlashtiramiz."
                        ),
                        (
                            "62–65-betlarda «Xx» («xat», «xa-ri-ta», «pax-ta», «xa-zi-na»; yong‘oqxo‘r "
                            "«Olmaxon» she’ri) va ma’rifatparvar bobomiz Abdulla Avloniyning «Yaxshi bola» "
                            "o‘giti berilgan: yaxshi bola o‘qish va mehnatni sevadi, ozoda yuradi, salomni "
                            "kanda qilmaydi, vaqtni qadrlaydi. «Ff» harfi sahifasida («fil», «fan», «fasl», "
                            "«of-tob», «fa-zo») kulrang tug‘iladigan flamingo qushi pushti rangli mayda "
                            "qisqichbaqalarni yegani uchun patlari chiroyli pushti tusga kirishini bilib olamiz!"
                        ),
                        (
                            "66–67-betlarda tutuq belgisi («’») bilan tanishamiz. Tutuq belgisi tovush "
                            "bildirmaydi, ammo so‘zda juda muhim vazifa bajaradi: u unli tovushdan keyin kelsa, "
                            "o‘sha unlini biroz cho‘zib aytishga (masalan: «a’lo», «ta’lim», «ma’no», «Ra’no»), "
                            "undoshdan keyin kelsa, bo‘g‘inni ajratib talaffuz qilishga («mash’al», «jur’at», "
                            "«sur’at», «Tal’at») xizmat qiladi."
                        ),
                    ],
                    "key_rules": [
                        "«Hh» bo‘g‘izda yumshoq aytiladi (hunar, halol), «Xx» esa til orqasida xirillabroq aytiladi (xat, xarita, paxta).",
                        "Tutuq belgisi (’) harf emas, lekin so‘z ma’nosini va to‘g‘ri talaffuzini belgilaydi (ta’lim, a’lo, jur’at, sur’at).",
                        "Tutuq belgisi unlidan keyin unlini cho‘zibroq, undoshdan keyin esa keyingi unlidan ajratib aytishni bildiradi.",
                        "Yaxshi bola salomni kanda qilmaydi, vaqtni qadrlaydi va hammaga yaxshilik tilaydi (Abdulla Avloniy).",
                    ],
                    "examples": [
                        {
                            "title": "Tutuq belgili so‘zlar va bo‘g‘in (66-bet)",
                            "text": "a’-lo, e’-lon, ta’-lim, Ra’-no; mash’-al, jur’-at, sur’-at, Tal’-at.",
                        },
                        {
                            "title": "Flamingo siri (65-bet)",
                            "text": "Flamingo polaponi tug‘ilganda kulrang bo‘ladi, pushti rangli mayda qisqichbaqalar bilan oziqlangach pushti rangga kiradi.",
                        },
                    ],
                    "quiz": [
                        q(
                            "65-betdagi «Flamingo nega pushti rang?» matniga ko‘ra, kulrang tug‘ilgan flamingo nimaning hisobiga pushti rangga kiradi?",
                            "Pushti rangli mayda qisqichbaqalarni yegani uchun",
                            ["Quyoshda uzoq vaqt toblanib uxlagani uchun", "Qizil gullar bargiga ishqalangani uchun", "Odamlar uning patini bo‘yab qo‘ygani uchun"],
                            "65-betda flamingo pushti rangli mayda qisqichbaqalarni yegani sababli uning rangi sekin-asta pushti tusga kirishi tushuntirilgan.",
                        ),
                        q(
                            "Quyidagi so‘zlarning qaysi qatorida tutuq belgisi (’) to‘g‘ri qo‘llangan?",
                            "a’lo, ta’lim, mash’al, jur’at",
                            ["kit’ob, mak’tab, daftar’", "bo‘r’i, ko‘k’lam, o‘r’ik", "ol’ma, an’or, uz’um"],
                            "66-betda «a’lo», «e’lon», «ta’lim», «mash’al», «jur’at», «sur’at» so‘zlari tutuq belgisi bilan yozilishi o‘rgatilgan.",
                        ),
                        q(
                            "Abdulla Avloniyning «Yaxshi bola» matnida (63-bet) yaxshi bolaning qaysi fazilatlari sanab o‘tilgan?",
                            "O‘qish va mehnatni sevadi, ozoda yuradi, salomni kanda qilmaydi, vaqtni qadrlaydi",
                            ["Kech turadi, darsga kechikadi va vaqtni behuda o‘tkazadi", "Faqat shirinlik yeb, kompyuter o‘ynab o‘tiradi", "O‘quv qurollarini o‘rtoqlaridan qizg‘anadi"],
                            "63-betda Abdulla Avloniy yaxshi bolaning mehnatsevar, ozoda, salomli va vaqt qadriga yetuvchi bo‘lishini ta’kidlagan.",
                        ),
                    ],
                },
            ],
            "midterm_title": "3-bob yuzasidan oraliq nazorat: Harf birikmalari va tutuq belgisi",
            "midterm_description": "Ng, Sh, Ch harf birikmalari, yangi undoshlar va tutuq belgisi qoidalari sinovi.",
            "midterm_questions": [
                q(
                    "O‘zbek alifbosidagi ikki belgidan tuzilgan harf birikmalari to‘liq ko‘rsatilgan qatorni toping.",
                    "Sh, Ch, Ng",
                    ["O‘, G‘, Tt", "Sh, O‘, G‘", "Ch, Ff, Xx"],
                    "O‘zbek lotin yozuvida Sh, Ch va Ng ikki harf belgisidan tuzilgan harf birikmalaridir.",
                ),
                q(
                    "Tutuq belgisi undosh harfdan keyin kelgan so‘zni toping.",
                    "mash’al",
                    ["a’lo", "ta’lim", "Ra’no"],
                    "«Mash’al» so‘zida tutuq belgisi «sh» undoshidan keyin kelib, bo‘g‘inni «al» qismidan ajratib talaffuz qilishga xizmat qiladi.",
                ),
                q(
                    "«Zumrad bilan Qimmat» o‘zbek xalq ertagida mehnatkash va odobli qizning ismi nima?",
                    "Zumrad",
                    ["Qimmat", "Ra’no", "Yayra"],
                    "59-betda keltirilgan ertakda cholning qizi Zumrad mehnatsevarligi va xushxulqligi bilan barchaga ibrat bo‘ladi.",
                ),
                q(
                    "62-betdagi Muxtor Xudoyqulovning «Olmaxon» she’rida olmaxon qayerda yashashi va nimani yaxshi ko‘rishi aytilgan?",
                    "O‘rmonda yashaydi va yong‘oqni yaxshi ko‘radi",
                    ["Suv ostida yashaydi va suvo‘t yeydi", "Cho‘lda yashaydi va yantoq yeydi", "Muzlikda yashaydi va baliq tutadi"],
                    "She’rda: «Yashash joyim o‘rmonda, Juda yong‘oqxo‘rman-da», — deb ta’riflangan.",
                ),
            ],
        },
        {
            "title": "4-bob. O‘zbek alifbosi va badiiy o‘qish sahifalari",
            "description": (
                "29 ta harf va tutuq belgisidan iborat o‘zbek alifbosi tartibi, kitobsevarlik, "
                "do‘stlik, tabiat she’rlari va xalq topishmoqlari."
            ),
            "page_range": "68–79-betlar",
            "lessons": [
                {
                    "title": "O‘zbek alifbosi tartibi: 29 ta harf va tutuq belgisi",
                    "summary": "Alifbodagi harflarning qat’iy ketma-ketligi, nomlanishi va savodxonlik quvonchi.",
                    "book_page": "68–71-betlar",
                    "estimated_minutes": 13,
                    "paragraphs": [
                        (
                            "Tabriklaymiz, aziz o‘quvchi! Siz barcha harflarni o‘rganib bo‘ldingiz. 68-betda "
                            "harflarning qat’iy belgilangan tartibda joylashgan ro‘yxati — O‘ZBEK ALIFBOSI "
                            "berilgan. Alifbomizda jami 29 ta harf va 1 ta tutuq belgisi («’») bor. Harflardan "
                            "6 tasi unli (Aa, Ee, Ii, Oo, Uu, O‘o‘) va 23 tasi undosh harflardir."
                        ),
                        (
                            "Alifbomiz «Aa (a)», «Bb (be)», «Dd (de)», «Ee (e)», «Ff (ef)» harflari bilan "
                            "boshlanadi. Oxirgi o‘rinlarda esa o‘ziga xos harflar va harf birikmalari joylashgan: "
                            "«O‘o‘», «G‘g‘», «Sh sh», «Ch ch», «Ng ng» va eng so‘ngida tutuq belgisi («’»). "
                            "Alifbo tartibini yoddan bilish lug‘atdan kerakli so‘zni, kutubxonadan kitobni "
                            "yoki sinf jurnalidan familiyalarni tez topishga yordam beradi."
                        ),
                        (
                            "69–71-betlarda «Mana, endi alifbodan chiqib qoldi savodim, Bag‘ishlayman senga, "
                            "Vatan, bor bilimim, sabotim!» degan faxrli satrlarni hamda qishin-yozin yashil "
                            "yaproqlari ninacha bo‘lib turadigan «Archa» haqidagi quvnoq Yangi yil she’rini "
                            "ifodali o‘qiymiz."
                        ),
                    ],
                    "key_rules": [
                        "Harflarning muayyan qat’iy tartibda joylashuvi alifbo deyiladi.",
                        "O‘zbek lotin alifbosida 29 ta harf (6 ta unli, 23 ta undosh) va tutuq belgisi (’) mavjud.",
                        "Alifbo Aa, Bb, Dd bilan boshlanib, O‘o‘, G‘g‘, Sh sh, Ch ch, Ng ng va tutuq belgisi (’) bilan yakunlanadi.",
                    ],
                    "examples": [
                        {
                            "title": "So‘zlarni alifbo tartibida joylashtiramiz (68-bet)",
                            "text": "Anor, Bino, Dala, Ekin, Fil, Gul, Hunar — birinchi harflariga ko‘ra A, B, D, E, F, G, H tartibida turibdi.",
                        },
                        {
                            "title": "«Archa» she’ridan (70-bet)",
                            "text": "«Salom senga, ko‘k archa, Qishin-yozin yashnaysan. Yaproqlaring ninacha, Yasangansan, go‘zalsan.»",
                        },
                    ],
                    "quiz": [
                        q(
                            "O‘zbek lotin alifbosida nechta harf bor?",
                            "29 ta harf (va tutuq belgisi)",
                            ["26 ta harf", "33 ta harf", "24 ta harf"],
                            "68-betdagi «ALIFBO» jadvalida 29 ta harf va eng oxirida tutuq belgisi keltirilgan.",
                        ),
                        q(
                            "O‘zbek alifbosida «Bb» harfidan keyin qaysi harf keladi?",
                            "Dd",
                            ["Cc", "Ee", "Ff"],
                            "68-betdagi o‘zbek alifbosi tartibida Aa, Bb dan keyin uchinchi bo‘lib Dd harfi keladi.",
                        ),
                        q(
                            "70-betdagi she’rda qishin-yozin yashnab turadigan va yaproqlari ninaga o‘xshaydigan qaysi daraxt madh etilgan?",
                            "Archa",
                            ["O‘rik", "Olma", "Shaftoli"],
                            "«Archa-archa, jon archa, Yaproqlaring ninacha, Qishin-yozin yashnaysan», — deb archa tasvirlangan.",
                        ),
                    ],
                },
                {
                    "title": "Kitobsevarlik, aqlli kompyuter va chin do‘stlik",
                    "summary": "Kitobning ezgulikka yetaklashi, kompyuterdan oqilona foydalanish, do‘stlik maqollari va yosh yozuvchi Adora.",
                    "book_page": "72–75-betlar",
                    "estimated_minutes": 13,
                    "paragraphs": [
                        (
                            "72-betdagi hikoyada bir qizcha bolalar yozuvchisiga 20 yil davomida juda ko‘p "
                            "insonlar qo‘lma-qo‘l o‘qigan kitobni ko‘rsatib, dastxat so‘raydi. Yozuvchi bundan "
                            "behisob quvonadi, chunki ko‘p o‘qilgan kitob ko‘plab qalblarga ziyo ulashib, "
                            "insonlarni yaxshilikka yetaklagan bo‘ladi."
                        ),
                        (
                            "73-betdagi «Aqlli kompyuter» hikoyasida bolalar faqat g‘alati va bema’ni o‘yinlar "
                            "o‘ynayvergani uchun kompyuter: «Men bema’ni o‘yinlar uchun yaratilmaganman!» — deb "
                            "o‘chib qoladi. Demak, kompyuterdan bilim olish, rasm chizish, matn yozish va "
                            "foydali ma’lumotlar o‘rganish uchun oqilona foydalanish kerak."
                        ),
                        (
                            "74–75-betlarda Yo‘ldosh Sultonovning «Do‘stlik» she’ri («Do‘stlik — quyosh, "
                            "do‘stlik bu — nur») hamda «Qush qanoti bilan, odam do‘sti bilan», «Do‘stsiz "
                            "boshim — tuzsiz oshim» maqollari berilgan. «Raqqos barmoqlar» matnida esa "
                            "birinchi kitobini 7 yoshida, «Raqqos barmoqlar» kitobini 8 yoshida yozgan "
                            "iste’dodli qizcha Adora haqida o‘qib, bolalikdanoq katta maqsadlar sari "
                            "intilish mumkinligiga ishonch hosil qilamiz."
                        ),
                    ],
                    "key_rules": [
                        "Kitob — insonni yaxshilik va ma’rifatga yetaklovchi eng yaqin do‘stdir.",
                        "Kompyuterdan vaqtni zoye qiladigan o‘yinlar uchun emas, bilim va ijod uchun foydalanish lozim.",
                        "Inson do‘stlari bilan kuchli va baxtli: «Qush qanoti bilan, odam do‘sti bilan».",
                    ],
                    "examples": [
                        {
                            "title": "Do‘stlik haqida maqollar (74-bet)",
                            "text": "1) «Qush qanoti bilan, odam do‘sti bilan.» 2) «Do‘stsiz boshim — tuzsiz oshim.»",
                        },
                        {
                            "title": "Yosh ijodkor Adora (75-bet)",
                            "text": "Adora ilk kitobini 7 yoshida, «Raqqos barmoqlar» nomli kitobini esa 8 yoshida yozib, hatto kattalarga saboq o‘tgan.",
                        },
                    ],
                    "quiz": [
                        q(
                            "73-betdagi hikoyada «Aqlli kompyuter» nima sababdan xafa bo‘lib o‘chib qoladi?",
                            "Bolalar unda faqat bema’ni o‘yinlar o‘ynayvergani uchun",
                            ["Elektr chirog‘i uzilib qolgani uchun", "Bolalar unda ilm va dars tayyorlagani uchun", "Xona derazasi ochiq qolgani uchun"],
                            "Kompyuter: «Men bema’ni o‘yinlar uchun yaratilmaganman», — deb o‘chib qoladi va foydali ishlar uchun xizmat qilishni xohlaydi.",
                        ),
                        q(
                            "«Qush qanoti bilan, odam ... bilan» maqolida tushirib qoldirilgan so‘zni toping.",
                            "do‘sti",
                            ["uyqusi", "kiyimi", "o‘yinchog‘i"],
                            "74-betda «Qush qanoti bilan, odam do‘sti bilan» xalq maqoli keltirilgan.",
                        ),
                        q(
                            "75-betdagi «Raqqos barmoqlar» matni qahramoni Adora o‘zining birinchi kitobini necha yoshida yozgan?",
                            "7 yoshida",
                            ["15 yoshida", "20 yoshida", "12 yoshida"],
                            "Matnda Adora birinchi kitobini 7 yoshida, «Raqqos barmoqlar» kitobini esa 8 yoshida yozgani aytilgan.",
                        ),
                    ],
                },
                {
                    "title": "Tabiat she’rlari, topishmoqlar va Vatan madhi",
                    "summary": "Erkin Vohidov va Anvar Obidjon she’rlari, ziyraklik topishmoqlari hamda Zafar Diyorning Vatan she’ri.",
                    "book_page": "76–79-betlar",
                    "estimated_minutes": 13,
                    "paragraphs": [
                        (
                            "76–77-betlarda sevimli shoirlarimizning tabiat ne’matlari haqidagi she’rlarini "
                            "o‘qiymiz. Erkin Vohidov bo‘yin cho‘zgan baland «Qarag‘ay», osmonga tirgakday "
                            "tik o‘sgan «Terak» («Men terakman, terakman, Men hammaga kerakman») va shirin "
                            "qantak «O‘rik» daraxtlarini jonlantirib tasvirlaydi. Anvar Obidjonning «Uzum» "
                            "she’rida esa marjonday uzum donalari quritilganda shifobaxsh mayiz bo‘lishi "
                            "(«Quritsangiz, mayizman, Dasturxonga fayzman») va «Makkajo‘xori» tasvirlanadi."
                        ),
                        (
                            "78-betda aqlni charxlovchi xalq topishmoqlari joylashgan. Birinchisi: «Tunda "
                            "ko‘rib, cho‘g‘ deysan, Tongda ko‘rib, yo‘q deysan» — bu tungi osmondagi YULDUZ! "
                            "Ikkinchisi: «Tanga-tanga to‘ni bor, mittigina ko‘zi bor, suzsa, suvlar jimirlar» — "
                            "bu BALIQ! Uchinchisi: «O‘lgudayin ayyorman, o‘rmon ichra sayyorman, dumim "
                            "supurgisifat» — bu ayyor TULKI!"
                        ),
                        (
                            "«Alifbe» darsligimiz 79-betda Zafar Diyorning Vatan haqidagi go‘zal she’ri bilan "
                            "yakunlanadi: «Vatan agar bo‘lsa bir chaman, Siz qo‘ynida xandon g‘unchalar». "
                            "Shoir yosh avlod kelajakda yuksaklarga parvoz etib, ona O‘zbekistonimiz shuhratini "
                            "butun olamga taratishiga katta ishonch bildiradi."
                        ),
                    ],
                    "key_rules": [
                        "Topishmoq — narsa yoki hodisaning muhim belgilari yashirin va qiyoslab aytiladigan aql charxi mashqidir.",
                        "Uzum mevasini oftobda yoki soyada quritish orqali mayiz tayyorlanadi.",
                        "Ona Vatanni sevish — a’lo o‘qish, tabiatni asrash va yurt ravnaqiga hissa qo‘shishdan boshlanadi.",
                    ],
                    "examples": [
                        {
                            "title": "Topishmoq va javob (78-bet)",
                            "text": "«Tunda ko‘rib, cho‘g‘ deysan, Tongda ko‘rib, yo‘q deysan.» — Javobi: Yulduz.",
                        },
                        {
                            "title": "She’riy topilma (77-bet)",
                            "text": "Anvar Obidjon, «Uzum»: «Donalarim — marjoncha, Bir boshim naq bir jomcha. Quritsangiz, mayizman, Dasturxonga fayzman.»",
                        },
                    ],
                    "quiz": [
                        q(
                            "«Tunda ko‘rib, cho‘g‘ deysan, Tongda ko‘rib, yo‘q deysan» topishmog‘ining javobi nima?",
                            "Yulduz",
                            ["Bulut", "Kamalak", "Daraxt"],
                            "Yulduzlar tunda cho‘g‘dek miltillab ko‘rinadi, tong yorishgach esa ko‘rinmay qoladi (78-bet).",
                        ),
                        q(
                            "Anvar Obidjonning «Uzum» she’riga ko‘ra, uzum quritilganda nimaga aylanadi?",
                            "Mayizga",
                            ["Turshak (quritilgan o‘rik)ka", "Yong‘oqqa", "Bug‘doyga"],
                            "77-betda uzum tilidan: «Quritsangiz, mayizman, Dasturxonga fayzman», — deyilgan.",
                        ),
                        q(
                            "«Tanga-tanga to‘ni bor, mittigina ko‘zi bor, suzsa, suvlar jimirlar» topishmog‘ining javobini toping.",
                            "Baliq",
                            ["Tulki", "Olmaxon", "Qaldirg‘och"],
                            "Tanasi tangachalar bilan qoplangan va suvda suzadigan jonzot — baliqdir (78-bet).",
                        ),
                    ],
                },
            ],
            "midterm_title": "4-bob yuzasidan oraliq nazorat: Alifbo va badiiy matnlar",
            "midterm_description": "O‘zbek alifbosi tartibi, badiiy hikoyalar, she’rlar va topishmoqlar bo‘yicha sinov.",
            "midterm_questions": [
                q(
                    "O‘zbek alifbosining eng oxirida, tutuq belgisidan bitta oldin turadigan harf birikmasi qaysi?",
                    "Ng ng",
                    ["Sh sh", "Ch ch", "G‘ g‘"],
                    "68-betdagi alifbo jadvalida oxirgi harflar O‘o‘, G‘g‘, Sh sh, Ch ch, Ng ng va so‘ngra tutuq belgisi (’) tartibida keladi.",
                ),
                q(
                    "«O‘lgudayin ayyorman, o‘rmon ichra sayyorman, dumim supurgisifat» topishmog‘ining javobi qaysi hayvon?",
                    "Tulki",
                    ["Quyon", "Tipratikan", "Bo‘ri"],
                    "78-betdagi uchinchi topishmoqda dumi supurgisifat ayyor tulki ta’riflangan.",
                ),
                q(
                    "Erkin Vohidovning «Men hammaga kerakman, Osmon mening yelkamda, Men olamga tirgakman» misralari qaysi daraxt haqida?",
                    "Terak",
                    ["Anor", "Behi", "Archazor"],
                    "76-betdagi «Terak» she’rida bo‘ydor va tik terak daraxti shunday ta’riflangan.",
                ),
                q(
                    "Zafar Diyorning 79-betdagi she’rida Vatan bir chamanga qiyoslansa, bolajonlar nimaga o‘xshatiladi?",
                    "Chaman qo‘ynidagi xandon g‘unchalarga",
                    ["Osmondagi bo‘ronli bulutlarga", "Dengizdagi ulkan kemalarga", "Tog‘dagi qor uyumlariga"],
                    "She’r: «Vatan agar bo‘lsa bir chaman, Siz qo‘ynida xandon g‘unchalar», — misralari bilan boshlanadi.",
                ),
            ],
        },
    ],
    "final_title": "1-sinf «Alifbe» fanidan yakuniy nazorat testi",
    "final_description": "Butun «Alifbe» darsligi (tovushlar, harflar, bo‘g‘in, alifbo va matnlar) bo‘yicha yakuniy sinov.",
    "final_questions": [
        q(
            "O‘zbek tilida nechta unli tovush va harf bor?",
            "6 ta: a, e, i, o, u, o‘",
            ["5 ta: a, e, i, o, u", "7 ta: a, e, i, o, u, o‘, y", "4 ta: a, o, i, u"],
            "O‘zbek tilida a, e, i, o, u, o‘ — jami 6 ta unli harf mavjud.",
        ),
        q(
            "Quyidagi so‘zlardan qaysi biri alifbo tartibida birinchi bo‘lib yoziladi?",
            "Anor",
            ["Bodom", "Do‘lana", "Gilos"],
            "«Anor» so‘zi alifboning birinchi harfi «Aa» bilan boshlangani uchun ro‘yxat boshida keladi.",
        ),
        q(
            "«Maktabim» so‘zi nechta bo‘g‘inga ajraladi?",
            "3 ta bo‘g‘inga: mak-ta-bim",
            ["2 ta bo‘g‘inga: mak-tabim", "4 ta bo‘g‘inga: ma-kta-bi-m", "1 ta bo‘g‘inga"],
            "«Mak-ta-bim» so‘zida 3 ta unli (a, a, i) bor, demak u 3 ta bo‘g‘indan iborat.",
        ),
        q(
            "Qaysi qatordagi barcha so‘zlar bosh (katta) harf bilan yozilishi shart?",
            "O‘zbekiston, Toshkent, Komila, Bilol",
            ["kitob, daftar, maktab, sinf", "olma, uzum, o‘rik, shaftoli", "tulki, turna, jo‘ja, baliq"],
            "Davlat, shahar nomlari hamda kishilarning ismlari atoqli otlar bo‘lib, hamisha bosh harf bilan yoziladi.",
        ),
        q(
            "«Tong» so‘zida nechta harf belgisi va nechta tovush bor?",
            "4 ta belgi, 3 ta tovush (t, o, ng)",
            ["4 ta belgi, 4 ta tovush", "3 ta belgi, 3 ta tovush", "2 ta belgi, 2 ta tovush"],
            "«Tong» yozuvda t-o-n-g (4 ta belgi) bilan yoziladi, ammo «ng» bitta tovushni bildirgani uchun 3 ta tovush bor.",
        ),
        q(
            "«Ta’lim» so‘zidagi tutuq belgisi (’) qanday vazifani bajarmoqda?",
            "«a» unli tovushini biroz cho‘zib talaffuz qilishni bildirmoqda",
            ["Gap tugaganini bildiruvchi nuqta vazifasini bajarmoqda", "So‘zni so‘roq gapga aylantirmoqda", "Yangi unli harf qo‘shmoqda"],
            "Tutuq belgisi unli harfdan keyin kelganda o‘sha unli tovush biroz cho‘zib aytiladi.",
        ),
        q(
            "«Hunar — hunardan unar» va «Mehnat, mehnatning tagi — rohat» hikmatlari bolalarni nimaga o‘rgatadi?",
            "Hunar o‘rganishga va halol mehnatsevar bo‘lishga",
            ["Ishni ertaga surib ko‘p uxlashga", "O‘quv qurollarini tartibsiz tashlab qo‘yishga", "O‘rtoqlari bilan bahslashishga"],
            "44–45-betlardagi xalq maqollari kasb-hunar egallash va mehnatning mevasi totli bo‘lishini o‘rgatadi.",
        ),
        q(
            "Shaxmat o‘yini haqida «Alifbe» darsligida (46-bet) qanday ma’lumot berilgan?",
            "U ikki kishilik mashhur aql o‘yini bo‘lib, dunyo bo‘ylab millionlab kishilar o‘ynaydi",
            ["U faqat suv havzasida to‘p bilan o‘ynaladigan o‘yin", "Uni bir vaqtda o‘n bir kishi yugurib o‘ynaydi", "U faqat qishda muz ustida o‘ynaladi"],
            "46-betdagi «Mashhur o‘yin» matnida shaxmat ikki kishilik mashhur o‘yin ekani aytilgan.",
        ),
    ],
}


MATEMATIKA_SUBJECT: dict[str, Any] = {
    "grade_number": 1,
    "name": "Matematika",
    "slug": "1-sinf-matematika",
    "pdf_source": "1-sinf/Matematika.pdf",
    "icon": "calculator",
    "color": "#2563EB",
    "description": (
        "L. O‘rinboyeva va hammualliflarning 1-sinf «Matematika» darsligi (I–X boblar, 4–155-betlar) "
        "asosida to‘plamlar, 100 ichida sonlar va hisoblash amallari, geometrik shakllar, "
        "o‘lchov birliklari (cm, dm, m, kg, L) hamda jadvallar bilan ishlash kursi."
    ),
    "chapters": [
        {
            "title": "1-bob. Narsalar to‘plami va 1 dan 10 gacha sonlar",
            "description": (
                "Fazoda joylashuv, narsalarni xossalari bo‘yicha taqqoslash va to‘plamlarga ajratish, "
                "0 dan 10 gacha sonlar, juft-toq sonlar hamda hafta kunlari."
            ),
            "page_range": "4–33-betlar",
            "lessons": [
                {
                    "title": "Narsalarning joylashuvi, taqqoslash va to‘plamlarga ajratish",
                    "summary": "Ustida-ostida, o‘ngda-chapda tushunchalari hamda buyumlarni belgilari bo‘yicha guruhlash.",
                    "book_page": "4–13-betlar",
                    "estimated_minutes": 13,
                    "paragraphs": [
                        (
                            "Atrofimizdagi har bir narsaning o‘z joylashgan o‘rni bor. Darslikning 1-bobida "
                            "buyumlarning o‘zaro joylashuvini aniq so‘zlar bilan ifodalashni o‘rganamiz: "
                            "kitoblar stolning ustida, koptok stolning ostida, bolalar suv havzasi ichida, "
                            "kuchukcha uycha bilan daraxtning orasida joylashgan. Shuningdek, yuqorida — pastda, "
                            "oldida — orqasida hamda o‘ng qo‘l va chap qo‘l tomonlarni farqlaymiz."
                        ),
                        (
                            "8–10-betlarda narsalarni o‘lchami va og‘irligiga ko‘ra taqqoslaymiz: avtobus "
                            "yengil avtomobildan uzun, qizil qalam ko‘k qalamdan qisqa; avtomobil yo‘li keng, "
                            "piyodalar yo‘lagi tor; arqon ipdan yo‘g‘on, pishloq bo‘lagi non bo‘lagidan yupqa; "
                            "koptok havo sharidan og‘ir, shar esa koptokdan yengil."
                        ),
                        (
                            "11–13-betlarda umumiy xossaga (rangi, shakli, katta-kichikligi yoki vazifasi) ega "
                            "bo‘lgan narsalarni bitta guruhga — to‘plamga birlashtiramiz. Masalan, ruchka, "
                            "daftar va chizg‘ich — «o‘quv qurollari to‘plami», futbol to‘pi va raketka esa "
                            "«sport anjomlari to‘plami»ni tashkil qiladi."
                        ),
                    ],
                    "key_rules": [
                        "Fazoviy joylashuv so‘zlari: ustida — ostida, ichida — orasida, yuqorida — pastda, oldida — orqasida, o‘ngda — chapda.",
                        "Taqqoslash juftliklari: uzun — qisqa, keng — tor, baland — past, yo‘g‘on — ingichka, qalin — yupqa, og‘ir — yengil.",
                        "Umumiy belgi yoki vazifaga ega narsalar guruhi to‘plam deyiladi.",
                    ],
                    "examples": [
                        {
                            "title": "Ortiqchasini topamiz (13-bet)",
                            "text": "Ruchka, qalam, daftar, futbol to‘pi — bu yerda futbol to‘pi ortiqcha, chunki qolganlari o‘quv qurollari to‘plamiga kiradi.",
                        },
                        {
                            "title": "Chap va o‘ngni aniqlash (7-bet)",
                            "text": "O‘ngga burilganda o‘ng qo‘l tomonga, chapga burilganda esa yurak joylashgan chap qo‘l tomonga yuramiz.",
                        },
                    ],
                    "quiz": [
                        q(
                            "Kitob stolning ustida turibdi, koptok esa stolning tagiga dumalab ketdi. Koptok qayerda joylashgan?",
                            "Stolning ostida",
                            ["Stolning ustida", "Stolning ichida", "Shiftning yuqorisida"],
                            "5-betdagi tushunchaga ko‘ra, stol tagidagi buyum «stolning ostida» joylashgan bo‘ladi.",
                        ),
                        q(
                            "Olma, nok, banan va qalam berilgan. Narsalarni to‘plamga ajratganda qaysi buyum ortiqcha?",
                            "Qalam",
                            ["Olma", "Nok", "Banan"],
                            "Olma, nok va banan mevalar to‘plamiga kiradi, qalam esa o‘quv qurolidir.",
                        ),
                        q(
                            "Darslikning 9-betiga ko‘ra, yo‘g‘on arqon va ingichka ipni solishtirganda qaysi fikr to‘g‘ri?",
                            "Arqon ipdan yo‘g‘on",
                            ["Ip arqondan yo‘g‘on", "Arqon ipdan yengil", "Ikkalasining qalinligi mutlaqo teng"],
                            "9-betda «Arqon ipdan yo‘g‘on» misoli orqali yo‘g‘on va ingichka xossalari o‘rgatilgan.",
                        ),
                    ],
                },
                {
                    "title": "1 dan 10 gacha sonlar, 0 soni hamda juft va toq sonlar",
                    "summary": "Sanash tartibi, sonlar tarkibi, bo‘sh to‘plam belgisi (0) va juft-toq sonlarni ajratish.",
                    "book_page": "14–27-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        (
                            "Narsalarni sanash uchun 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 sonlaridan foydalanamiz. "
                            "Sonlarni 1 dan 10 gacha aytish to‘g‘ri tartibda sanash, 10 dan 1 gacha kamayib "
                            "aytish esa teskari tartibda sanash deyiladi. Har bir keyingi son o‘zidan oldingi "
                            "sondan 1 taga ko‘pdir."
                        ),
                        (
                            "Sonlarning tarkibini bilish tez hisoblash siri hisoblanadi! Masalan, 5 soni "
                            "4 va 1 dan yoki 3 va 2 dan iborat; 8 soni 5 va 3, 6 va 2 yoki 4 va 4 dan; "
                            "10 soni esa 9 va 1, 8 va 2, 7 va 3, 6 va 4 yoki 5 va 5 dan tashkil topadi. "
                            "24-betda «0» (nol) soni bilan tanishamiz: idishda yoki akvariumda bitta ham "
                            "narsa qolmaganda ularning soni 0 ga teng bo‘ladi."
                        ),
                        (
                            "27-betda juft va toq sonlarni ajratishni o‘rganamiz. Ikkitalab juft-juft qilib "
                            "ajratganda ortib qolmaydigan sonlar JUFT SONLAR deyiladi: 2, 4, 6, 8, 10. "
                            "Juftlaganda bittasi yakka ortib qoladigan sonlar esa TOQ SONLARdir: 1, 3, 5, 7, 9."
                        ),
                    ],
                    "key_rules": [
                        "Hech qanday buyum yo‘qligini «0» (nol) raqami ifodalaydi; 0 barcha sanash sonlaridan kichikdir.",
                        "10 sonining tarkibi: 10 = 9 + 1 = 8 + 2 = 7 + 3 = 6 + 4 = 5 + 5.",
                        "1 dan 10 gacha JUFT sonlar: 2, 4, 6, 8, 10.",
                        "1 dan 10 gacha TOQ sonlar: 1, 3, 5, 7, 9.",
                    ],
                    "examples": [
                        {
                            "title": "Qo‘shni sonlar (27-bet)",
                            "text": "4 — juft son. Uning qo‘shnilari bo‘lgan 3 va 5 esa toq sonlardir.",
                        },
                        {
                            "title": "7 sonining tarkibi (21-bet)",
                            "text": "7 bu: 6 va 1; 5 va 2; 4 va 3.",
                        },
                    ],
                    "quiz": [
                        q(
                            "1 dan 10 gacha bo‘lgan sonlar orasidan faqat JUFT sonlar yozilgan qatorni toping.",
                            "2, 4, 6, 8, 10",
                            ["1, 3, 5, 7, 9", "2, 3, 6, 7, 10", "0, 1, 2, 3, 4"],
                            "27-betga ko‘ra, ikkitalab juftlanadigan 2, 4, 6, 8, 10 sonlari juft sonlardir.",
                        ),
                        q(
                            "10 sonini hosil qilish uchun 6 ga nechta birlik yetishmaydi?",
                            "4",
                            ["3", "5", "2"],
                            "25-betdagi 10 soni tarkibiga ko‘ra, 10 bu 6 va 4 dir (6 + 4 = 10).",
                        ),
                        q(
                            "Akvariumda 3 ta baliq bor edi, ularning uchalasi ham boshqa idishga olindi. Akvariumda nechta baliq qoldi?",
                            "0 ta",
                            ["1 ta", "3 ta", "2 ta"],
                            "24-betdagi «0 soni» mavzusiga ko‘ra, bitta ham baliq qolmasa, bu 0 soni bilan ifodalanadi.",
                        ),
                    ],
                },
                {
                    "title": "Sonlarni taqqoslash («>», «<», «=») va hafta kunlari",
                    "summary": "Katta, kichik va teng belgilari hamda haftaning 7 kuni ketma-ketligi.",
                    "book_page": "28–33-betlar",
                    "estimated_minutes": 13,
                    "paragraphs": [
                        (
                            "Ikki to‘plamdagi narsalar sonini solishtirganda «ko‘p», «kam» va «teng» so‘zlaridan "
                            "foydalanamiz. Masalan, yaylovda 8 ta qo‘y va 5 ta sigir bo‘lsa, qo‘ylar sigirlardan "
                            "ko‘p, sigirlar qo‘ylardan kamdir. Matematikada buni qisqa va aniq yozish uchun "
                            "«>» (katta), «<» (kichik) va «=» (teng) belgilarini ishlatamiz."
                        ),
                        (
                            "Eslab qolish juda oson: «>» va «<» belgisining keng ochilgan og‘zi doimo KATTA "
                            "songa, uchli burni esa KICHIK songa qarab turadi! Masalan: 8 > 5 («sakkiz katta "
                            "beshdan»), 4 < 7 («to‘rt kichik yettidan»), 6 = 6 («olti teng oltiga»)."
                        ),
                        (
                            "33-betda vaqt o‘lchovi — hafta va uning 7 kuni bilan tanishamiz. Hafta kunlari "
                            "qat’iy tartibda almashinadi: 1 — Dushanba, 2 — Seshanba, 3 — Chorshanba, "
                            "4 — Payshanba, 5 — Juma, 6 — Shanba, 7 — Yakshanba. Yakshanba tugagach, yangi "
                            "hafta yana Dushanbadan boshlanadi."
                        ),
                    ],
                    "key_rules": [
                        "«>» — katta belgisi (9 > 7), «<» — kichik belgisi (3 < 6), «=» — teng belgisi (5 = 5).",
                        "Sonlar qatorida o‘ngroqda joylashgan har qanday son o‘zidan chapdagi sondan kattadir.",
                        "Bir haftada 7 kun bor: Dushanba, Seshanba, Chorshanba, Payshanba, Juma, Shanba, Yakshanba.",
                    ],
                    "examples": [
                        {
                            "title": "Sonlarni solishtiramiz (32-bet)",
                            "text": "10 > 9, 7 < 8, 5 = 5, 0 < 4.",
                        },
                        {
                            "title": "Oldingi va keyingi hafta kuni (33-bet)",
                            "text": "Bugun Chorshanba bo‘lsa, kecha Seshanba edi, ertaga esa Payshanba bo‘ladi.",
                        },
                    ],
                    "quiz": [
                        q(
                            "Quyidagi taqqoslashlardan qaysi biri TO‘G‘RI yozilgan?",
                            "9 > 7",
                            ["6 > 8", "5 < 3", "4 = 9"],
                            "9 soni 7 sonidan katta bo‘lgani uchun «9 > 7» tengsizligi to‘g‘ri.",
                        ),
                        q(
                            "Bir haftada nechta kun bor?",
                            "7 kun",
                            ["5 kun", "6 kun", "10 kun"],
                            "33-betga ko‘ra, hafta Dushanbadan Yakshanbagacha bo‘lgan 7 kundan iborat.",
                        ),
                        q(
                            "Hafta kunlari tartibida Chorshanbadan keyin qaysi kun keladi?",
                            "Payshanba",
                            ["Seshanba", "Dushanba", "Shanba"],
                            "Tartib bo‘yicha: Dushanba, Seshanba, Chorshanba, undan keyin esa Payshanba keladi.",
                        ),
                    ],
                },
            ],
            "midterm_title": "1-bob yuzasidan oraliq nazorat: To‘plamlar va 10 gacha sonlar",
            "midterm_description": "Narsalar joylashuvi, 0–10 sonlar, juft-toq sonlar va hafta kunlari bo‘yicha sinov.",
            "midterm_questions": [
                q(
                    "8 sonidan bitta oldin va bitta keyin keladigan qo‘shni sonlarni toping.",
                    "7 va 9",
                    ["6 va 10", "5 va 7", "8 va 10"],
                    "Sanash qatorida 8 dan oldin 7, 8 dan keyin esa 9 soni keladi.",
                ),
                q(
                    "Quyidagi sonlar orasidan eng kichik TOQ son va eng katta JUFT son (1 dan 10 gacha) juftligini toping.",
                    "1 va 10",
                    ["2 va 9", "3 va 8", "1 va 9"],
                    "1 dan 10 gacha sonlar ichida eng kichik toq son 1, eng katta juft son esa 10 dir.",
                ),
                q(
                    "Bugun Dushanba bo‘lsa, bitta oldingi kun (kecha) haftaning qaysi kuni edi?",
                    "Yakshanba",
                    ["Seshanba", "Juma", "Chorshanba"],
                    "Yakshanba haftaning 7-kuni bo‘lib, u tugagach yangi hafta Dushanbadan boshlanadi.",
                ),
                q(
                    "«6 < □ < 8» yozuvidagi bo‘sh katakchaga qaysi butun son mos keladi?",
                    "7",
                    ["5", "9", "6"],
                    "6 dan katta va 8 dan kichik bo‘lgan yagona natural son 7 dir (6 < 7 < 8).",
                ),
            ],
        },
        {
            "title": "2-bob. 10 ichida qo‘shish-ayirish va geometrik shakllar",
            "description": (
                "Qo‘shish va ayirish komponentlari, o‘rin almashtirish xossasi, chiziq va burchak turlari, "
                "ko‘pburchaklar, simmetriya hamda kub va shar."
            ),
            "page_range": "34–67-betlar",
            "lessons": [
                {
                    "title": "Qo‘shish va ayirish amallarining tarkibiy qismlari hamda 0 bilan amallar",
                    "summary": "Qo‘shiluvchi va yig‘indi, kamayuvchi, ayriluvchi va ayirma hamda qo‘shish xossasi.",
                    "book_page": "34–45-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        (
                            "34-betda qo‘shish amalining tarkibiy qismlari nomini yodlab olamiz: «4 + 2 = 6» "
                            "tengligida 4 — birinchi qo‘shiluvchi, 2 — ikkinchi qo‘shiluvchi, 6 esa yig‘indi "
                            "deyiladi («4 + 2» ifodaning o‘zi ham yig‘indi deb o‘qiladi). 35-betda ayirish "
                            "qismlarini o‘rganamiz: «9 – 4 = 5» tengligida 9 — kamayuvchi, 4 — ayriluvchi, "
                            "5 esa ayirma deb ataladi."
                        ),
                        (
                            "Sonni bir necha birlikka orttirish uchun qo‘shish amalini («4 ni 2 taga orttiramiz: "
                            "4 + 2 = 6»), kamaytirish uchun esa ayirish amalini («7 ni 4 taga kamaytiramiz: "
                            "7 – 4 = 3») bajaramiz. Ayirish to‘g‘ri bajarilganini qo‘shish bilan tekshiramiz: "
                            "ayirmaga ayriluvchini qo‘shsak, kamayuvchi chiqadi (3 + 4 = 7)!"
                        ),
                        (
                            "43–45-betlarda ikkita oltin qoidani o‘zlashtiramiz. Birinchisi — nol bilan amallar: "
                            "har qanday songa 0 ni qo‘shsak yoki undan 0 ni ayirsak, sonning o‘zi o‘zgarmay "
                            "qoladi (3 + 0 = 3, 5 – 0 = 5), bir xil ikki sonning ayirmasi esa 0 ga teng (5 – 5 = 0). "
                            "Ikkinchisi — qo‘shishning o‘rin almashtirish xossasi: qo‘shiluvchilarning o‘rni "
                            "almashgani bilan yig‘indi o‘zgarmaydi (2 + 7 = 7 + 2 = 9)!"
                        ),
                    ],
                    "key_rules": [
                        "Qo‘shish qismlari: 1-qo‘shiluvchi + 2-qo‘shiluvchi = yig‘indi.",
                        "Ayirish qismlari: kamayuvchi – ayriluvchi = ayirma.",
                        "Nol xossasi: a + 0 = a; a – 0 = a; a – a = 0.",
                        "Qo‘shiluvchilarning o‘rnini almashtirgan bilan yig‘indining qiymati o‘zgarmaydi (4 + 5 = 5 + 4 = 9).",
                    ],
                    "examples": [
                        {
                            "title": "Oson usulda hisoblaymiz (44-bet)",
                            "text": "2 + 7 ni hisoblashda katta songa kichik sonni qo‘shish qulayroq: 7 + 2 = 9.",
                        },
                        {
                            "title": "Zanjirli misol (43-bet)",
                            "text": "9 – 3 + 2 – 1 + 3 = 10 (ketma-ket: 9 – 3 = 6; 6 + 2 = 8; 8 – 1 = 7; 7 + 3 = 10).",
                        },
                    ],
                    "quiz": [
                        q(
                            "«8 – 3 = 5» tengligida 8 soni qanday nomlanadi?",
                            "Kamayuvchi",
                            ["Ayriluvchi", "Ayirma", "Qo‘shiluvchi"],
                            "35-betga ko‘ra, ayirish amalida birinchi turgan (ichidan ayriladigan) son kamayuvchi, 3 — ayriluvchi, 5 — ayirmadir.",
                        ),
                        q(
                            "7 sonini 3 taga orttirsak, necha hosil bo‘ladi?",
                            "10",
                            ["4", "9", "8"],
                            "Sonni 3 taga orttirish uchun unga 3 ni qo‘shamiz: 7 + 3 = 10 (42-bet).",
                        ),
                        q(
                            "«9 – 9 + 0» ifodasining qiymati nechaga teng?",
                            "0",
                            ["9", "1", "10"],
                            "Bir xil sonlar ayirmasi 9 – 9 = 0 bo‘ladi, 0 + 0 = 0 (43-bet).",
                        ),
                    ],
                },
                {
                    "title": "Chiziq turlari, burchaklar va ko‘pburchaklar",
                    "summary": "Kesma, nur, to‘g‘ri/o‘tkir/o‘tmas burchaklar hamda uchburchak, kvadrat va ko‘pburchaklar.",
                    "book_page": "46–56-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        (
                            "46–48-betlarda geometriya olamiga qadam qo‘yamiz! Qog‘ozga qalam uchini tekkizsak "
                            "nuqta hosil bo‘ladi. Chizg‘ich bo‘ylab ikki tomonga cheksiz davom etuvchi chiziq — "
                            "to‘g‘ri chiziq, boshi bor-u oxiri yo‘q chiziq — nur (masalan, quyosh nuri va sonlar "
                            "nuri), ikki uchi nuqtalar bilan chegaralangan chiziq esa KESMA deyiladi. Ketma-ket "
                            "ulangan kesmalardan siniq chiziq tuziladi."
                        ),
                        (
                            "50–51-betlarda burchak turlarini o‘rganamiz. Daftar yoki kitob uchi kabi burchak "
                            "TO‘G‘RI BURCHAK deb ataladi. To‘g‘ri burchakdan kichik (torroq) burchak — O‘TKIR "
                            "BURCHAK, to‘g‘ri burchakdan katta (kengroq ochilgan) burchak esa O‘TMAS BURCHAKdir."
                        ),
                        (
                            "52–56-betlarda yopiq siniq chiziqlardan hosil bo‘lgan ko‘pburchaklar bilan "
                            "tanishamiz. Uchburchakning 3 ta uchi, 3 ta tomoni va 3 ta burchagi bor. "
                            "To‘rtburchakning 4 ta uchi, 4 ta tomoni va 4 ta burchagi bor. Hamma burchaklari "
                            "to‘g‘ri bo‘lgan to‘rtburchak TO‘G‘RI TO‘RTBURCHAK, ham barcha burchaklari to‘g‘ri, "
                            "ham barcha 4 ta tomoni o‘zaro teng bo‘lgan shakl esa KVADRAT deyiladi!"
                        ),
                    ],
                    "key_rules": [
                        "Kesma — ikki tomondan nuqtalar bilan chegaralangan to‘g‘ri chiziq bo‘lagi.",
                        "O‘tkir burchak to‘g‘ri burchakdan kichik, o‘tmas burchak esa to‘g‘ri burchakdan katta bo‘ladi.",
                        "Har qanday ko‘pburchakda uchlar, tomonlar va burchaklar soni o‘zaro teng bo‘ladi (beshburchakda 5 tadan, oltiburchakda 6 tadan).",
                        "Kvadrat — barcha tomonlari teng va barcha burchaklari to‘g‘ri bo‘lgan to‘rtburchak.",
                    ],
                    "examples": [
                        {
                            "title": "Burchaklarni hayotdan topamiz (50-bet)",
                            "text": "Kitob muqovasining burchagi — to‘g‘ri burchak; yarim ochilgan qaychi — o‘tkir burchak; keng ochilgan noutbuk ekrani — o‘tmas burchak.",
                        },
                        {
                            "title": "Shakl elementlari (52–55-betlar)",
                            "text": "Uchburchak: 3 ta uch, 3 ta tomon, 3 ta burchak. Beshburchak: 5 ta uch, 5 ta tomon, 5 ta burchak.",
                        },
                    ],
                    "quiz": [
                        q(
                            "To‘g‘ri burchakdan kichik bo‘lgan burchak qanday nomlanadi?",
                            "O‘tkir burchak",
                            ["O‘tmas burchak", "Yoyiq chiziq", "Egri burchak"],
                            "50-betdagi ta’rifga ko‘ra, to‘g‘ri burchakdan kichik burchak o‘tkir burchak, kattasi esa o‘tmas burchak deyiladi.",
                        ),
                        q(
                            "Hamma tomonlari o‘zaro teng va hamma burchaklari to‘g‘ri bo‘lgan to‘rtburchak nima deb ataladi?",
                            "Kvadrat",
                            ["Uchburchak", "Doira", "Siniq chiziq"],
                            "54-betda hamma tomonlari teng va hamma burchaklari to‘g‘ri bo‘lgan shakl kvadrat deb ta’riflangan.",
                        ),
                        q(
                            "Oltiburchakning nechta uchi va nechta tomoni bor?",
                            "6 ta uchi va 6 ta tomoni",
                            ["4 ta uchi va 6 ta tomoni", "5 ta uchi va 5 ta tomoni", "6 ta uchi va 3 ta tomoni"],
                            "55–56-betlarga ko‘ra, oltiburchakning 6 ta uchi, 6 ta tomoni va 6 ta burchagi bo‘ladi.",
                        ),
                    ],
                },
                {
                    "title": "Aylana va doira, simmetriya hamda fazoviy shakllar (kub va shar)",
                    "summary": "Aylana bilan doiraning farqi, simmetriya o‘qi hamda kub va shar fazoviy jismlari.",
                    "book_page": "57–67-betlar",
                    "estimated_minutes": 13,
                    "paragraphs": [
                        (
                            "57–58-betlarda aylana va doirani bir-biridan farqlashni o‘rganamiz. AYLANA — "
                            "faqat yopiq egri chegara chizig‘idir (masalan, gimnastika halqasi yoki uzuk). "
                            "DOIRA esa aylana bilan chegaralangan butun yassi yuzadir (masalan, tanga, "
                            "likopcha yoki soat yuzi). Ikkalasida ham burchak va uchlar bo‘lmaydi!"
                        ),
                        (
                            "59–61-betlarda ajoyib tushuncha — SIMMETRIYA bilan tanishamiz. Agar shaklni "
                            "to‘g‘ri chiziq bo‘ylab ikkiga buklaganimizda uning ikkala qismi bir-birining "
                            "ustiga xuddi bir xil bo‘lib tushsa, bunday shakl simmetrik shakl, buklash "
                            "chizig‘i esa simmetriya o‘qi deyiladi. Masalan, kapalak qanotlari, yurakcha "
                            "shakli, kvadrat va doira simmetrik shakllardir."
                        ),
                        (
                            "65–67-betlarda tekis emas, balki hajmli (fazoviy) shakllar — KUB va SHARni "
                            "kuzatamiz. Kubning barcha yoqlari bir xil kvadratlardan tuzilgan (o‘yin kubigi "
                            "yoki quti kabi) va u dumalab ketmaydi. Shar esa har tomondan bir xil dumaloq "
                            "fazoviy shakl bo‘lib (futbol koptogi, globus yoki tarvuz kabi), silliq yuzada "
                            "osongina dumalaydi."
                        ),
                    ],
                    "key_rules": [
                        "Aylana — faqat chegara chizig‘i (halqa kabi), doira esa uning ichki yuzasi bilan birgalikdagi shakldir (tanga kabi).",
                        "Buklaganda ikkita mos qismi ustma-ust tushadigan shakl simmetrik shakl deyiladi.",
                        "Kub va shar — sodda fazoviy (hajmli) shakllardir.",
                    ],
                    "examples": [
                        {
                            "title": "Hayotiy o‘xshatishlar (57, 65-betlar)",
                            "text": "Halqa — aylana; tanga — doira; koptok — shar; kubik-rubik — kub.",
                        },
                        {
                            "title": "Fazoviy hisob-kitob (65-bet)",
                            "text": "Stolda 7 ta kub va 4 ta shar bo‘lsa, kublar sharlardan 7 – 4 = 3 ta ko‘p.",
                        },
                    ],
                    "quiz": [
                        q(
                            "Shaklni to‘g‘ri chiziq bo‘ylab buklaganimizda ikkala qismi ustma-ust tushsa, bunday shakl qanday ataladi?",
                            "Simmetrik shakl",
                            ["O‘tmas shakl", "Toq shakl", "Siniq shakl"],
                            "59-betdagi qoidaga ko‘ra, buklaganda ikki mos qismi ustma-ust tushadigan shakl simmetrik shakldir.",
                        ),
                        q(
                            "Futbol to‘pi va tarvuz qaysi fazoviy shaklga o‘xshaydi?",
                            "Sharga",
                            ["Kubga", "Uchburchakka", "Kesma chiziqqa"],
                            "65-betga ko‘ra, koptok va dumaloq buyumlar fazoviy shakl bo‘lgan sharga misol bo‘ladi.",
                        ),
                        q(
                            "Gimnastika halqasi va tangani solishtirganda qaysi biri AYLANA, qaysi biri DOIRAga o‘xshaydi?",
                            "Halqa — aylanaga, tanga — doiraga",
                            ["Halqa — kubga, tanga — kvadratga", "Halqa — doiraga, tanga — aylanaga", "Ikkalasi ham uchburchakka"],
                            "Ichki qismi bo‘sh chegara chizig‘i (halqa) — aylana, ichi to‘la yassi dumaloq shakl (tanga) — doiradir (57-bet).",
                        ),
                    ],
                },
            ],
            "midterm_title": "2-bob yuzasidan oraliq nazorat: 10 ichida amallar va geometriya",
            "midterm_description": "Qo‘shish-ayirish xossalari, chiziqlar, burchaklar, simmetriya va fazoviy shakllar testi.",
            "midterm_questions": [
                q(
                    "Birinchi qo‘shiluvchi 3, ikkinchi qo‘shiluvchi 6 bo‘lsa, yig‘indi nechaga teng?",
                    "9",
                    ["3", "8", "10"],
                    "Yig‘indini topish uchun qo‘shiluvchilarni qo‘shamiz: 3 + 6 = 9.",
                ),
                q(
                    "Kamayuvchi 10, ayriluvchi 4 bo‘lsa, ayirma nechaga teng?",
                    "6",
                    ["5", "7", "14"],
                    "Ayirmani topish uchun kamayuvchidan ayriluvchini ayiramiz: 10 – 4 = 6.",
                ),
                q(
                    "Ikki tomondan nuqtalar bilan chegaralangan (boshi ham, oxiri ham bor) to‘g‘ri chiziq qismi nima deyiladi?",
                    "Kesma",
                    ["Nur", "Egri chiziq", "Aylana"],
                    "46-betga ko‘ra, ikki uchi chegaralangan to‘g‘ri chiziq bo‘lagi kesma deb ataladi.",
                ),
                q(
                    "Stolda 6 ta qizil kub va 4 ta ko‘k shar bor. Kublar sharlardan nechta ko‘p?",
                    "2 ta ko‘p",
                    ["10 ta ko‘p", "3 ta ko‘p", "4 ta ko‘p"],
                    "Nechta ko‘pligini topish uchun katta sondan kichigini ayiramiz: 6 – 4 = 2 ta ko‘p.",
                ),
            ],
        },
        {
            "title": "3-bob. 20 ichida sonlar, o‘nlikdan o‘tib hisoblash va qavslar",
            "description": (
                "11 dan 20 gacha sonlarning o‘nlik-birlik tarkibi, o‘nlikdan o‘tib qo‘shish va ayirish, "
                "qavsli sonli ifodalar hamda santimetr (cm) uzunlik birligi."
            ),
            "page_range": "68–114-betlar",
            "lessons": [
                {
                    "title": "11 dan 20 gacha bo‘lgan sonlarning xona tarkibi",
                    "summary": "O‘nlik va birlik tushunchasi, 11–20 sonlarini o‘qish, yozish va taqqoslash.",
                    "book_page": "68–82-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        (
                            "10 ta birlik tayoqchani bitta bog‘lam qilib bog‘lasak, 1 ta O‘NLIK hosil bo‘ladi "
                            "(10 ta birlik = 1 ta o‘nlik). 10 ta bog‘lam yoniga yana bittadan tayoqcha qo‘shib "
                            "borsak, ikki xonali sonlar hosil bo‘ladi: 10 + 1 = 11 (o‘n bir), 10 + 2 = 12 "
                            "(o‘n ikki), 10 + 5 = 15 (o‘n besh), ..., 10 + 9 = 19 (o‘n to‘qqiz)."
                        ),
                        (
                            "Ikki xonali sonni yozganda chap tomondagi raqam O‘NLIKLAR sonini, o‘ng tomondagi "
                            "raqam esa BIRLIKLAR sonini bildiradi. Masalan, 17 sonida 1 ta o‘nlik va 7 ta birlik "
                            "bor (17 = 10 + 7). 19 ga 1 ni qo‘shganimizda birliklar ham 10 taga yetib, ikkinchi "
                            "o‘nlikka aylanadi: 10 + 10 = 20. Demak, 20 sonida 2 ta o‘nlik va 0 ta birlik bor!"
                        ),
                        (
                            "79–82-betlarda 20 ichida sonlarni taqqoslash va ketma-ketliklarni davom ettirishni "
                            "mashq qilamiz. Har qanday ikki xonali son bir xonali sondan kattadir (14 > 9), "
                            "o‘nliklari bir xil bo‘lganda esa birligi katta bo‘lgan son katta bo‘ladi (18 > 15)."
                        ),
                    ],
                    "key_rules": [
                        "10 ta birlik = 1 ta o‘nlik; 20 ta birlik = 2 ta o‘nlik.",
                        "11 dan 19 gacha bo‘lgan har bir son 1 ta o‘nlik va mos birliklardan tuzilgan (14 = 1 o‘nlik va 4 birlik).",
                        "Ikki xonali sonda chapdan birinchi raqam o‘nlikni, ikkinchi raqam birlikni ko‘rsatadi.",
                    ],
                    "examples": [
                        {
                            "title": "Xona qo‘shiluvchilari (69–78-betlar)",
                            "text": "10 + 3 = 13; 10 + 8 = 18; 16 – 6 = 10; 16 – 10 = 6.",
                        },
                        {
                            "title": "O‘sish tartibida yozish (78-bet)",
                            "text": "13, 14, 15, 16, 17, 18, 19, 20.",
                        },
                    ],
                    "quiz": [
                        q(
                            "1 ta o‘nlik va 7 ta birlikdan tuzilgan son qaysi?",
                            "17",
                            ["71", "10", "8"],
                            "75-betga ko‘ra, 1 ta o‘nlik (10) va 7 ta birlik 10 + 7 = 17 sonini hosil qiladi.",
                        ),
                        q(
                            "20 sonida nechta o‘nlik bor?",
                            "2 ta o‘nlik",
                            ["1 ta o‘nlik", "20 ta o‘nlik", "10 ta o‘nlik"],
                            "78-betda ko‘rsatilganidek, 20 bu 10 va 10, ya’ni 2 ta o‘nlikka teng.",
                        ),
                        q(
                            "11 va 13 sonlarining orasida joylashgan son qaysi?",
                            "12",
                            ["10", "14", "15"],
                            "71-betdagi sonlar qatorida 12 soni 11 va 13 sonlarining orasida turadi.",
                        ),
                    ],
                },
                {
                    "title": "20 ichida o‘nlikdan o‘tib qo‘shish va ayirish usullari",
                    "summary": "Birinchi sonni 10 ga to‘ldirib qo‘shish va 10 gacha tushirib bo‘laklab ayirish.",
                    "book_page": "83–101-betlar",
                    "estimated_minutes": 15,
                    "paragraphs": [
                        (
                            "Bir xonali ikki sonning yig‘indisi 10 dan oshib ketsa, darslikning 6-bobidagi "
                            "«o‘nlikka to‘ldirish» usulidan foydalanamiz! Masalan, «9 + 5» ni hisoblash uchun "
                            "9 ga 10 bo‘lishiga 1 yetishmaydi. Shuning uchun 5 ni «1 va 4» qilib ajratamiz: "
                            "avval 9 + 1 = 10, keyin 10 + 4 = 14! Xuddi shunday, «8 + 7» da 8 ga 2 yetishmaydi: "
                            "7 ni «2 va 5» ga ajratib, (8 + 2) + 5 = 10 + 5 = 15 ni osongina topamiz."
                        ),
                        (
                            "92–101-betlarda o‘nlikdan o‘tib ayirishning qulay usulini o‘rganamiz. Masalan, "
                            "«13 – 5» ayirmasini topish uchun avval 13 ni 10 gacha tushiramiz, ya’ni 5 ni "
                            "«3 va 2» ga ajratamiz: 13 – 3 = 10, so‘ngra 10 – 2 = 8! Demak, 13 – 5 = 8."
                        ),
                        (
                            "Ayirishni qo‘shish jadvali yordamida ham topish mumkin. Masalan, «15 – 6» nechaga "
                            "tengligini bilish uchun «6 ga nechani qo‘shsak 15 chiqadi?» deb o‘ylaymiz: "
                            "6 + 9 = 15 bo‘lgani uchun, 15 – 6 = 9 va 15 – 9 = 6 bo‘ladi!"
                        ),
                    ],
                    "key_rules": [
                        "O‘nlikdan o‘tib qo‘shish qoidasi: ikkinchi qo‘shiluvchini birinchi sonni 10 ga to‘ldiradigan qismlarga ajratamiz (8 + 6 = 8 + 2 + 4 = 14).",
                        "O‘nlikdan o‘tib ayirish qoidasi: ayriluvchini kamayuvchini 10 gacha kamaytiradigan bo‘laklarga ajratamiz (14 – 5 = 14 – 4 – 1 = 9).",
                        "Egizak yig‘indilar: 6 + 6 = 12, 7 + 7 = 14, 8 + 8 = 16, 9 + 9 = 18.",
                    ],
                    "examples": [
                        {
                            "title": "Munchoqlar masalasi (85-bet)",
                            "text": "Nargizada 9 ta, Oyshada 4 ta munchoq bor. Jami: 9 + 4 = (9 + 1) + 3 = 13 ta munchoq.",
                        },
                        {
                            "title": "Bo‘laklab ayirish (97–99-betlar)",
                            "text": "16 – 9 = (16 – 6) – 3 = 10 – 3 = 7; 17 – 8 = (17 – 7) – 1 = 10 – 1 = 9.",
                        },
                    ],
                    "quiz": [
                        q(
                            "«8 + 7» yig‘indisining qiymati nechaga teng?",
                            "15",
                            ["14", "16", "13"],
                            "8 ni 10 ga to‘ldirish uchun 7 ni 2 va 5 ga ajratamiz: (8 + 2) + 5 = 10 + 5 = 15 (87-bet).",
                        ),
                        q(
                            "«14 – 6» ayirmasining qiymatini toping.",
                            "8",
                            ["7", "9", "6"],
                            "6 ni 4 va 2 ga ajratamiz: 14 – 4 = 10, so‘ng 10 – 2 = 8 (95–97-betlar).",
                        ),
                        q(
                            "Do‘konda 1-kuni 9 ta, 2-kuni yana 8 ta ertak kitobi sotildi. Ikki kunda jami nechta kitob sotilgan?",
                            "17 ta",
                            ["16 ta", "18 ta", "15 ta"],
                            "Jami sotilgan kitoblarni topish uchun 9 va 8 ni qo‘shamiz: 9 + 8 = (9 + 1) + 7 = 17 ta.",
                        ),
                    ],
                },
                {
                    "title": "Qavsli sonli ifodalar va uzunlik birligi — santimetr (cm)",
                    "summary": "Qavsli ifodalarda amallar tartibi hamda chizg‘ich yordamida santimetrda o‘lchash.",
                    "book_page": "102–114-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        (
                            "105–110-betlarda matematikada muhim belgi — QAVSLAR «( )» bilan ishlashni "
                            "o‘rganamiz. Qoida juda aniq: agar sonli ifodada qavs qatnashgan bo‘lsa, eng avval "
                            "QAVS ICHIDAGI AMAL bajariladi! Agar qavs bo‘lmasa, qo‘shish va ayirish amallari "
                            "chapdan o‘ngga ketma-ket bajariladi."
                        ),
                        (
                            "Farqni solishtirib ko‘ring: «10 – 7 – 2» ifodasida qavs yo‘q, demak 10 – 7 = 3, "
                            "3 – 2 = 1 chiqadi. Ammo «10 – (7 – 2)» ifodasida avval qavs ichidagi 7 – 2 = 5 "
                            "hisoblanadi, so‘ngra 10 – 5 = 5 chiqadi! Ko‘rdingizmi, qavslar amallar tartibini "
                            "va natijani o‘zgartiradi."
                        ),
                        (
                            "111–114-betlarda uzunlik o‘lchov birligi — SANTIMETR (qisqacha «cm» deb yoziladi) "
                            "bilan tanishamiz. Qadimda odamlar qarich yoki barmoq bilan o‘lchaganida har kimda "
                            "har xil natija chiqqan, chizg‘ichdagi santimetr esa hamma uchun bir xil aniq "
                            "o‘lchovdir! Kesmani o‘lchashda chizg‘ichning «0» chizig‘ini kesmaning boshiga "
                            "aniq to‘g‘rilab qo‘yamiz, ikkinchi uchi ko‘rsatgan son esa kesma uzunligini bildiradi."
                        ),
                    ],
                    "key_rules": [
                        "Qavsli ifodalarda birinchi bo‘lib qavs ichidagi amal bajariladi.",
                        "Qavssiz qo‘shish va ayirish ifodalarida amallar chapdan o‘ngga tartib bilan bajariladi.",
                        "Santimetr — uzunlik o‘lchov birligi bo‘lib, qisqacha «cm» tarzida yoziladi (nuqtasiz).",
                        "Chizg‘ich bilan o‘lchaganda buyumning uchini 1 raqamiga emas, aynan «0» belgisiga to‘g‘rilash shart!",
                    ],
                    "examples": [
                        {
                            "title": "Qavsli ifodalar (106, 110-betlar)",
                            "text": "15 – (8 + 2) = 15 – 10 = 5; 14 + (9 – 7) = 14 + 2 = 16; (6 + 5) – 9 = 11 – 9 = 2.",
                        },
                        {
                            "title": "Kesmalarni taqqoslash (111–113-betlar)",
                            "text": "Birinchi lego 6 cm, ikkinchisi 4 cm bo‘lsa, ularning umumiy uzunligi 6 + 4 = 10 cm, farqi esa 6 – 4 = 2 cm.",
                        },
                    ],
                    "quiz": [
                        q(
                            "«15 – (8 + 2)» ifodasining qiymatini toping.",
                            "5",
                            ["9", "7", "10"],
                            "Avval qavs ichini hisoblaymiz: 8 + 2 = 10. So‘ngra 15 – 10 = 5 (106-bet).",
                        ),
                        q(
                            "Chizg‘ich yordamida kesma uzunligini to‘g‘ri o‘lchash uchun kesmaning boshini qaysi belgiga to‘g‘rilash kerak?",
                            "«0» belgisiga",
                            ["«1» raqamiga", "«5» raqamiga", "Chizg‘ichning eng oxirgi raqamiga"],
                            "112-betdagi qoidaga ko‘ra, o‘lchash xato chiqmasligi uchun kesma uchi chizg‘ichning «0» chizig‘iga qo‘yiladi.",
                        ),
                        q(
                            "Ko‘k kesmaning uzunligi 11 cm, qizil kesmaning uzunligi 7 cm. Ko‘k kesma qizil kesmadan necha santimetr uzun?",
                            "4 cm",
                            ["18 cm", "3 cm", "5 cm"],
                            "Kesmalar uzunligi farqini topish uchun ayiramiz: 11 cm – 7 cm = 4 cm.",
                        ),
                    ],
                },
            ],
            "midterm_title": "3-bob yuzasidan oraliq nazorat: 20 ichida hisoblash va santimetr",
            "midterm_description": "11–20 sonlari, o‘nlikdan o‘tib qo‘shish-ayirish, qavslar va kesma uzunligi bo‘yicha sinov.",
            "midterm_questions": [
                q(
                    "«14 + (9 – 7)» sonli ifodasining qiymati nechaga teng?",
                    "16",
                    ["12", "15", "18"],
                    "110-betdagi misol: avval qavs ichi 9 – 7 = 2, keyin 14 + 2 = 16.",
                ),
                q(
                    "«9 + 9» va «16 – 8» ifodalarining natijalari to‘g‘ri ko‘rsatilgan qatorni toping.",
                    "18 va 8",
                    ["17 va 9", "18 va 7", "19 va 8"],
                    "9 + 9 = 18 hamda 8 + 8 = 16 bo‘lgani uchun 16 – 8 = 8.",
                ),
                q(
                    "Kutubxonaga 7 ta ertak va 6 ta hikoya kitobi keltirildi, ulardan 5 tasi o‘quvchilarga berildi. Nechta kitob qoldi?",
                    "8 ta",
                    ["9 ta", "13 ta", "7 ta"],
                    "Jami keltirilgan kitoblar: (7 + 6) = 13 ta. Qolgan kitoblar: 13 – 5 = 8 ta (105-bet).",
                ),
                q(
                    "Santimetr uzunlik o‘lchov birligining xalqaro qisqa yozilishi qaysi?",
                    "cm",
                    ["kg", "L", "soat"],
                    "111-betga ko‘ra, santimetr qisqacha «cm» shaklida yoziladi.",
                ),
            ],
        },
        {
            "title": "4-bob. 100 ichida sonlar, o‘lchov birliklari va ma’lumotlar bilan ishlash",
            "description": (
                "21 dan 100 gacha sonlar va amallar, ikki amalli masalalar, dm, m, kg, L o‘lchov birliklari "
                "hamda jadvallar va mantiqiy ketma-ketliklar."
            ),
            "page_range": "115–155-betlar",
            "lessons": [
                {
                    "title": "21 dan 100 gacha sonlar va 100 ichida qo‘shish-ayirish",
                    "summary": "Yaxlit o‘nliklar, 100 soni va ikki xonali sonlarni xona birliklari bo‘yicha hisoblash.",
                    "book_page": "115–132-betlar",
                    "estimated_minutes": 15,
                    "paragraphs": [
                        (
                            "O‘nliklarni o‘ntalab sanasak, yaxlit o‘nlik sonlar hosil bo‘ladi: 10, 20, 30, 40, "
                            "50, 60, 70, 80, 90 va nihoyat 10 ta o‘nlik — 100 (yuz)! Har qanday ikki xonali son "
                            "o‘nliklar va birliklardan iborat: masalan, 79 sonida 7 ta o‘nlik va 9 ta birlik "
                            "(70 + 9), 97 sonida esa 9 ta o‘nlik va 7 ta birlik (90 + 7) mavjud. 100 esa "
                            "eng kichik uch xonali sondir!"
                        ),
                        (
                            "124–131-betlarda 100 ichida xona birliklaridan o‘tmasdan qo‘shish va ayirishning "
                            "oltin qoidasini o‘rganamiz: O‘NLIKLAR O‘NLIKLAR BILAN, BIRLIKLAR ESA BIRLIKLAR "
                            "BILAN qo‘shiladi yoki ayriladi! Masalan, «34 + 22» ni hisoblashda 30 + 20 = 50 va "
                            "4 + 2 = 6, jami 50 + 6 = 56 chiqadi. «79 – 37» da esa 70 – 30 = 40 va 9 – 7 = 2, "
                            "natija 42!"
                        ),
                        (
                            "132-betda 100 sonidan bir xonali sonni ayirish usuli ham ko‘rsatilgan: 100 ni "
                            "«90 va 10» deb olamiz! Masalan, «100 – 6» ni topish uchun 90 + (10 – 6) = 90 + 4 = 94 "
                            "deb bir zumda hisoblaymiz."
                        ),
                    ],
                    "key_rules": [
                        "10 ta o‘nlik = 100 (yuz). Eng katta ikki xonali son — 99, eng kichik ikki xonali son — 10.",
                        "Ikki xonali sonlarni qo‘shish va ayirishda o‘nlikka o‘nlikni, birlikka birlikni qo‘shamiz (yoki ayiramiz).",
                        "Yaxlit o‘nliklarni hisoblash xuddi birliklar kabi bajariladi: 6 o‘nlik + 3 o‘nlik = 9 o‘nlik (60 + 30 = 90).",
                    ],
                    "examples": [
                        {
                            "title": "Xona birliklari bo‘yicha hisoblash (130–131-betlar)",
                            "text": "23 + 54 = (20 + 50) + (3 + 4) = 77; 68 – 24 = (60 – 20) + (8 – 4) = 44.",
                        },
                        {
                            "title": "100 dan ayirish (132-bet)",
                            "text": "100 – 7 = 90 + (10 – 7) = 93; 100 – 5 = 95.",
                        },
                    ],
                    "quiz": [
                        q(
                            "79 sonida nechta o‘nlik va nechta birlik bor?",
                            "7 ta o‘nlik va 9 ta birlik",
                            ["9 ta o‘nlik va 7 ta birlik", "70 ta o‘nlik va 9 ta birlik", "7 ta o‘nlik va 0 ta birlik"],
                            "120-betga ko‘ra, 79 = 70 + 9 bo‘lib, unda 7 ta o‘nlik va 9 ta birlik bor.",
                        ),
                        q(
                            "«34 + 22» yig‘indisi nechaga teng?",
                            "56",
                            ["54", "66", "46"],
                            "O‘nliklar: 30 + 20 = 50, birliklar: 4 + 2 = 6; jami 50 + 6 = 56 (130-bet).",
                        ),
                        q(
                            "«79 – 37» ayirmasining qiymatini toping.",
                            "42",
                            ["44", "32", "52"],
                            "O‘nliklar: 70 – 30 = 40, birliklar: 9 – 7 = 2; natija 40 + 2 = 42 (131-bet).",
                        ),
                    ],
                },
                {
                    "title": "Ikki amalli masalalar va o‘lchov birliklari (dm, m, kg, L)",
                    "summary": "Tarkibli masalalarni yechish hamda detsimetr, metr, kilogramm va litr birliklari.",
                    "book_page": "133–143-betlar",
                    "estimated_minutes": 15,
                    "paragraphs": [
                        (
                            "133–136-betlarda javobini birdaniga topib bo‘lmaydigan IKKI AMALLI (tarkibli) "
                            "masalalarni yechishni o‘rganamiz. Darslikning 135-betidagi masalaga qarang: "
                            "«Bir tup anor butasidan 16 dona, ikkinchi tupdan undan 14 dona ko‘p anor uzildi. "
                            "Ikkala tupdan necha dona anor uzildi?» 1-amalda ikkinchi tupdagi anorni topamiz: "
                            "16 + 14 = 30 dona. 2-amalda ikkala tupdagini qo‘shamiz: 16 + 30 = 46 dona!"
                        ),
                        (
                            "139–141-betlarda santimetrdan kattaroq uzunlik birliklari — DETSIMETR (dm) va "
                            "METR (m) bilan tanishamiz. 10 santimetr 1 detsimetrga teng: 1 dm = 10 cm! "
                            "Masalan, 16 cm = 1 dm 6 cm. Xona yoki yo‘lak uzunligini o‘lchashda esa metrdan "
                            "foydalanamiz: 1 m = 10 dm = 100 cm."
                        ),
                        (
                            "142–143-betlarda yana ikki muhim kattalikni bilib olamiz. Buyumlarning og‘irligini "
                            "(massasini) tarozi yordamida KILOGRAMMlarda (qisqacha «kg») o‘lchaymiz. Banka, "
                            "chelak yoki ko‘zadagi suv, sut va sharbat kabi suyuqliklar miqdorini — idish "
                            "SIG‘IMINI esa LITRlarda (qisqacha «L») o‘lchaymiz."
                        ),
                    ],
                    "key_rules": [
                        "Uzunlik birliklari orasidagi bog‘lanish: 1 dm = 10 cm; 1 m = 10 dm = 100 cm.",
                        "Massa (og‘irlik) o‘lchov birligi — kilogramm (kg); tarozi yordamida o‘lchanadi.",
                        "Sig‘im (suyuqlik hajmi) o‘lchov birligi — litr (L).",
                        "Ikki amalli masalada avval noma’lum oraliq miqdor topiladi, so‘ngra asosiy savolga javob beriladi.",
                    ],
                    "examples": [
                        {
                            "title": "Fermadagi quyonlar masalasi (136-bet)",
                            "text": "24 ta qora va 36 ta oq quyon bor edi, yana 38 ta kulrang quyon olindi. Jami: (24 + 36) + 38 = 60 + 38 = 98 ta quyon.",
                        },
                        {
                            "title": "Detsimetrni santimetrga o‘tkazish (141-bet)",
                            "text": "1 dm 6 cm = 16 cm; 1 dm 8 cm = 18 cm; 12 cm = 1 dm 2 cm.",
                        },
                    ],
                    "quiz": [
                        q(
                            "«1 dm 6 cm» necha santimetrga teng?",
                            "16 cm",
                            ["7 cm", "61 cm", "106 cm"],
                            "1 dm = 10 cm bo‘lgani uchun, 1 dm 6 cm = 10 cm + 6 cm = 16 cm (141-bet).",
                        ),
                        q(
                            "Darslikning 135-betidagi masala: 1-tupdan 16 dona, 2-tupdan esa undan 14 dona ko‘p anor uzildi. Ikkala tupdan jami necha dona anor uzilgan?",
                            "46 dona",
                            ["30 dona", "32 dona", "44 dona"],
                            "2-tupdan: 16 + 14 = 30 dona; ikkala tupdan jami: 16 + 30 = 46 dona anor uzilgan.",
                        ),
                        q(
                            "Tarozi yordamida o‘lchanadigan massa birligi va idishdagi suyuqlik sig‘imi birligi to‘g‘ri berilgan qatorni toping.",
                            "Massa — kilogramm (kg), sig‘im — litr (L)",
                            ["Massa — santimetr (cm), sig‘im — metr (m)", "Massa — litr (L), sig‘im — detsimetr (dm)", "Massa — soat, sig‘im — kilogramm (kg)"],
                            "142–143-betlarga ko‘ra, massa kilogrammda (kg), idish sig‘imi esa litrda (L) o‘lchanadi.",
                        ),
                    ],
                },
                {
                    "title": "Jadvallar, mantiqiy tushunchalar va sonli ketma-ketliklar",
                    "summary": "Jadvaldan ma’lumot o‘qish, mantiqiy mulohazalar va sonlar qonuniyatini topish.",
                    "book_page": "144–155-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        (
                            "Darslikning yakuniy 10-bobida (144–146-betlar) ma’lumotlarni JADVAL ko‘rinishida "
                            "tartiblashni o‘rganamiz. Jadval ustun va satrlardan tuzilib, narsalar sonini yoki "
                            "o‘lchamini bir qarashda taqqoslash imkonini beradi. Masalan, 146-betda Umid o‘quv "
                            "qurollarini o‘lchab jadvalga yozdi: ruchka — 13 cm, qalam — 11 cm, o‘chirg‘ich — "
                            "4 cm, flomaster — 14 cm, sanoq cho‘pi — 11 cm."
                        ),
                        (
                            "147–148-betlarda «barchasi», «ixtiyoriy» (har qanday bittasi) va «bittadan "
                            "tashqari barchasi» kabi mantiqiy iboralar ustida ishlaymiz. Masalan, agar stoldagi "
                            "5 ta doiraning 4 tasi yashil va 1 tasi sariq bo‘lsa, «Bittadan tashqari barcha "
                            "doiralar yashil rangda» degan mulohaza rost bo‘ladi!"
                        ),
                        (
                            "149–151-betlarda esa sonlar va shakllar ketma-ketligidagi qonuniyatni topishni "
                            "mashq qilamiz. Sonlar qatori har qadamda bir xil songa ortib yoki kamayib borishi "
                            "mumkin. Masalan, «95, 90, 85, 80, 75, ...» qatorida har bir keyingi son 5 taga "
                            "kamaymoqda, demak keyingi o‘rinlarda 70, 65, 60 sonlari turadi!"
                        ),
                    ],
                    "key_rules": [
                        "Jadval — ma’lumotlarni satr va ustunlarga tartiblab yozish hamda tez taqqoslash vositasidir.",
                        "Ketma-ketlikni davom ettirish uchun qo‘shni sonlar orasidagi farqni (qancha ortgani yoki kamayganini) aniqlash kerak.",
                        "«Ixtiyoriy» so‘zi to‘plamdagi qaysi birini tanlasak ham o‘sha xossa bajarilishini bildiradi.",
                    ],
                    "examples": [
                        {
                            "title": "Umidning jadvalidan xulosa (146-bet)",
                            "text": "Ruchka (13 cm), qalam (11 cm), o‘chirg‘ich (4 cm), flomaster (14 cm): eng uzuni — flomaster (14 cm), u o‘chirg‘ichdan 14 – 4 = 10 cm uzun.",
                        },
                        {
                            "title": "Tushib qolgan sonni topish (149–151-betlar)",
                            "text": "1) 20, [30], 40, 50, 60 (+10 tadan ortmoqda). 2) 70, [65], 60, 55, 50 (–5 tadan kamaymoqda).",
                        },
                    ],
                    "quiz": [
                        q(
                            "146-betdagi Umidning jadvalida ruchka 13 cm, qalam 11 cm, o‘chirg‘ich 4 cm, flomaster 14 cm ekani yozilgan. Eng uzun buyum eng qisqasidan necha santimetrga uzun?",
                            "10 cm",
                            ["9 cm", "11 cm", "7 cm"],
                            "Eng uzuni flomaster (14 cm), eng qisqasi o‘chirg‘ich (4 cm). Farqi: 14 – 4 = 10 cm.",
                        ),
                        q(
                            "«95, 90, 85, 80, 75, __» sonli ketma-ketlikda tushirib qoldirilgan navbatdagi sonni toping.",
                            "70",
                            ["74", "65", "80"],
                            "151-betdagi ketma-ketlikda sonlar 5 tadan kamayib bormoqda: 75 – 5 = 70.",
                        ),
                        q(
                            "Muzlatkichda 12 quti sharbat va undan 5 quti kam suv bor. Muzlatkichda sharbat va suv jami necha quti?",
                            "19 quti",
                            ["7 quti", "17 quti", "20 quti"],
                            "Suvlar soni: 12 – 5 = 7 quti. Jami ichimliklar: 12 + 7 = 19 quti (145-bet).",
                        ),
                    ],
                },
            ],
            "midterm_title": "4-bob yuzasidan oraliq nazorat: 100 ichida hisoblash va ma’lumotlar",
            "midterm_description": "100 ichida amallar, ikki amalli masalalar, dm/m/kg/L birliklari va jadvallar sinovi.",
            "midterm_questions": [
                q(
                    "«100 – 6» ayirmasining qiymati nechaga teng?",
                    "94",
                    ["96", "84", "93"],
                    "132-betdagi usulga ko‘ra: 100 – 6 = 90 + (10 – 6) = 94.",
                ),
                q(
                    "1 metr (1 m) necha detsimetrga va necha santimetrga teng?",
                    "10 dm yoki 100 cm",
                    ["1 dm yoki 10 cm", "100 dm yoki 10 cm", "5 dm yoki 50 cm"],
                    "140–141-betlarga ko‘ra, 1 m = 10 dm = 100 cm.",
                ),
                q(
                    "136-betdagi masala: fermada 24 ta qora va 36 ta oq quyon bor edi, yana 38 ta kulrang quyon olindi. Quyonlar jami nechta bo‘ldi?",
                    "98 ta",
                    ["60 ta", "88 ta", "96 ta"],
                    "Avval qora va oq quyonlarni qo‘shamiz: 24 + 36 = 60 ta. So‘ng kulrang quyonlarni qo‘shamiz: 60 + 38 = 98 ta.",
                ),
                q(
                    "«20, __, 40, 50, 60» sonlar ketma-ketligida tushirib qoldirilgan son qaysi?",
                    "30",
                    ["25", "35", "45"],
                    "149-betdagi ketma-ketlik o‘ntalab ortib bormoqda: 20 + 10 = 30.",
                ),
            ],
        },
    ],
    "final_title": "1-sinf «Matematika» fanidan yakuniy nazorat testi",
    "final_description": "1-sinf «Matematika» darsligining barcha I–X boblari yuzasidan yakuniy imtihon.",
    "final_questions": [
        q(
            "Eng katta ikki xonali son bilan eng kichik ikki xonali sonning ayirmasi nechaga teng?",
            "89",
            ["90", "99", "88"],
            "Eng katta ikki xonali son 99, eng kichik ikki xonali son 10. Ularning ayirmasi: 99 – 10 = 89.",
        ),
        q(
            "«(44 + 2) – 6» ifodasining qiymatini toping (155-bet, Takrorlash).",
            "40",
            ["42", "38", "52"],
            "Avval qavs ichi: 44 + 2 = 46; keyin 46 – 6 = 40.",
        ),
        q(
            "«14 + (49 – 5)» ifodasining qiymati nechaga teng (155-bet, Takrorlash)?",
            "58",
            ["56", "68", "48"],
            "Avval qavs ichi: 49 – 5 = 44; so‘ngra 14 + 44 = (10 + 40) + (4 + 4) = 58.",
        ),
        q(
            "To‘g‘ri burchakdan katta bo‘lgan burchak qanday nomlanadi?",
            "O‘tmas burchak",
            ["O‘tkir burchak", "Kvadrat burchak", "Simmetrik burchak"],
            "50-betga ko‘ra, to‘g‘ri burchakdan katta burchak o‘tmas burchak deyiladi.",
        ),
        q(
            "Tushgacha do‘konda 30 ta qovun, tushdan keyin esa undan 13 ta ko‘p qovun sotildi. Bir kunda jami nechta qovun sotilgan?",
            "73 ta",
            ["43 ta", "63 ta", "53 ta"],
            "135-betdagi masala: tushdan keyin 30 + 13 = 43 ta, bir kunda jami 30 + 43 = 73 ta qovun sotilgan.",
        ),
        q(
            "«1 dm 8 cm – 5 cm» ifodasining qiymati necha santimetrga teng?",
            "13 cm",
            ["15 cm", "3 cm", "23 cm"],
            "1 dm 8 cm = 18 cm. Undan 5 cm ni ayirsak: 18 cm – 5 cm = 13 cm.",
        ),
        q(
            "Quyidagi sonlar orasidan 8 ta o‘nlik va 5 ta birlikdan iborat TOQ sonni toping.",
            "85",
            ["58", "80", "86"],
            "8 ta o‘nlik va 5 ta birlik — 85 soni bo‘lib, u 5 raqami bilan tugagani uchun toq sondir.",
        ),
        q(
            "«68 – 8 – 60» ifodasining qiymati nechaga teng (155-bet)?",
            "0",
            ["60", "8", "10"],
            "Chapdan o‘ngga ketma-ket hisoblaymiz: 68 – 8 = 60, so‘ngra 60 – 60 = 0.",
        ),
    ],
}


ONA_TILI_SUBJECT: dict[str, Any] = {
    "grade_number": 1,
    "name": "Ona tili va O‘qish",
    "slug": "1-sinf-ona-tili-va-oqish",
    "icon": "pen-tool",
    "color": "#0EA5E9",
    "description": "1-sinf «Ona tili va o‘qish savodxonligi» (1-qism) darsligi asosida nutq, lug‘at boyligi, tabiat va sog‘lom turmush mavzulari.",
    "pdf_source": "1-sinf/Ona tili va o‘qish savodxonligi_1-qism.pdf",
    "chapters": [
        {
            "title": "I bo‘lim. Men, sen, u va ular",
            "description": "Oila a’zolari, kun tartibi va vaqt tushunchalari, bolalarning sevimli bayramlari hamda tabriknoma yozish.",
            "page_range": "5–38-betlar",
            "lessons": [
                {
                    "title": "Mening oilam va shirin muloqot",
                    "summary": "Oila a’zolariga hurmat, g‘amxo‘rlik va odobli murojaat so‘zlari.",
                    "book_page": "6–16-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "Oila — inson ulg‘ayadigan eng mehrli maskan. Bobo, buvi, ota-ona, aka-uka va opa-singillar bir-biriga mehribon bo‘lsa, xonadonda ahillik va fayz bo‘ladi.",
                        "Boshqalar haqida qayg‘uradigan, kattalarga yordam berib, kichiklarni avaylaydigan insonni g‘amxo‘r deymiz. Insonning o‘zini tutishi va muomalasi esa uning axloqini bildiradi.",
                        "Nutqimizda kishilarning ismini hamda shahar-qishloq nomlarini yozganda har doim birinchi harfni bosh harf bilan yozamiz.",
                    ],
                    "key_rules": [
                        "G‘amxo‘r — boshqalar haqida o‘ylaydigan va ko‘p yaxshilik qiladigan inson.",
                        "Axloq — insonning jamiyatda va oilada o‘zini tutishi, odobi.",
                        "Kishilarning ismi va familiyasi doim bosh harf bilan yoziladi.",
                    ],
                    "examples": [
                        {"title": "So‘z ma’nosi (102–103-betlar)", "text": "G‘amxo‘r farzand ota-onasiga uy ishlarida ko‘maklashadi."},
                        {"title": "Imlo mashqi", "text": "Aziza, Sardor, Bobur va Nilufar ismlari bosh harf bilan boshlanadi."},
                    ],
                    "quiz": [
                        q(
                            "Darslik lug‘atiga ko‘ra, boshqalar haqida o‘ylaydigan va ko‘p yaxshilik qiladigan odam qanday ataladi?",
                            "G‘amxo‘r",
                            ["Qizg‘anchiq", "Sustqadam", "Nozikta’b"],
                            "103-betdagi lug‘atda «g‘amxo‘r» so‘ziga boshqalar haqida o‘ylaydigan, ko‘p yaxshilik qiladigan odam deb ta’rif berilgan.",
                        ),
                        q(
                            "Insonning o‘zini tutishi va odobi qaysi so‘z bilan ifodalanadi?",
                            "Axloq",
                            ["Qadoq", "Ko‘lmak", "Tomorqa"],
                            "102-betdagi lug‘atga ko‘ra, axloq — odamning o‘zini tutishi va odobidir.",
                        ),
                        q(
                            "Quyidagi so‘zlardan qaysi biri doim bosh harf bilan yoziladi?",
                            "Madina (kishi ismi)",
                            ["oila", "kitob", "maktab"],
                            "Kishilarning ismlari atoqli ot bo‘lgani uchun doimo bosh harf bilan yoziladi.",
                        ),
                    ],
                },
                {
                    "title": "Kun tartibi va kun qismlari",
                    "summary": "Sahar, tong, tush va shom vaqtlari hamda kun tartibiga amal qilish foydasi.",
                    "book_page": "17–25-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "Vaqtdan unumli foydalanadigan o‘quvchi har bir ishini kun tartibi asosida bajaradi. O‘z vaqtida uyg‘onish, dars qilish, hordiq chiqarish va uxlash salomatlik garovidir.",
                        "Tilimizda kunning turli paytlari chiroyli so‘zlar bilan nomlanadi: quyosh chiqishidan oldingi g‘ira-shira payt — sahar, quyosh chiqish vaqti — tong, quyosh qoq tepaga ko‘tarilgan payt — tush, quyosh botish vaqti esa shom yoki kunbotar deyiladi.",
                        "Biror ishni puxta bajarish uchun oldindan tuzib olingan reja loyiha deb ataladi. Hordiq chiqarish esa charchoqni yozib dam olish demakdir.",
                    ],
                    "key_rules": [
                        "Sahar — quyosh chiqishidan oldin yorug‘lik paydo bo‘ladigan payt; Tong — quyosh chiqish vaqti.",
                        "Tush — quyosh osmonning qoq tepasiga ko‘tarilgan vaqt; tushda yeyiladigan ovqat tushlik deyiladi.",
                        "Shom (kunbotar) — quyoshning botish vaqti; Hordiq chiqarish — dam olish.",
                    ],
                    "examples": [
                        {"title": "Kun tartibi ketma-ketligi", "text": "Tongda badantarbiya va nonushta -> maktab mashg‘ulotlari -> tushlik -> hordiq va uy vazifasi."},
                        {"title": "Lug‘at ishi (102–103-betlar)", "text": "Behuda — foydasiz degani; vaqtni behuda o‘tkazmaslik kerak."},
                    ],
                    "quiz": [
                        q(
                            "Quyosh osmonning qoq tepasiga ko‘tarilgan vaqt nima deb ataladi?",
                            "Tush",
                            ["Sahar", "Shom", "Izg‘irin"],
                            "103-betdagi lug‘atga ko‘ra, tush — quyosh osmonning qoq tepasiga ko‘tarilgan vaqt.",
                        ),
                        q(
                            "Quyosh chiqishidan oldin g‘ira-shira yorug‘lik paydo bo‘ladigan payt qanday nomlanadi?",
                            "Sahar",
                            ["Kunbotar", "Tushlik", "Xazon"],
                            "Sahar — quyosh chiqishidan oldingi erta tong oldi payti.",
                        ),
                        q(
                            "«Hordiq chiqarish» iborasi qanday ma’noni bildiradi?",
                            "Dam olish",
                            ["Yugurib musobaqalashish", "Sabzavot ekish", "Sovuq qotish"],
                            "102-betga ko‘ra, hordiq chiqarish — mehnat yoki o‘qishdan keyin dam olishdir.",
                        ),
                    ],
                },
                {
                    "title": "Bolalarning sevimli bayramlari va tabriknoma",
                    "summary": "Milliy va oilaviy bayramlar, samimiy tilaklar hamda tabriknoma yozish qoidalari.",
                    "book_page": "26–38-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "Yurtimizda Mustaqillik bayrami, O‘qituvchi va murabbiylar kuni, Yangi yil, Navro‘z hamda Xalqaro bolalarni himoya qilish kuni kabi qutlug‘ bayramlar katta quvonch bilan nishonlanadi.",
                        "Bayram va tug‘ilgan kunlarda yaqinlarimizga iliq tilaklar yozilgan maxsus maktub — tabriknoma taqdim etamiz. Tabriknomada avval kimga murojaat qilinayotgani yoziladi, so‘ng samimiy tilaklar va oxirida kimdan ekani ko‘rsatiladi.",
                        "Narsasini birovga bergisi kelmaydigan odam qizg‘anchiq deyilsa, do‘stlariga sovg‘a va quvonch ulashadigan bola saxiy hamda mehribon hisoblanadi.",
                    ],
                    "key_rules": [
                        "Tabriknoma — bayram yoki quvonchli kun munosabati bilan tabrik so‘zlari yozilgan xat.",
                        "Gapning birinchi so‘zi bosh harf bilan boshlanadi, tilak va his-hayajonli gap oxiriga undov belgisi (!) qo‘yiladi.",
                        "Bir ishni juda yaxshi bajara olish mahorat deyiladi.",
                    ],
                    "examples": [
                        {"title": "Tabriknoma namunasi", "text": "Aziz ustozim! Sizni bayramingiz bilan chin qalbdan tabriklayman! Hurmat bilan shogirdingiz Ali."},
                        {"title": "Tinish belgisi", "text": "Bayramingiz muborak bo‘lsin! (his-hayajonli tilak oxirida undov belgisi qo‘yiladi)."},
                    ],
                    "quiz": [
                        q(
                            "Tabrik so‘zlari va ezgu tilaklar yozilgan maxsus xat nima deb ataladi?",
                            "Tabriknoma",
                            ["Loyiha", "Qadoq", "Laqab"],
                            "103-betdagi lug‘atga ko‘ra, tabriknoma — tabrik so‘zlari yozilgan xatdir.",
                        ),
                        q(
                            "Biror ishni juda yaxshi va puxta bajara olish qobiliyati nima deyiladi?",
                            "Mahorat",
                            ["Ko‘lmak", "Shabada", "Izg‘irin"],
                            "102-betdagi lug‘atda mahorat — bir ishni juda yaxshi bajara olish deb izohlangan.",
                        ),
                        q(
                            "«Tug‘ilgan kuningiz muborak bo‘lsin» kabi kuchli tilak bildirgan gap oxiriga qaysi belgi qo‘yiladi?",
                            "Undov belgisi (!)",
                            ["So‘roq belgisi (?)", "Qo‘shuv belgisi (+)", "Vergul (,)"],
                            "Kuchli his-hayajon va tilak bilan aytilgan gaplar oxiriga undov belgisi (!) qo‘yiladi.",
                        ),
                    ],
                },
            ],
            "midterm_title": "I bo‘lim yuzasidan oraliq nazorat: Men, sen, u va ular",
            "midterm_description": "Oila, odob, kun tartibi va tabriknoma mavzulari bo‘yicha 15 daqiqalik sinov.",
            "midterm_questions": [
                q(
                    "Bir ishni bajarish uchun oldindan tuzib olingan reja darslik lug‘atida nima deb ataladi?",
                    "Loyiha",
                    ["Qal’a", "Anhor", "Xazon"],
                    "102-betga ko‘ra, loyiha — bir ishni bajarish uchun oldindan reja tuzib olishdir.",
                ),
                q(
                    "Quyoshning botish vaqti qaysi so‘zlar bilan ataladi?",
                    "Shom va kunbotar",
                    ["Sahar va tong", "Tush va tushlik", "Bahor va yoz"],
                    "Lug‘atga ko‘ra, shom hamda kunbotar so‘zlari quyoshning botish paytini bildiradi.",
                ),
                q(
                    "«Behuda» so‘zining to‘g‘ri ma’nosini toping.",
                    "Foydasiz, foydasi yo‘q",
                    ["Juda ko‘p, mo‘l", "Tez va chaqqon", "Paxtaday yumshoq"],
                    "102-betdagi lug‘atda: behad — juda ko‘p, behuda — foydasiz deb ko‘rsatilgan.",
                ),
                q(
                    "«Ildam» so‘ziga ma’nosi eng yaqin bo‘lgan so‘zlar qatorini belgilang.",
                    "Chaqqon, tez",
                    ["Sekin, sustqadam", "Qalin, og‘ir", "Sovuq, muzdek"],
                    "Lug‘atga ko‘ra, ildam — chaqqon, tez; sustqadam esa sekin yuradigan demakdir.",
                ),
            ],
        },
        {
            "title": "II bo‘lim. Tabiat ne’matlari",
            "description": "Yashil sayyora, toza havo va suv, foydali hasharotlar hamda uy hayvonlarini parvarishlash.",
            "page_range": "39–72-betlar",
            "lessons": [
                {
                    "title": "Yashil sayyora va bizni o‘rab turgan borliq",
                    "summary": "Borliq, kislorod, irmoq, anhor va fasllarda tabiat o‘zgarishlari.",
                    "book_page": "40–52-betlar",
                    "estimated_minutes": 15,
                    "paragraphs": [
                        "Bizni o‘rab turgan butun olam — daraxtlar, tog‘lar, daryolar, qushlar va osmon borliq deb ataladi. Daraxt va o‘simliklar havoni tozalab, biz nafas oladigan hayotbaxsh kislorod chiqaradi.",
                        "Tog‘lardan boshlanadigan kichik daryochalar irmoq deyiladi. Irmoqlar bir-biriga qo‘shilib, katta daryolarni hosil qiladi, dalalarni sug‘oradigan katta ariq esa anhor deb ataladi.",
                        "Yil fasllari almashgani sari tabiat ham o‘zgaradi: bahorda mayin shabada essa, kuzda sarg‘ayib to‘kilgan barglar — xazon yerlarni qoplaydi, qishda esa sovuq izg‘irin shamol esadi.",
                    ],
                    "key_rules": [
                        "Borliq — bizni o‘rab turgan butun olam; Kislorod — toza havo tarkibidagi ko‘zga ko‘rinmas foydali modda.",
                        "Irmoq — kichik daryocha; Anhor — katta ariq; Ko‘lmak — chuqurchaga to‘planib qolgan suv.",
                        "Xazon — kuzda sarg‘ayib to‘kilgan barglar; Shabada — mayin shamol; Izg‘irin — juda sovuq shamol.",
                    ],
                    "examples": [
                        {"title": "Tabiat hodisasi (102-bet)", "text": "Bug‘lanmoq — quyosh issiqligi ta’sirida suvning parlanib havoga ko‘tarilishi."},
                        {"title": "Bog‘dorchilik atamasi", "text": "Payvandlash — bir o‘simlik novdasini ikkinchi o‘simlikka ulash."},
                    ],
                    "quiz": [
                        q(
                            "Biz nafas oladigan toza havo tarkibidagi ko‘zga ko‘rinmaydigan zarur modda nima?",
                            "Kislorod",
                            ["Xazon", "Ko‘lmak", "Qadoq"],
                            "102-betga ko‘ra, kislorod — biz nafas oladigan toza havo tarkibidagi modda.",
                        ),
                        q(
                            "Bir-biriga qo‘shilib katta daryolarni hosil qiladigan kichik daryocha nima deb ataladi?",
                            "Irmoq",
                            ["O‘ra", "Qal’a", "Tomorqa"],
                            "102-betdagi lug‘atda irmoq — kichik daryocha deb ta’riflangan.",
                        ),
                        q(
                            "Kuzda daraxtlardan sarg‘ayib to‘kilgan barglar qaysi so‘z bilan ifodalanadi?",
                            "Xazon",
                            ["Momiq", "Shabada", "Sa’va"],
                            "103-betga ko‘ra, xazon — kuzda sarg‘ayib to‘kilgan barglardir.",
                        ),
                    ],
                },
                {
                    "title": "Mo‘jizaviy hasharotlar va qushlar olami",
                    "summary": "Asalarining mehnati, gullarni changlatishi va tabiatdagi sayroqi qushlar.",
                    "book_page": "53–60-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "Tabiatda ko‘plab mitti jonzotlar katta foyda keltiradi. Masalan, asalari guldan gulga qo‘nib shira yig‘adi, shifobaxsh asal tayyorlaydi va bog‘dagi mevali daraxtlarning hosildor bo‘lishiga yordam beradi.",
                        "Chumolilar ham o‘z inini tartib bilan qurib, yoz bo‘yi mehnat qiladi. Bog‘ va xiyobonlarda esa sa’va, bulbul, qaldirg‘och kabi foydali qushlar zararli qurt-qumursqalarni terib, daraxtlarni asraydi.",
                        "Qish sovuqlarida qushlarga donxo‘rak yasab don sepish har bir bolaning tabiatga ko‘rsatgan chinakam mehribonligidir.",
                    ],
                    "key_rules": [
                        "Asalari — shifobaxsh asal yig‘uvchi va o‘simliklarning gullashiga yordam beruvchi foydali hasharot.",
                        "Sa’va — rang-barang patli xushovoz sayroqi qush.",
                        "Serob — ko‘p, mo‘l-ko‘l ma’nosini anglatuvchi so‘z.",
                    ],
                    "examples": [
                        {"title": "Bo‘g‘inga ajratish", "text": "a-sal-a-ri (4 bo‘g‘in), chu-mo-li (3 bo‘g‘in), qal-dir-g‘och (3 bo‘g‘in)."},
                        {"title": "Tutuq belgili so‘z", "text": "Sa’va so‘zida tutuq belgisi (’) «a» unlisini cho‘zibroq va bo‘lib talaffuz qilishga xizmat qiladi."},
                    ],
                    "quiz": [
                        q(
                            "Guldan gulga qo‘nib shira yig‘adigan va shifobaxsh asal tayyorlaydigan foydali hasharot qaysi?",
                            "Asalari",
                            ["Chivin", "Suvarak", "Chigirtka"],
                            "53-betdagi «Mo‘jizaviy hasharot» mavzusida mehnatkash asalari va uning foydasi haqida so‘z yuritiladi.",
                        ),
                        q(
                            "Darslik lug‘atida rang-barang patli sayroqi qush qanday nomlangan?",
                            "Sa’va",
                            ["Tovuq", "O‘rdak", "Pingvin"],
                            "103-betga ko‘ra, sa’va — rang-barang patli sayroqi qush.",
                        ),
                        q(
                            "«Serob» va «behad» so‘zlari qanday umumiy ma’noni bildiradi?",
                            "Ko‘p, mo‘l-ko‘l",
                            ["Kam, ozgina", "Uzoq, olis", "Sovuq, salqin"],
                            "Lug‘atda behad va serob so‘zlari ko‘p, mo‘l-ko‘l ma’nosida izohlangan.",
                        ),
                    ],
                },
                {
                    "title": "Uy hayvonlari va ularni parvarishlash",
                    "summary": "Xonadon jonivorlarining foydasi, parvarish qilish va hayvonlarga qo‘yiladigan laqablar.",
                    "book_page": "61–72-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "Odamlar qadimdan sigir, qo‘y, ot, echki, it va mushuk kabi uy hayvonlarini boqib, ularga g‘amxo‘rlik qilib keladilar. Hayvonlarga vaqtida yem-xashak va toza suv berib qarash parvarish deyiladi.",
                        "Uy hayvonlari insonga sut, qatiq, jun va kuch-ko‘mak beradi. Odamlar o‘zlari boqadigan it, mushuk yoki otlarga Olapar, Mosh, Boychibor kabi maxsus nomlar — laqablar qo‘yadilar.",
                        "Hayvonlarga qo‘yilgan laqablar ham xuddi kishilarning ismlari singari bosh harf bilan yoziladi: «Mening Olapar degan sodiq kuchugim bor».",
                    ],
                    "key_rules": [
                        "Parvarish — jonivor yoki o‘simlikka mehr bilan qaramoq, boqmoq.",
                        "Momiq — paxtaday yumshoq (masalan, momiq quyoncha yoki jo‘ja).",
                        "Hayvonlarga qo‘yilgan maxsus nomlar (Olapar, Mosh, Baroq) bosh harf bilan yoziladi.",
                    ],
                    "examples": [
                        {"title": "Imlo qoidasi", "text": "mushuk (kichik harf) — Mosh (mushukning laqabi, bosh harf); it — Olapar."},
                        {"title": "Uy hayvonlari ne’mati", "text": "Sigirdan sut va qaymoq, qo‘ydan issiq jun olinadi."},
                    ],
                    "quiz": [
                        q(
                            "O‘simlik yoki uy hayvonlariga e’tibor berib qaramoq, boqmoq nima deyiladi?",
                            "Parvarish",
                            ["Qadoq", "Xazon", "Qiyoslash"],
                            "103-betga ko‘ra, parvarish — qaramoq, boqmoq degan ma’noni bildiradi.",
                        ),
                        q(
                            "Quyidagi gaplarning qaysi birida hayvon laqabi to‘g‘ri yozilgan?",
                            "Hovlimizni Olapar qo‘riqlaydi.",
                            ["Hovlimizni olapar qo‘riqlaydi.", "Hovlimizni It qo‘riqlaydi.", "hovlimizni olapar Qo‘riqlaydi."],
                            "Hayvonlarga qo‘yilgan atoqli laqablar (Olapar) bosh harf bilan yoziladi.",
                        ),
                        q(
                            "«Paxtaday yumshoq» ma’nosini anglatuvchi so‘zni toping.",
                            "Momiq",
                            ["Qattiq", "Izg‘irin", "Yupqa"],
                            "102-betdagi lug‘atga ko‘ra, momiq — paxtaday yumshoq deganidir.",
                        ),
                    ],
                },
            ],
            "midterm_title": "II bo‘lim yuzasidan oraliq nazorat: Tabiat ne’matlari",
            "midterm_description": "Borliq, suv va havo, foydali jonzotlar hamda uy hayvonlari mavzulari bo‘yicha sinov.",
            "midterm_questions": [
                q(
                    "Issiqlik ta’sirida suvning parlanib havoga ko‘tarilishi nima deyiladi?",
                    "Bug‘lanmoq",
                    ["To‘ngmoq", "Payvandlash", "Hurpaymoq"],
                    "102-betga ko‘ra, bug‘lanmoq — issiqlik ta’sirida suvning parlanishidir.",
                ),
                q(
                    "Juda sovuq shamol bilan mayin shamol qaysi qatorda to‘g‘ri juftlangan?",
                    "Izg‘irin — juda sovuq shamol, shabada — mayin shamol",
                    ["Shabada — juda sovuq shamol, izg‘irin — mayin shamol", "Xazon — shamol, ko‘lmak — yomg‘ir", "Anhor — bulut, irmoq — tuman"],
                    "Lug‘atga ko‘ra, izg‘irin — judayam sovuq shamol, shabada esa mayin, yengil shamoldir.",
                ),
                q(
                    "Suv kabi oqish xususiyatiga ega bo‘lgan, qattiq bo‘lmagan modda nima deb ataladi?",
                    "Suyuqlik",
                    ["Qal’a", "Xazon", "O‘ra"],
                    "103-betga ko‘ra, suyuqlik — suv kabi oqish xususiyatiga ega, qattiq bo‘lmagan modda.",
                ),
                q(
                    "Hovli-joy yonida joylashgan kichik ekin maydoni qanday nomlanadi?",
                    "Tomorqa",
                    ["Ko‘lmak", "Qadoq", "Qal’a"],
                    "103-betdagi lug‘atda tomorqa — hovli-joy yonida joylashgan ekin maydoni deb berilgan.",
                ),
            ],
        },
        {
            "title": "III bo‘lim. Sog‘ tanda sog‘lom aql",
            "description": "Foydali sabzavotlar, vitaminlar, tozalik, xotirani chiniqtirish va milliy harakatli o‘yinlar.",
            "page_range": "73–103-betlar",
            "lessons": [
                {
                    "title": "Foydali sabzavotlar, vitaminlar va tozalik",
                    "summary": "Vitaminlar, immunitet, bakteriyalardan saqlanish va to‘g‘ri ovqatlanish.",
                    "book_page": "74–82-betlar",
                    "estimated_minutes": 15,
                    "paragraphs": [
                        "Sabzi, pomidor, karam, piyoz, lavlagi va ko‘katlar organizmimiz o‘sishi uchun zarur bo‘lgan foydali moddalar — vitaminlarga juda boy. Ovqatning tanamizga yaxshi singib ketishi hazm deyiladi.",
                        "Atrofda ko‘zga ko‘rinmaydigan mayda tirik organizmlar — bakteriyalar bo‘lishi mumkin. Ovqatlanishdan oldin qo‘lni sovunlab yuvish hamda meva-sabzavotlarni toza suvda chayish bizni kasallikdan asraydi.",
                        "Organizmning zararli mikrob va kasalliklardan himoyalanish kuchi immunitet deb ataladi. Vitaminli taomlar va toza havo immunitetni mustahkamlaydi.",
                    ],
                    "key_rules": [
                        "Vitamin — inson organizmi sog‘lom o‘sishi uchun zarur bo‘lgan foydali moddalar.",
                        "Bakteriya — oddiy ko‘zga ko‘rinmaydigan juda mayda tirik organizmlar.",
                        "Immunitet — organizmning zararli narsalardan va kasalliklardan himoyalanish qobiliyati.",
                    ],
                    "examples": [
                        {"title": "Sabzavotlarni saqlash (103-bet)", "text": "Qish uchun sabzi va kartoshka maxsus qazilgan chuqurlik — o‘rada saqlanadi."},
                        {"title": "Gigiyena qoidasi", "text": "Ko‘chadan qaytgach va dasturxonga o‘tirishdan oldin qo‘llarni 20 soniya sovunlab yuvamiz."},
                    ],
                    "quiz": [
                        q(
                            "Organizmning zararli mikrob va kasalliklardan himoyalanish xususiyati nima deb ataladi?",
                            "Immunitet",
                            ["Daromad", "Qadoq", "Laqab"],
                            "102-betga ko‘ra, immunitet — organizmning zararli narsalardan himoyalanishidir.",
                        ),
                        q(
                            "Sabzavot va mevalar tarkibidagi inson tanasi uchun juda zarur foydali moddalar nima?",
                            "Vitaminlar",
                            ["Xazonlar", "Ko‘lmaklar", "Qal’alar"],
                            "103-betga ko‘ra, vitamin — inson va hayvon organizmi uchun zarur foydali moddalardir.",
                        ),
                        q(
                            "Ovqatning inson tanasiga yaxshi singib ketish jarayoni lug‘atda qanday nomlangan?",
                            "Hazm",
                            ["Parvarish", "Payvandlash", "Qiyoslash"],
                            "102-betdagi lug‘atda hazm — ovqatning odam tanasiga yaxshi singib ketishi deb ko‘rsatilgan.",
                        ),
                    ],
                },
                {
                    "title": "Xotiram kuchli bo‘lsin desangiz",
                    "summary": "Diqqatni jamlash, she’r yodlash, qiyoslash va aqliy mashqlar.",
                    "book_page": "83–91-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "O‘qigan ertak va qoidalarimizni uzoq vaqt eslab qolish uchun xotirani har kuni mashq qildirish kerak. She’r va topishmoqlar yodlash, ertak mazmunini qayta so‘zlab berish xotirani charxlaydi.",
                        "Ikki va undan ortiq narsaning o‘xshash hamda farqli jihatlarini solishtirish qiyoslamoq deyiladi. Narsalarni qiyoslab o‘rganish bolaning zukkoligini oshiradi.",
                        "Shuningdek, kechasi vaqtida uxlash, yong‘oq va mayiz kabi foydali mahsulotlar iste’mol qilish hamda telefon ekraniga uzoq tikilmaslik miya faoliyatini yaxshilaydi.",
                    ],
                    "key_rules": [
                        "Qiyoslamoq — bir nechta narsa yoki hodisani o‘zaro solishtirish.",
                        "Ruhan — insonning kayfiyati va ichki holatiga oid; Jismonan — insonning tana kuchiga oid.",
                        "She’r yodlash, mutolaa va to‘laqonli uyqu xotirani mustahkamlaydi.",
                    ],
                    "examples": [
                        {"title": "Qiyoslash mashqi", "text": "Olma bilan behini rangi, shakli va ta’miga ko‘ra o‘zaro qiyoslang."},
                        {"title": "Xotira o‘yini", "text": "Stol ustidagi 5 ta o‘quv quroliga 10 soniya qarab, so‘ng ko‘zni yumib ularni tartib bilan sanang."},
                    ],
                    "quiz": [
                        q(
                            "Bir nechta narsani o‘zaro solishtirib o‘rganish nima deb ataladi?",
                            "Qiyoslamoq",
                            ["Hurpaymoq", "Bug‘lanmoq", "Qapishish"],
                            "103-betdagi lug‘atga ko‘ra, qiyoslamoq — bir nechta narsani o‘zaro solishtirishdir.",
                        ),
                        q(
                            "Quyidagi odatlardan qaysi biri xotirani kuchaytirishga yordam beradi?",
                            "She’r yodlash, kitob o‘qish va vaqtida uxlash",
                            ["Yarim tungacha telefon o‘ynash", "Nonushta qilmasdan yurish", "Darslarni oxirgi kunga qoldirish"],
                            "83-betdagi mavzuda mutolaa, she’r yodlash va sog‘lom uyqu xotira garovi ekani tushuntiriladi.",
                        ),
                        q(
                            "«Jismonan» va «ruhan» so‘zlari nimani anglatadi?",
                            "Jismonan — tanaga oid, ruhan — kayfiyatga oid",
                            ["Ikkalasi ham ob-havoga oid", "Jismonan — daryoga oid, ruhan — tog‘ga oid", "Ikkalasi ham idish-tovoqqa oid"],
                            "Lug‘atga ko‘ra (102–103-betlar), jismonan — odam tanasiga oid, ruhan — odam kayfiyatiga oid.",
                        ),
                    ],
                },
                {
                    "title": "«Oq terakmi, ko‘k terak?» — milliy o‘yinlar va do‘stlik",
                    "summary": "Toza havodagi harakatli o‘yinlar, jamoaviy hamjihatlik va nutq ravonligi.",
                    "book_page": "92–103-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "O‘zbek bolalarining «Oq terakmi, ko‘k terak?», «Bekinmachoq», «Quvlashmachoq» kabi milliy o‘yinlari nafaqat quvnoq, balki tanani chiniqtiruvchi va chaqqonlikni oshiruvchi mashg‘ulotdir.",
                        "«Oq terakmi, ko‘k terak? Bizdan sizga kim kerak?» deya aytiladigan ohangdor satrlar bolalarning talaffuzini ravon qiladi va jamoa bo‘lib ahil o‘ynashga o‘rgatadi.",
                        "O‘yin vaqtida qoidalarga halol amal qilish, yiqilgan o‘rtoqqa yordam qo‘lini cho‘zish va xushmuomala bo‘lish chinakam do‘stlik belgisidir.",
                    ],
                    "key_rules": [
                        "Toza havoda harakatli o‘yinlar o‘ynash o‘quvchini ham jismonan, ham ruhan tetik qiladi.",
                        "Organizm — odam va boshqa tirik jonzotlarning butun tanasi.",
                        "O‘yin qoidalariga halol amal qilish va do‘stlarni hurmat qilish odobli o‘quvchi fazilatidir.",
                    ],
                    "examples": [
                        {"title": "O‘yin aytimi (92-bet)", "text": "— Oq terakmi, ko‘k terak? — Bizdan sizga kim kerak?"},
                        {"title": "Lug‘at boyligi (103-bet)", "text": "Yupqa — qalin emas, nozik; Chatoq — noto‘g‘ri, xato."},
                    ],
                    "quiz": [
                        q(
                            "«Bizdan sizga kim kerak?» misrasi qaysi mashhur milliy bolalar o‘yinida aytiladi?",
                            "«Oq terakmi, ko‘k terak?»",
                            ["«Shaxmat»", "«Krossvord»", "«Kubik yig‘ish»"],
                            "92-betdagi mavzuda «Oq terakmi, ko‘k terak?» milliy harakatli o‘yini o‘rganiladi.",
                        ),
                        q(
                            "Odam va boshqa jonzotlarning butun tanasi bir so‘z bilan qanday ataladi?",
                            "Organizm",
                            ["Qadoq", "Mahsulot", "Anhor"],
                            "103-betga ko‘ra, organizm — odam va boshqa jonzotlarning butun tanasidir.",
                        ),
                        q(
                            "Mahsulotning ustki o‘rami darslik lug‘atida nima deb nomlangan?",
                            "Qadoq",
                            ["O‘ra", "Tomorqa", "Qal’a"],
                            "103-betdagi lug‘atga ko‘ra, qadoq — mahsulotning ustki o‘rami.",
                        ),
                    ],
                },
            ],
            "midterm_title": "III bo‘lim yuzasidan oraliq nazorat: Sog‘ tanda sog‘lom aql",
            "midterm_description": "Salomatlik, vitaminlar, xotira va milliy o‘yinlar bo‘yicha 15 daqiqalik oraliq sinov.",
            "midterm_questions": [
                q(
                    "Ko‘zga ko‘rinmaydigan juda mayda tirik organizmlar nima deb ataladi?",
                    "Bakteriya",
                    ["Qal’a", "Irmoq", "Tabriknoma"],
                    "102-betga ko‘ra, bakteriya — ko‘zga ko‘rinmaydigan mayda tirik organizmlardir.",
                ),
                q(
                    "Sabzavot va donlarni qishda saqlash uchun osti kengroq qilib qazilgan chuqurlik nima deyiladi?",
                    "O‘ra",
                    ["Ko‘lmak", "Anhor", "Peshtoq"],
                    "103-betga ko‘ra, o‘ra — sabzavot va don ko‘mish uchun maxsus qazilgan chuqurlik.",
                ),
                q(
                    "Odamlar mehnat qilib ishlab chiqargan narsa lug‘atda qanday ataladi?",
                    "Mahsulot",
                    ["Borliq", "Shabada", "Xazon"],
                    "102-betga ko‘ra, mahsulot — odamlar ishlab chiqargan narsa.",
                ),
                q(
                    "«Yupqa» so‘zining qarama-qarshi (zid) ma’nosini toping.",
                    "Qalin",
                    ["Nozik", "Kichik", "Yumshoq"],
                    "103-betda «yupqa» so‘zi «qalin emas, nozik» deb izohlangan, uning ziddi — qalin.",
                ),
            ],
        },
    ],
    "final_title": "1-sinf «Ona tili va O‘qish» fanidan yakuniy nazorat testi",
    "final_description": "1-sinf «Ona tili va o‘qish savodxonligi» darsligining barcha bo‘limlari va lug‘ati bo‘yicha yakuniy sinov.",
    "final_questions": [
        q(
            "Quyidagi qatorlarning qaysi birida kun vaqtlari ertalabdan kechgacha to‘g‘ri tartibda joylashgan?",
            "Sahar -> Tong -> Tush -> Shom",
            ["Shom -> Tush -> Tong -> Sahar", "Tush -> Sahar -> Shom -> Tong", "Tong -> Shom -> Sahar -> Tush"],
            "Kun sahardan boshlanib, tong otadi, tush bo‘ladi va kechqurun shom (kunbotar) kiradi.",
        ),
        q(
            "Mustahkam devor bilan o‘ralgan, yaxshi himoyalangan tarixiy bino yoki shaharcha nima deb ataladi?",
            "Qal’a",
            ["Tomorqa", "O‘ra", "Anhor"],
            "103-betga ko‘ra, qal’a — mustahkam devor bilan o‘ralgan, himoyalangan bino yoki shaharcha.",
        ),
        q(
            "Ko‘rish yoki ushlash mumkin bo‘lgan (ba’zan ko‘zga ko‘rinmas darajada mayda) narsalar umumiy nom bilan nima deyiladi?",
            "Modda",
            ["Laqab", "Tabriknoma", "Loyiha"],
            "102-betdagi lug‘atga ko‘ra, bunday narsalar modda deb ataladi.",
        ),
        q(
            "Yilning ma’lum bir fasliga oid narsa (masalan, faslga mos kiyim yoki meva) qanday ataladi?",
            "Mavsumiy",
            ["Behuda", "Sustqadam", "Qizg‘anchiq"],
            "102-betdagi lug‘atda mavsumiy — yilning ma’lum vaqtiga oid deb izohlangan.",
        ),
        q(
            "Quyidagi gaplarning qaysi birida barcha atoqli otlar imlo qoidasiga mos yozilgan?",
            "Sardor va Malika Toshkent shahriga sayohat qildilar.",
            ["sardor va malika toshkent shahriga sayohat qildilar.", "Sardor va malika toshkent Shahriga sayohat qildilar.", "sardor va Malika Toshkent Shahriga Sayohat qildilar."],
            "Kishi ismlari (Sardor, Malika) va shahar nomlari (Toshkent) bosh harf bilan yoziladi.",
        ),
        q(
            "Biror o‘simlik novdasini ikkinchi o‘simlikka ulash usuli bog‘dorchilikda nima deyiladi?",
            "Payvandlash",
            ["Bug‘lanish", "Qadoqlash", "Miriqish"],
            "103-betga ko‘ra, payvandlash — biror o‘simlik novdasini boshqa o‘simlikka ulashdir.",
        ),
        q(
            "Katta ariq ma’nosini bildiradigan so‘zni toping.",
            "Anhor",
            ["Ko‘lmak", "Qadoq", "Xazon"],
            "102-betdagi birinchi lug‘at so‘zi: Anhor — katta ariq.",
        ),
    ],
}


TARBIYA_SUBJECT: dict[str, Any] = {
    "grade_number": 1,
    "name": "Tarbiya",
    "slug": "1-sinf-tarbiya",
    "icon": "heart",
    "color": "#10B981",
    "description": "1-sinf «Tarbiya: Baxt va muvaffaqiyat sirlari» darsligi asosida odob-axloq, vatanparvarlik, xavfsizlik va madaniyat saboqlari.",
    "pdf_source": "1-sinf/logoТарбия 1-синф ПДФ (2).pdf",
    "chapters": [
        {
            "title": "I bob. Men O‘zbekiston farzandiman — Vatan va ilm",
            "description": "Vatan ishonchi, salomlashish odobi, ezgu orzu, bilim olish sirlari va maktab qoidalari.",
            "page_range": "5–24-betlar",
            "lessons": [
                {
                    "title": "Vatan ishonchi va salomlashish odobi",
                    "summary": "Ona Vatanga muhabbat hamda «Assalomu alaykum» salomlashish qoidalari.",
                    "book_page": "5–9-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "Jonajon O‘zbekistonimiz har bir o‘g‘il-qizning bilimli, sog‘lom va baxtli inson bo‘lib ulg‘ayishini istaydi. Maktabda a’lo o‘qish va kattalarni hurmat qilish — Vatan ishonchini oqlashning ilk qadamidir.",
                        "Odob salomdan boshlanadi. «Assalomu alaykum» degani «Sizga tinchlik va salomatlik tilayman» ma’nosini bildiradi. Salomga «Va alaykum assalom» deb alik olinadi.",
                        "Salomlashish qoidasiga ko‘ra, kichik kattaga, piyoda o‘tirgan kishiga, xonaga kirib kelgan odam ichkaridagilarga birinchi bo‘lib ochiq chehra bilan salom beradi.",
                    ],
                    "key_rules": [
                        "«Assalomu alaykum» — «Sizga tinchlik va omonlik tilayman» degan ezgu tilakdir.",
                        "Kichik yoshdagi inson o‘zidan kattaga birinchi bo‘lib salom beradi.",
                        "Salom berilganda jilmayib, ovozni eshitiladigan darajada muloyim aytish odobdandir.",
                    ],
                    "examples": [
                        {"title": "Kundalik odat (6-bet)", "text": "Ertalab uyg‘ongach, ota-onamiz va oila a’zolarimizga salom berib, xayrli tong tilaymiz."},
                        {"title": "Maktab yo‘lida", "text": "Mahalladagi qo‘shnilar va maktabdagi ustozlarga odob bilan salom beramiz."},
                    ],
                    "quiz": [
                        q(
                            "«Assalomu alaykum» so‘zining ma’nosi nimani anglatadi?",
                            "Sizga tinchlik va salomatlik tilayman",
                            ["Menga yordam bering", "Tezroq yo‘l bering", "Bugun havo juda issiq"],
                            "Salomlashish — qarshimizdagi insonga tinchlik va sog‘lik tilash demakdir.",
                        ),
                        q(
                            "Odob qoidasiga ko‘ra, kim birinchi bo‘lib salom beradi?",
                            "Kichik kattaga va xonaga kirgan kishi o‘tirganlarga",
                            ["Faqat kattalar kichiklarga", "Hech kim salom bermaydi", "Ichkarida o‘tirgan odam kirib kelganga"],
                            "6–9-betlardagi qoidaga binoan, yoshi kichik kattaga va kirib kelgan kishi o‘tirganlarga salom beradi.",
                        ),
                        q(
                            "1-sinf o‘quvchisi Vatan ishonchini qanday oqlaydi?",
                            "Yaxshi o‘qish, odobli bo‘lish va tabiatni asrash bilan",
                            ["Darsga kechikib borish bilan", "Kitoblarni yirtish bilan", "Vaqtni behuda o‘tkazish bilan"],
                            "5-betdagi «Vatan ishonchi» mavzusida bilim va go‘zal xulq Vatan kelajagi ekani uqtiriladi.",
                        ),
                    ],
                },
                {
                    "title": "Mening orzum va bilim olish sirlari",
                    "summary": "Oldimizga maqsad qo‘yish, diqqat bilan tinglash va kitobni avaylash.",
                    "book_page": "10–15-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "Har bir insonning ezgu orzusi bo‘ladi: kimdir shifokor, kimdir muhandis, kimdir ustoz yoki uchuvchi bo‘lishni xohlaydi. Orzuga yetish uchun esa kichiklikdan sabr bilan ilm o‘rganish zarur.",
                        "Bilim olishning muhim sirlari bor: darsda ustozni diqqat bilan tinglash, tushunmagan narsani odob bilan qo‘l ko‘tarib so‘rash va uy vazifalarini o‘z vaqtida bajarish.",
                        "Kitob — eng yaqin do‘st va bilim manbai. Darslikka chizmaslik, sahifalarini buklamaslik va toza saqlash ziyoli o‘quvchining burchidir.",
                    ],
                    "key_rules": [
                        "Orzuga erishish uchun aniq maqsad, mehnatsevarlik va mustahkam bilim kerak.",
                        "Sinfda javob bermoqchi yoki savol so‘ramoqchi bo‘lsak, shovqin solmasdan qo‘l ko‘taramiz.",
                        "Kitob va o‘quv qurollarini ozoda tutish bilim olish madaniyatiga kiradi.",
                    ],
                    "examples": [
                        {"title": "Bilim siri (12-bet)", "text": "Har kuni yangi bir narsani o‘rganib borish katta muvaffaqiyatga eltadi."},
                        {"title": "Sinf odobi", "text": "Partadosh gapirayotganda uning so‘zini bo‘lmasdan oxirigacha tinglaymiz."},
                    ],
                    "quiz": [
                        q(
                            "Dars vaqtida savol bermoqchi yoki javob aytmoqchi bo‘lgan o‘quvchi qanday yo‘l tutadi?",
                            "Tinchgina qo‘l ko‘tarib, ustoz ruxsatini kutadi",
                            ["O‘rnidan sakrab baqiradi", "Partadoshini turtadi", "Ruxsatsiz doskaga chiqib ketadi"],
                            "12–15-betlarda darsda tartib va qo‘l ko‘tarib javob berish qoidasi o‘rgatiladi.",
                        ),
                        q(
                            "Orzular ro‘yobga chiqishi uchun eng avvalo nima zarur?",
                            "Ilm olish, mehnat qilish va intilish",
                            ["Faqat uxlab orzu qilish", "Vazifalarni bajarmaslik", "Kitoblarni yopib qo‘yish"],
                            "10-betdagi «Mening orzum» mavzusida orzuga ilm va harakat orqali yetilishi tushuntiriladi.",
                        ),
                        q(
                            "Darslik va kitoblarni qanday tutish to‘g‘ri hisoblanadi?",
                            "Muqovalab, yozmasdan va yirtmasdan toza saqlash",
                            ["Varaqlaridan samolyot yasash", "Har betiga ruchka bilan chizish", "Yomg‘ir ostida qoldirish"],
                            "Kitob ko‘p yillar xizmat qilishi uchun uni avaylab saqlash zarur.",
                        ),
                    ],
                },
                {
                    "title": "Maktabim — gulshanim va ertak qahramonlari sabog‘i",
                    "summary": "Maktab mulkini asrash, do‘stlik va xalq ertaklaridagi ezgulik g‘oyalari.",
                    "book_page": "16–24-betlar",
                    "estimated_minutes": 13,
                    "paragraphs": [
                        "Maktab — bizning ikkinchi uyimiz. Sinf xonasini ozoda saqlash, partalarga chizmaslik, hovlidagi gul va nihollarni parvarish qilish har birimizning vazifamizdir.",
                        "Xalq ertaklaridagi Zumrad, Kenja botir kabi mehnatkash, rostgo‘y va jasur qahramonlar bizga yaxshilik har doim yomonlik ustidan g‘alaba qozonishini o‘rgatadi.",
                        "Sinfdoshlar bilan ahil bo‘lish, o‘quv quroli unutib qoldirilganda o‘rtoqqa yordamlashish maktab hayotini yanada quvonchli qiladi.",
                    ],
                    "key_rules": [
                        "Maktab jihozlari barcha o‘quvchilar uchun umumiy mulkdir — ularni asrab-avaylaymiz.",
                        "Ertaklardagi ezgu qahramonlardan rostgo‘ylik, mehnatsevarlik va mardlikni o‘rganamiz.",
                        "Do‘stga qiyin paytda ko‘maklashish chin insoniy fazilatdir.",
                    ],
                    "examples": [
                        {"title": "Ertakdan ibrat (22-bet)", "text": "«Zumrad va Qimmat» ertagida Zumradning mehnatsevarligi va shirinso‘zligi unga baxt keltiradi."},
                        {"title": "Navbatchilik", "text": "Tanaffusda sinf xonasini shamollatish va xattaxtani toza tutishga ko‘maklashamiz."},
                    ],
                    "quiz": [
                        q(
                            "«Zumrad va Qimmat» ertagida Zumrad qaysi fazilati bilan barchaga ibrat bo‘ladi?",
                            "Mehnatsevarligi, odobi va kamtarligi bilan",
                            ["Dangasaligi va qo‘polligi bilan", "Yolg‘onchiligi bilan", "Maqtanchoqligi bilan"],
                            "22-betdagi mavzuda ertak qahramonlarining mehnatsevarlik va shirinso‘zlik fazilatlari tahlil qilinadi.",
                        ),
                        q(
                            "Maktab partasi va sinf jihozlariga qanday munosabatda bo‘lish kerak?",
                            "Ularni chizmasdan, sindirmasdan ozoda saqlash kerak",
                            ["Partaga ismimizni o‘yib yozish kerak", "Stullarni tepib o‘ynash kerak", "Qog‘ozlarni polga tashlash kerak"],
                            "16-betdagi «Maktabim – gulshanim» mavzusi maktabni o‘z uyimizdek asrashga chorlaydi.",
                        ),
                        q(
                            "Partadoshingiz qalamini uyda unutib qoldirgan bo‘lsa, qanday yo‘l tutasiz?",
                            "Zaxira qalamimni mamnuniyat bilan berib turaman",
                            ["Ustidan kulaman", "Hech kimga bermayman deb yashirib olaman", "Darsni buzib janjal qilaman"],
                            "Ahillik va hamjihatlik sinfdoshlar o‘rtasidagi do‘stlikni mustahkamlaydi.",
                        ),
                    ],
                },
            ],
            "midterm_title": "I bob yuzasidan oraliq nazorat: Men O‘zbekiston farzandiman",
            "midterm_description": "Salomlashish odobi, bilim sirlari va maktab madaniyati bo‘yicha 15 daqiqalik sinov.",
            "midterm_questions": [
                q(
                    "Salom bergan insonga qanday javob (alik) qaytariladi?",
                    "«Va alaykum assalom» deb muloyim javob beriladi",
                    ["Indamasdan o‘tib ketiladi", "Orqaga o‘girilib olinadi", "Faqat qo‘l silkitib qo‘yiladi"],
                    "Salom berish qanchalik muhim bo‘lsa, samimiy alik olish ham shunchalik muhim odobdir.",
                ),
                q(
                    "Darslikning to‘liq nomi qanday?",
                    "Tarbiya: Baxt va muvaffaqiyat sirlari",
                    ["Tarbiya: Faqat o‘yinlar kitobi", "Tarbiya: Tez yugurish qoidalari", "Tarbiya: Sayohat xaritasi"],
                    "Darslik muqovasida (3-bet) «Tarbiya 1: Baxt va muvaffaqiyat sirlari» deb ko‘rsatilgan.",
                ),
                q(
                    "Maktabga kechikmaslik uchun o‘quvchi o‘quv qurollarini qachon tayyorlab qo‘yishi ma’qul?",
                    "Kechqurun uxlashdan oldin jadval asosida",
                    ["Dars boshlangandan keyin", "Maktab darvozasi oldida", "Faqat yakshanba kuni"],
                    "Kechqurun sumkani tartiblab qo‘yish ertalab shoshilmaslik va hech narsani unutmaslikka yordam beradi.",
                ),
                q(
                    "Birovning fikrini bo‘lmasdan oxirigacha eshitish qanday fazilat sanaladi?",
                    "Tinglash madaniyati va suhbatdoshga hurmat",
                    ["Qo‘rqoqlik belgisi", "Vaqt yo‘qotish", "Bebarvolik"],
                    "Suhbatdosh va ustozni diqqat bilan tinglash yuksak tarbiya belgisidir.",
                ),
            ],
        },
        {
            "title": "II bob. Mahallam va xavfsizlik qoidalari",
            "description": "Me’yor hissi, mahalla qadriyatlari, notanish kishilar bilan muomala va xavfli vaziyatlarda to‘g‘ri harakat.",
            "page_range": "25–41-betlar",
            "lessons": [
                {
                    "title": "Har narsaning o‘z o‘lchovi bor va mahallam odobi",
                    "summary": "Vaqt va ishlarda me’yorni bilish, qo‘shnichilik hurmati va mahalla obodligi.",
                    "book_page": "25–33-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "Hayotda har bir narsaning o‘z me’yori va o‘lchovi bor: shirinlikni haddan ortiq yeyish tishga zarar yetkazsa, televizor yoki o‘yinga berilib ketish darslardan chalg‘itadi. Tejamkor bola suvni ham, elektr nurini ham isrof qilmaydi.",
                        "Biz yashaydigan ko‘cha va qo‘shnilar davrasi — mahallamizdir. Mahallada kattalarga salom berish, keksalarning qo‘lidagi yengil yukiga qarashish va ko‘chani ozoda tutish juda savobli ishdir.",
                        "Qo‘shnilar bir-biri bilan inoq yashab, hashar orqali daraxt ekib ko‘chalarni obod qilsalar, bunday mahallada yashash barchaga yoqimli bo‘ladi.",
                    ],
                    "key_rules": [
                        "Me’yorni bilish — ovqatlanishda, o‘yinda va dam olishda haddan oshmaslikdir.",
                        "Suv, non va elektr quvvatini isrof qilmaslik tarbiyali farzand odatidir.",
                        "Mahalladagi kattalarni hurmat qilish va ko‘chaga chiqindi tashlamaslik barchamizning burchimiz.",
                    ],
                    "examples": [
                        {"title": "Tejamkorlik misoli (25-bet)", "text": "Tish yuvayotganda suv jo‘mragini bekorga ochiq qoldirmaymiz."},
                        {"title": "Mahalla odobi (30-bet)", "text": "Hovli va ko‘chamiz oldiga gul hamda daraxt ko‘chatlari ekishda kattalarga ko‘maklashamiz."},
                    ],
                    "quiz": [
                        q(
                            "«Har narsaning o‘z o‘lchovi bor» mavzusidan qanday xulosa chiqaramiz?",
                            "Ovqatda, o‘yinda va har bir ishda me’yorga amal qilib, isrofdan saqlanish kerak",
                            ["Kun bo‘yi faqat shirinlik yeyish kerak", "Suv jo‘mragini doim ochiq qoldirish kerak", "Tun bo‘yi multfilm ko‘rish kerak"],
                            "25-betdagi mavzuda har bir ishda me’yor va tejamkorlik salomatlik hamda baraka siri ekani o‘rgatiladi.",
                        ),
                        q(
                            "Mahallamiz obod va chiroyli bo‘lishi uchun nima qilishimiz lozim?",
                            "Chiqindini faqat maxsus qutiga tashlash va ko‘chatlarni asrash",
                            ["Daraxt shoxlarini sindirish", "Muzqaymoq qog‘ozini yo‘lga uloqtirish", "Devorlarga bo‘yoq surtish"],
                            "30-betdagi «Mening mahallamda yashash yaxshi» mavzusida tozalik va obodonchilik targ‘ib qilinadi.",
                        ),
                        q(
                            "Xonadan chiqayotganda yoniq qolgan chiroqni nima qilish kerak?",
                            "O‘chirib chiqish kerak",
                            ["Yana boshqa chiroqlarni ham yoqib ketish kerak", "E’tibor bermaslik kerak", "Kechgacha yoniq qoldirish kerak"],
                            "Elektr energiyasini tejash tabiat va oila mablag‘ini asrashga xizmat qiladi.",
                        ),
                    ],
                },
                {
                    "title": "Notanish kishi kim? Shaxsiy xavfsizlik",
                    "summary": "Begona kishilar bilan ehtiyotkor muloqot va ota-ona ruxsatisiz hech qayerga ketmaslik.",
                    "book_page": "34–36-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "Oila a’zolarimiz, yaqin qarindoshlarimiz va ustozlarimiz biz uchun tanish insonlardir. Biz ilgari ko‘rmagan, ota-onamiz tanishtirmagan har qanday odam esa notanish kishi hisoblanadi.",
                        "Ko‘chada notanish kishi shirinlik yoki o‘yinchoq berib, «Yur, seni ota-onang oldiga olib boraman» desa ham, u bilan aslo ketmaslik kerak! Xushmuomala, lekin qat’iy ohangda «Yo‘q, rahmat» deb odamlar gavjum joyga yoki maktab ichiga qaytish zarur.",
                        "Uyda yolg‘iz qolganda eshikni begona odamlarga ochmaslik va uy manzili yoki kalit qaydaligini notanishlarga aytmaslik shaxsiy xavfsizlikning oltin qoidasidir.",
                    ],
                    "key_rules": [
                        "Notanish kishidan shirinlik, sovg‘a olmaymiz va uning mashinasiga o‘tirmaymiz.",
                        "Uyda yolg‘iz bo‘lganda begona kishilarga eshikni aslo ochmaymiz.",
                        "Shubhali holatda darhol ota-ona, ustoz yoki ichki ishlar xodimiga murojaat qilamiz.",
                    ],
                    "examples": [
                        {"title": "Vaziyat tahlili (34-bet)", "text": "Begona kishi kuchukcha ko‘rsatish bahonasida chetga chaqirsa, qat’iy rad etib ustozimiz oldiga boramiz."},
                        {"title": "Uy qoidasi", "text": "Eshik taqillaganda «Kim u?» deb so‘raymiz, begona bo‘lsa ochmasdan ota-onamizga qo‘ng‘iroq qilamiz."},
                    ],
                    "quiz": [
                        q(
                            "Ko‘chada notanish kishi sizga shirinlik uzatib, mashinasiga taklif qilsa, qanday yo‘l tutish shart?",
                            "Sovg‘ani olmasdan «Yo‘q» deb rad etish va darhol kattalar bor xavfsiz joyga borish",
                            ["Shirinlikni olib mashinaga chiqish", "U bilan uzoq suhbatlashib ketish", "Uy kalitini unga berish"],
                            "34-betdagi xavfsizlik qoidasiga ko‘ra, notanish kishining sovg‘asi olinmaydi va u bilan birga ketilmaydi.",
                        ),
                        q(
                            "Uyda yolg‘iz qolgan vaqtda notanish odam eshik qo‘ng‘irog‘ini chalsa nima qilish kerak?",
                            "Eshikni ochmaslik va darhol ota-onaga telefon orqali xabar berish",
                            ["Darrov eshikni katta ochish", "Uyda hech kim yo‘qligini baland ovozda aytish", "Uni ichkariga choyga taklif qilish"],
                            "Begona odamlarga eshik ochmaslik va uyda yolg‘izlikni bildirmaslik muhim himoya chorasidir.",
                        ),
                        q(
                            "Quyidagilardan kimlar siz uchun ishonchli yaqin insonlar hisoblanadi?",
                            "Ota-onamiz va sinf rahbarimiz",
                            ["Ko‘chada endi uchragan begona yo‘lovchi", "Internetdagi notanish odam", "Bozorda sovg‘a va’da qilgan begona kishi"],
                            "Faqat ota-onamiz va ular ishongan yaqinlar hamda ustozimizgina xavfsiz maslahatchimizdir.",
                        ),
                    ],
                },
                {
                    "title": "Xavfli vaziyatlarda to‘g‘ri harakat va qutqaruv raqamlari",
                    "summary": "Yo‘l harakati qoidalari, olov va elektrdan ehtiyot bo‘lish hamda shoshilinch chaqiruv raqamlari.",
                    "book_page": "37–41-betlar",
                    "estimated_minutes": 15,
                    "paragraphs": [
                        "Ko‘chada harakatlanganda faqat piyodalar o‘tish joyidan va svetoforning yashil chirog‘i yonganda yo‘lni kesib o‘tamiz. Qizil chiroq — to‘xtash, sariq chiroq — tayyorlanish va diqqat qilish belgisidir.",
                        "Uyda gugurt, gaz plitasi hamda ho‘l qo‘l bilan elektr rozetkalariga tegish juda xavfli! Kichik ehtiyotsizlik yong‘in yoki jarohatga sabab bo‘lishi mumkin.",
                        "Favqulodda vaziyat yuz berganda vahimaga tushmasdan kattalarni chaqirish va qutqaruv raqamlarini bilish zarur: 101 — yong‘in xavfsizligi, 102 — ichki ishlar, 103 — tez tibbiy yordam, 104 — gaz xizmati, 1050 — qutqaruv xizmati.",
                    ],
                    "key_rules": [
                        "Svetoforning qizil chirog‘ida to‘xtaymiz, yashil chirog‘ida esa ikki tomonga qarab yo‘ldan o‘tamiz.",
                        "101 — o‘t o‘chirish (yong‘in xizmati), 102 — ichki ishlar, 103 — tez tibbiy yordam.",
                        "Gugurt, o‘tkir buyumlar va elektr simlari o‘yinchoq emas!",
                    ],
                    "examples": [
                        {"title": "Tezkor raqamlar (38-bet)", "text": "Kimdir og‘ir betob bo‘lib qolsa — 103, yong‘in chiqsa — 101 raqamiga qo‘ng‘iroq qilinadi."},
                        {"title": "Yo‘l qoidasi", "text": "Koptok yo‘lga dumalab ketsa, mashinalar qatnov qismiga yugurib chiqmaymiz."},
                    ],
                    "quiz": [
                        q(
                            "Yong‘in sodir bo‘lganda qaysi qisqa qutqaruv raqamiga qo‘ng‘iroq qilinadi?",
                            "101",
                            ["109", "200", "999"],
                            "O‘zbekistonda yong‘in xavfsizligi xizmatining shoshilinch raqami — 101.",
                        ),
                        q(
                            "Bemor insonga shoshilinch shifokor yordami kerak bo‘lganda qaysi raqam teriladi?",
                            "103",
                            ["101", "104", "100"],
                            "Tez tibbiy yordam xizmati raqami — 103.",
                        ),
                        q(
                            "Piyoda svetoforning qaysi chirog‘i yongandagina yo‘ldan o‘tishi mumkin?",
                            "Yashil chiroq yonganda",
                            ["Qizil chiroq yonganda", "Barcha chiroqlar o‘chganda yugurib", "Sariq chiroq yonganda ko‘zni yumib"],
                            "Piyodalar svetoforining yashil chirog‘i yo‘ldan ehtiyotkorlik bilan o‘tishga ruxsat beradi.",
                        ),
                    ],
                },
            ],
            "midterm_title": "II bob yuzasidan oraliq nazorat: Mahallam va xavfsizlik",
            "midterm_description": "Tejamkorlik, mahalla odobi va favqulodda vaziyatlarda xavfsizlik bo‘yicha sinov.",
            "midterm_questions": [
                q(
                    "Ichki ishlar xizmatini chaqirish uchun qaysi qisqa raqamdan foydalaniladi?",
                    "102",
                    ["103", "104", "108"],
                    "102 — ichki ishlar (huquq-tartibot) xizmatining shoshilinch chaqiruv raqami.",
                ),
                q(
                    "Xonada gaz hidi sezilganda nima qilish qat’iyan man etiladi?",
                    "Gugurt chaqish va elektr chiroq tugmasini bosish",
                    ["Derazani ochib xonani shamollatish", "Kattalarni chaqirish", "104 gaz xizmatiga xabar berish"],
                    "Gaz sizib chiqqanda gugurt chaqish yoki elektr tugmasini bosish uchqun chiqarishi mumkin; avval deraza ochiladi va 104 chaqiriladi.",
                ),
                q(
                    "Savdo markazida ota-onangizni ko‘zdan yo‘qotib qo‘ysangiz, eng to‘g‘ri harakat qaysi?",
                    "Joyidan uzoqlashmay, markaz qo‘riqchisi yoki ma’muriyat xodimiga murojaat qilish",
                    ["Ko‘chaga yugurib chiqib notanish mashinaga o‘tirish", "Boshqa mahallaga piyoda ketib qolish", "Yashirinib hech kimga javob bermaslik"],
                    "Jamoat joyida adashib qolganda rasmiy xodim yoki qo‘riqchiga murojaat qilish eng xavfsiz yo‘ldir.",
                ),
                q(
                    "Mahallada keksa qo‘shni qo‘lida xalta ko‘tarib kelayotganini ko‘rsangiz nima qilasiz?",
                    "Salom berib, eshigini ochib berish yoki yengil yukiga qarashishni taklif qilaman",
                    ["Salom bermasdan yugurib o‘tib ketaman", "Yo‘lini to‘sib turaman", "Orqaga qaytib ketaman"],
                    "Keksalarga ehtirom va ko‘mak ko‘rsatish o‘zbek mahallasining eng go‘zal qadriyatidir.",
                ),
            ],
        },
        {
            "title": "III bob. Go‘zal xulq — inson ko‘rki",
            "description": "Sehrli so‘zlar, telefon va tashqi ko‘rinish odobi, sog‘lom odatlar, dasturxon hamda jamoat joylari madaniyati.",
            "page_range": "42–62-betlar",
            "lessons": [
                {
                    "title": "Sehrli so‘zlar, qalb oynasi va telefon odobi",
                    "summary": "«Rahmat», «Iltimos», «Uzr» so‘zlari hamda telefondan me’yorida va madaniyatli foydalanish.",
                    "book_page": "42–47-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "Tilimizda insonlar ko‘nglini yoritadigan «sehrli so‘zlar» bor: yordam so‘raganda — «Iltimos», yaxshilik uchun — «Katta rahmat», bexosdan xato qilganda — «Kechirasiz» yoki «Uzr», xayrlashganda — «Xayr, salomat bo‘ling» deymiz.",
                        "Insonning yuz ifodasi va ko‘zlari uning qalb oynasidir. Samimiy tabassum va muloyim so‘z har qanday xafagarchilikni aritadi.",
                        "Telefondan foydalanishning ham o‘z qoidasi bor: suhbatni salomdan boshlash, qisqa va aniq gapirish, dars paytida hamda kechki soat 9 dan keyin bezovta qilmaslik va ekranga uzoq tikilib ko‘zni toliqtirmaslik lozim.",
                    ],
                    "key_rules": [
                        "Sehrli so‘zlar: «Assalomu alaykum», «Iltimos», «Rahmat», «Marhamat», «Kechirasiz».",
                        "Telefon suhbati salomlashishdan boshlanadi, jamoat joyida baland ovozda baqirib gaplashilmaydi.",
                        "Telefonda uzoq o‘yin o‘ynash ko‘z nuriga va dars o‘zlashtirishga zarar yetkazadi.",
                    ],
                    "examples": [
                        {"title": "Muloqot namunasi (42-bet)", "text": "— Iltimos, menga chizg‘ichni uzatib yuboring. — Marhamat, oling. — Katta rahmat!"},
                        {"title": "Telefon qoidasi (45-bet)", "text": "Dars vaqtida telefon ovozi o‘chirib qo‘yiladi."},
                    ],
                    "quiz": [
                        q(
                            "Biror narsani so‘raganda va yordam olgandan so‘ng qaysi «sehrli so‘zlar» ishlatiladi?",
                            "«Iltimos» va «Rahmat»",
                            ["«Tez ber» va «Ket»", "«Menga baribir» va «Jim»", "«Hoziroq top» va «Bo‘ldi»"],
                            "42-betdagi «Sehrli so‘zlar» mavzusida «Iltimos», «Rahmat», «Kechirasiz» so‘zlari muomala ko‘rki ekani aytiladi.",
                        ),
                        q(
                            "Telefondan foydalanish odobiga mos keladigan javobni toping.",
                            "Salomlashib, qisqa va muloyim gaplashish hamda darsda telefonni o‘chirib qo‘yish",
                            ["Avtobusda hammadan baland ovozda baqirib gaplashish", "Yarim tunda o‘rtoqlarga qo‘ng‘iroq qilib hazillashish", "Kuniga 6 soat to‘xtovsiz telefon o‘ynash"],
                            "45-betdagi mavzuda telefon odobi va me’yor qoidalari tushuntirilgan.",
                        ),
                        q(
                            "Bexosdan o‘rtog‘ingizning daftarini tushirib yuborsangiz, qanday yo‘l tutasiz?",
                            "«Kechirasiz» deb uzr so‘rab, daftarni ko‘tarib beraman",
                            ["Ko‘rmaganga olib qochib ketaman", "O‘rtog‘imning o‘zini ayblayman", "Kulib turaveraman"],
                            "Xatoni tan olib uzr so‘rash va tuzatish olijanob xulq belgisidir.",
                        ),
                    ],
                },
                {
                    "title": "Tashqi ko‘rinish odobi, yaxshi odatlar va sog‘lom turmush",
                    "summary": "Kiyim ozodaligi, foydali va zararli odatlarni farqlash hamda badantarbiya.",
                    "book_page": "48–57-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "Insonning ozoda kiyimi, taralgan sochi va toza poyabzali uning tartibli ekanini bildiradi. Maktab formasini g‘ijim qilmasdan osib qo‘yish va shaxsiy gigiyenaga amal qilish tashqi ko‘rinish odobidir.",
                        "Ertalab badantarbiya qilish, tishni ikki mahal yuvish, kitob o‘qish va tabiatni asrash — yaxshi odatlardir. Tirnoq tishlash, kech qolib uyg‘onish, yolg‘on gapirish va suvga chiqindi tashlash esa yomon odatlar bo‘lib, ulardan voz kechish zarur.",
                        "Soy va ariq bo‘ylarida dam olganda suvni ifloslantirmaslik hamda tabiat qo‘ynini toza qoldirish «Sog‘ tanda — sog‘lom aql» shioriga eltadi.",
                    ],
                    "key_rules": [
                        "Kiyimning qimmat bo‘lishi emas, balki toza, dazmollangan va yarashiqli bo‘lishi muhimdir.",
                        "Yaxshi odatlar insonni muvaffaqiyatga, yomon odatlar esa kasallik va uyatga yetaklaydi.",
                        "Suv havzalari va soy bo‘ylariga chiqindi tashlash tabiatga ozor berishdir.",
                    ],
                    "examples": [
                        {"title": "Yaxshi odat (51-bet)", "text": "Maktabdan qaytgach kiyimlarni tartibli taxlab, qo‘l-yuzni sovunlab yuvish."},
                        {"title": "Soy bo‘yida (53-bet)", "text": "Tabiat qo‘ynida sayr qilgach, barcha chiqindilarni yig‘ishtirib olib ketamiz."},
                    ],
                    "quiz": [
                        q(
                            "Quyidagilardan qaysi biri YAXSHI odatlar qatoriga kiradi?",
                            "Ertalab badantarbiya qilish, kitob o‘qish va kiyimni ozoda tutish",
                            ["Tirnoq tishlash va darsga kechikish", "Soy suviga plastik idish tashlash", "Yuvilmagan qo‘l bilan ovqat yeyish"],
                            "51–55-betlarda tozalik, badantarbiya va kitobxonlik ijobiy odatlar sifatida ko‘rsatiladi.",
                        ),
                        q(
                            "Tashqi ko‘rinish odobida eng asosiy talab nima?",
                            "Kiyim-bosh, soch va tirnoqlarning toza hamda tartibli bo‘lishi",
                            ["Har kuni eng qimmat kiyim kiyib maqtanish", "Maktabga sport shippagida borish", "Kiyimga bo‘yoq tekizib yurish"],
                            "48-betdagi mavzuda kiyim ozodaligi va kamtarlik inson ko‘rki ekani ta’kidlanadi.",
                        ),
                        q(
                            "«Soy bo‘yida» mavzusida bolalarga qanday ekologik odob uqtiriladi?",
                            "Suvni va qirg‘oqni ifloslantirmaslik, tabiat ne’matlarini asrash",
                            ["Suvga tosh va axlat otib o‘ynash", "Daraxt shoxlarini sindirib gulxan yoqish", "Qush uyalarini buzish"],
                            "53-betda suv — hayot manbai ekani va soy bo‘yini pokiza saqlash zarurligi o‘rgatiladi.",
                        ),
                    ],
                },
                {
                    "title": "Dasturxon va jamoat joylarida o‘zini tutish odobi",
                    "summary": "Ovqatlanish madaniyati, non hurmati, jamoat transporti va halollik sabog‘i.",
                    "book_page": "58–62-betlar",
                    "estimated_minutes": 14,
                    "paragraphs": [
                        "Dasturxon atrofida avval yoshi ulug‘lar taomga qo‘l uzatadilar. Ovqatni shoshilmasdan, og‘izni chapillatmasdan va o‘z oldidan olib yeyish, non ushog‘ini uvol qilmaslik va yakunda «Rahmat» aytib duo qilish milliy odobimizdir.",
                        "Avtobus, metro, teatr, kutubxona va do‘kon kabi ko‘pchilik bo‘ladigan maskanlar jamoat joylari deyiladi. Transportda keksa, nogiron va yosh bolali yo‘lovchilarga joy berish yuksak madaniyat belgisidir.",
                        "Darslik yakunidagi hikoyada halol sotuvchi mehmonning unutib qoldirgan hamyonini mehmonxonalarni aylanib topib, evaziga haq olmasdan qaytarib beradi — halollik va mehmondo‘stlik xalqimizning eng oliy fazilatidir!",
                    ],
                    "key_rules": [
                        "Dasturxonga qo‘lni yuvib o‘tiramiz, og‘izda taom borligida gapirmaymiz va nonni e’zozlaymiz.",
                        "Jamoat transportida kattalarga joy beramiz, kutubxona va teatrda tinchlik saqlaymiz.",
                        "Halollik va omonatga xiyonat qilmaslik inson qadrini yuksaltiradi.",
                    ],
                    "examples": [
                        {"title": "Dasturxon odobi (58–59-betlar)", "text": "Taomdan so‘ng dasturxon yig‘ishtirishda onamizga yordamlashamiz va minnatdorlik bildiramiz."},
                        {"title": "Ibratli voqea (61–62-betlar)", "text": "Halol sotuvchi mehmon unutib qoldirgan hamyonni izlab topib, o‘z egasiga topshirdi."},
                    ],
                    "quiz": [
                        q(
                            "Dasturxon atrofida o‘tirish odobiga TO‘G‘RI keladigan javobni tanlang.",
                            "Qo‘lni yuvib o‘tirish, kattalardan keyin boshlash va nonni uvol qilmaslik",
                            ["Og‘izni to‘ldirib baland ovozda kulish", "Dasturxon ustiga oyoq chiqarish", "Boshqalarning oldidagi taomni tortib olish"],
                            "58–59-betlarda dasturxon atrofida ozodalik, kattalarga hurmat va shukronalik qoidalari berilgan.",
                        ),
                        q(
                            "Avtobus yoki metroga keksa otaxon chiqqanida odobli o‘quvchi nima qiladi?",
                            "O‘rnidan turib, muloyimlik bilan otaxonga joy beradi",
                            ["Derazaga qarab o‘zini uxlaganga soladi", "O‘rindig‘iga sumkasini ham qo‘yib oladi", "Baland ovozda musiqa qo‘yadi"],
                            "60-betdagi «Jamoat joylarida o‘zini tutish» mavzusida kattalarga joy berish muhim odob sifatida o‘rgatiladi.",
                        ),
                        q(
                            "Darslikning 61–62-betlaridagi hikoyada sotuvchi mehmonning unutib qolgan hamyonini topib olgach nima qildi?",
                            "Mehmonxonalarni izlab borib, hamyonni hech qanday ta’masiz egasiga qaytardi",
                            ["Hamyonni o‘ziga olib yashirib qo‘ydi", "Do‘konni yopib qochib ketdi", "Katta mukofot talab qildi"],
                            "Hikoyada sotuvchining halolligi va mehmonga hurmati bolalarga ibrat qilib ko‘rsatilgan.",
                        ),
                    ],
                },
            ],
            "midterm_title": "III bob yuzasidan oraliq nazorat: Go‘zal xulq — inson ko‘rki",
            "midterm_description": "Muomala madaniyati, telefon, sog‘lom odatlar va jamoat odobi bo‘yicha 15 daqiqalik sinov.",
            "midterm_questions": [
                q(
                    "Kutubxona yoki muzeyga borganda qaysi qoidaga amal qilish shart?",
                    "Tinchlik saqlash, yugurmaslik va eksponat/kitoblarga ehtiyotkor bo‘lish",
                    ["Baland ovozda quvlashmachoq o‘ynash", "Kitob varaqlarini yirtib olish", "Muzey buyumlariga qo‘l tekizib buzish"],
                    "Kutubxona va muzey — ma’rifat maskani bo‘lib, u yerda osoyishtalik va tartib saqlanadi.",
                ),
                q(
                    "Insonning ichki tuyg‘u va samimiyatini aks ettiruvchi «qalb oynasi» nima?",
                    "Ochiq chehra, ko‘zlar va samimiy tabassum",
                    ["Qimmatbaho soat", "Yangi velosiped", "Baland devor"],
                    "44-betdagi «Qalb oynasi» mavzusida samimiy yuz va mehrli nigoh inson qalbini aks ettirishi tushuntiriladi.",
                ),
                q(
                    "Ovqatlanish paytida nima uchun gaplashish va kulish tavsiya etilmaydi?",
                    "Taom nafas yo‘liga tiqilib qolishi mumkinligi va odobsizlik bo‘lgani uchun",
                    ["Ovqat tez sovib qolmasligi uchun", "Qoshiq sinib qolmasligi uchun", "Televizor eshitilmay qolishi uchun"],
                    "Og‘izda ovqat bilan gapirish sog‘lik uchun xavfli va dasturxon odobiga ziddir.",
                ),
                q(
                    "Bi birovning tushirib qo‘ygan buyumini topib olgan halol o‘quvchi nima qiladi?",
                    "Egasini topib qaytaradi yoki ustozga topshiradi",
                    ["Hech kimga aytmay sumkasiga solib oladi", "Sindirmasdan axlat qutisiga tashlaydi", "Boshqa bolaga sotib yuboradi"],
                    "Halollik — birovning omonatiga va mulkiga xiyonat qilmaslikdir.",
                ),
            ],
        },
    ],
    "final_title": "1-sinf «Tarbiya» fanidan yakuniy nazorat testi",
    "final_description": "1-sinf «Tarbiya: Baxt va muvaffaqiyat sirlari» darsligining barcha mavzulari bo‘yicha yakuniy sinov.",
    "final_questions": [
        q(
            "Quyidagi qatorlarning qaysi birida faqat «sehrli so‘zlar» jamlangan?",
            "Assalomu alaykum, iltimos, rahmat, marhamat, kechirasiz",
            ["Tez bo‘l, qoch, ber, ket, ol", "Daftar, ruchka, qalam, sumka, kitob", "Qizil, sariq, yashil, ko‘k, oq"],
            "Xushmuomalalikni ifodalovchi so‘zlar muloqotda «sehrli so‘zlar» deb ataladi.",
        ),
        q(
            "Shoshilinch xizmat raqamlari to‘g‘ri moslashtirilgan qatorni toping.",
            "101 — yong‘in xavfsizligi, 102 — ichki ishlar, 103 — tez tibbiy yordam",
            ["101 — taksi, 102 — do‘kon, 103 — bog‘cha", "101 — tez yordam, 102 — gaz, 103 — o‘t o‘chirish", "101 — maktab, 102 — kutubxona, 103 — stadion"],
            "Favqulodda vaziyatlarda 101 (yong‘in), 102 (ichki ishlar), 103 (tez tibbiy yordam), 104 (gaz) raqamlari ishlaydi.",
        ),
        q(
            "Maktab ostonasidan kirib kelgan o‘quvchi birinchi navbatda nima qilishi odobdan?",
            "Ustozlar va tengdoshlariga ochiq chehra bilan salom berishi",
                            ["Zinadan yugurib boshqalarni turtib o‘tishi", "Sinf eshigini tepib ochishi", "Hech kimga qaramasdan joyiga o‘tirib olishi"],
            "Salomlashish — maktab va jamiyatdagi hurmatning boshlanishidir.",
        ),
        q(
            "Tabiat qo‘ynida dam olgandan so‘ng oila a’zolari jo‘nab ketishdan oldin nima qilishlari shart?",
            "Atrofni tozalab, barcha chiqindilarni yig‘ishtirib olib ketishlari",
            ["Plastik idishlarni soyga oqizib yuborishlari", "Daraxt po‘stlog‘ini pichoq bilan o‘yishlari", "Gulxan cho‘g‘ini o‘chirmasdan ketishlari"],
            "Tabiatni ozoda qoldirish va yong‘in xavfining oldini olish madaniyatli inson burchidir.",
        ),
        q(
            "Kechki soat nechadan keyin tanishlarga zaruratsiz telefon qilib bezovta qilish odobdan emas?",
            "Kechki soat 21:00 (9) dan keyin",
            ["Kunduzgi soat 12:00 dan keyin", "Tushdan keyin soat 15:00 da", "Ertalabki soat 10:00 da"],
            "45-betdagi telefon odobiga ko‘ra, kechki dam olish vaqtida zaruratsiz qo‘ng‘iroq qilinmaydi.",
        ),
        q(
            "Non ushog‘ini yerga tushirmaslik va taomni isrof qilmaslik qaysi odob qoidasiga kiradi?",
            "Dasturxon va ne’matlarni e’zozlash odobiga",
            ["Yo‘l harakati qoidasiga", "Telefondan foydalanish qoidasiga", "Sport o‘yinlari qoidasiga"],
            "Non va oziq-ovqatni qadrlash, uvol qilmaslik dasturxon odobining muhim qismidir.",
        ),
        q(
            "«Sog‘ tanda — sog‘lom aql» iborasining ma’nosi nima?",
            "Tanasi sog‘lom, toza va chiniqqan insonning fikri ham tiniq va o‘qishi unumli bo‘ladi",
            ["Sport bilan shug‘ullangan bola kitob o‘qimasa ham bo‘ladi", "Faqat shifokorlar aqlli bo‘ladi", "Kasallikdan keyin dars qilmaslik kerak"],
            "Jismoniy salomatlik, gigiyena va badantarbiya aqliy faoliyatga ham kuch beradi.",
        ),
    ],
}

GRADE_1_SUBJECTS: list[dict[str, Any]] = [
    ALIFBE_SUBJECT,
    MATEMATIKA_SUBJECT,
    ONA_TILI_SUBJECT,
    TARBIYA_SUBJECT,
]
