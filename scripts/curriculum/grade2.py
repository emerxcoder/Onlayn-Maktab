"""
2-sinf uchun faol fanlar o‘quv dasturi, dars bayonlari va nazorat testlari:
1. Matematika (L. O‘rinboyeva va b., 2021, 192 bet)
2. Ona tili (K. Mavlonova va b., 1-qism, 2021, 120 bet)
3. Tabiiy fanlar (K. Suyarov va b., 2021, 120 bet)
"""

from __future__ import annotations

from typing import Any

from scripts.curriculum.helpers import q

GRADE_2_SUBJECTS: list[dict[str, Any]] = [
    # =========================================================================
    # 1. MATEMATIKA (2-SINF)
    # =========================================================================
    {
        "grade_number": 2,
        "name": "Matematika",
        "slug": "2-sinf-matematika",
        "pdf_source": "2-sinf/Matematika 2-sinf.pdf",
        "icon": "calculator",
        "color": "#2563EB",
        "description": (
            "100 ichida xonadan o‘tib qo‘shish va ayirish, geometrik shakllar va perimetr, "
            "ko‘paytirish hamda bo‘lish jadvali, sonli va harfli ifodalar, tenglamalar, "
            "butunning bo‘laklari, vaqt birliklari va jadvallar bilan ishlash kursi."
        ),
        "final_title": "2-sinf «Matematika» fanidan Yakuniy nazorat testi",
        "final_description": (
            "2-sinf Matematika darsligining barcha bo‘limlari (100 ichida hisoblash, perimetr, "
            "ko‘paytirish va bo‘lish, ifodalar, tenglamalar, ulushlar, vaqt va jadvallar) "
            "bo‘yicha 30 daqiqalik yakuniy sinov testi."
        ),
        "final_questions": [
            q(
                "Savatda bir nechta olma bor edi. Bog‘dan yana 72 ta olma uzib solingach, savatdagi olmalar 97 ta bo‘ldi. Avval savatda nechta olma bo‘lgan?",
                "25 ta",
                ["15 ta", "27 ta", "35 ta"],
                "Noma’lum qo‘shiluvchini topish uchun yig‘indidan ma’lum qo‘shiluvchini ayiramiz: 97 − 72 = 25 ta olma.",
            ),
            q(
                "19 sonining raqamlari o‘rnini almashtirsak, hosil bo‘lgan yangi son dastlabki sondan qanchaga ortadi?",
                "72 ga",
                ["62 ga", "70 ga", "81 ga"],
                "19 soni raqamlari o‘rni almashtirilsa, 91 soni hosil bo‘ladi. 91 − 19 = 72 ga ortadi.",
            ),
            q(
                "Bo‘yi 8 cm, eni 6 cm bo‘lgan to‘g‘ri to‘rtburchakning perimetri necha santimetrga teng?",
                "28 cm",
                ["14 cm", "24 cm", "48 cm"],
                "To‘g‘ri to‘rtburchak perimetri barcha tomonlari yig‘indisiga teng: 8 + 6 + 8 + 6 = 28 cm.",
            ),
            q(
                "(67 − 18) ÷ 7 × 3 sonli ifodaning qiymatini toping.",
                "21",
                ["18", "24", "49"],
                "Avval qavs ichi bajariladi: 67 − 18 = 49. Keyin ketma-ket bo‘lish va ko‘paytirish: 49 ÷ 7 = 7 va 7 × 3 = 21.",
            ),
            q(
                "1 detsimetr (1 dm) necha millimetrga teng?",
                "100 mm",
                ["10 mm", "50 mm", "1000 mm"],
                "1 dm = 10 cm, har bir santimetr esa 10 mm bo‘lgani uchun 1 dm = 100 mm bo‘ladi.",
            ),
            q(
                "b ÷ 5 = 6 tenglamada noma’lum bo‘linuvchi b nechaga teng?",
                "30",
                ["11", "25", "35"],
                "Noma’lum bo‘linuvchini topish uchun bo‘linma bo‘luvchiga ko‘paytiriladi: b = 6 × 5 = 30.",
            ),
            q(
                "1 soat-u 25 minut jami necha minutga teng?",
                "85 minut",
                ["65 minut", "75 minut", "125 minut"],
                "1 soat = 60 minut bo‘lgani uchun 60 + 25 = 85 minut bo‘ladi.",
            ),
            q(
                "Sport to‘garagiga jami 44 nafar o‘quvchi qatnashadi. Ulardan 24 nafari o‘g‘il bola bo‘lsa, necha nafar qiz bola qatnashadi?",
                "20 nafar",
                ["18 nafar", "22 nafar", "24 nafar"],
                "Jami o‘quvchilardan o‘g‘il bolalar sonini ayiramiz: 44 − 24 = 20 nafar qiz bola.",
            ),
        ],
        "chapters": [
            # -----------------------------------------------------------------
            # 1-BOB
            # -----------------------------------------------------------------
            {
                "title": "1-bob. 100 ichida qo‘shish va ayirish",
                "description": (
                    "Sonlar nuri, ikki xonali sonlarning o‘nlik va birlik xona tarkibi, "
                    "100 ichida xonadan o‘tib qo‘shish va ayirish usullari hamda amallarni tekshirish."
                ),
                "page_range": "5–51-betlar",
                "midterm_title": "1-bob bo‘yicha Oraliq nazorat testi",
                "midterm_description": (
                    "Sonlar nuri, ikki xonali sonlar tarkibi hamda 100 ichida xonadan o‘tib "
                    "qo‘shish va ayirish mavzulari yuzasidan 15 daqiqalik sinov."
                ),
                "midterm_questions": [
                    q(
                        "63 + 19 yig‘indining qiymatini toping.",
                        "82",
                        ["72", "81", "92"],
                        "63 + 19 = (60 + 10) + (3 + 9) = 70 + 12 = 82.",
                    ),
                    q(
                        "73 − 18 ayirmaning qiymati nechaga teng?",
                        "55",
                        ["45", "56", "65"],
                        "7 o‘nlikdan 1 o‘nlik qarz olsak: 13 − 8 = 5 birlik va 6 − 1 = 5 o‘nlik, natija 55.",
                    ),
                    q(
                        "Iroda «Matematik bellashuv»da 14 ta misol va 8 ta masala yechdi. Ulardan 2 tasida xatoga yo‘l qo‘ygan bo‘lsa, nechta topshiriqni to‘g‘ri bajargan?",
                        "20 ta",
                        ["18 ta", "22 ta", "24 ta"],
                        "Jami yechilgan topshiriqlar: 14 + 8 = 22 ta. To‘g‘ri bajarilgani: 22 − 2 = 20 ta.",
                    ),
                    q(
                        "Eng katta ikki xonali son bilan eng kichik ikki xonali sonning ayirmasi nechaga teng?",
                        "89",
                        ["88", "90", "98"],
                        "Eng katta ikki xonali son 99, eng kichik ikki xonali son 10. Ularning ayirmasi: 99 − 10 = 89.",
                    ),
                    q(
                        "Ikki tulki orasidagi masofa 100 qadam edi. Ular bir-biriga qarab 35 qadamdan yurgach, oralarida necha qadam masofa qoldi?",
                        "30 qadam",
                        ["25 qadam", "35 qadam", "65 qadam"],
                        "Ikkala tulki birgalikda 35 + 35 = 70 qadam yurgan. Qolgan masofa: 100 − 70 = 30 qadam.",
                    ),
                ],
                "lessons": [
                    {
                        "title": "Sonlar nuri va ikki xonali sonlarning xona tarkibi",
                        "summary": "Sonlar nurida tasvirlash, ikki xonali sonlarni o‘nlik va birliklarga ajratish hamda xona qo‘shiluvchilari yig‘indisi.",
                        "book_page": "6–17-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Boshlanish nuqtasiga (0 soniga) ega bo‘lgan va bir xil o‘lchamdagi qadamlar bilan o‘ng tomonga davom etuvchi to‘g‘ri chiziq qismi sonlar nuri deyiladi. Sonlar nurida chapdan o‘ngga harakatlanganda sonlar ortib boradi, o‘ngdan chapga harakatlanganda esa kamayadi. Shu sababli sonlar nurida qo‘shish va ayirish amallarini qadamlab ko‘rsatish juda qulay.",
                            "Yozuvda ikkita raqam bilan ifodalanadigan sonlar ikki xonali sonlar deb ataladi: 10 dan 99 gacha bo‘lgan barcha sonlar ikki xonali sonlardir. Ikki xonali sonda o‘ng tomondagi raqam birliklar xonasini, chap tomondagi raqam esa o‘nliklar xonasini bildiradi. Masalan, 63 sonida 6 ta o‘nlik (60) va 3 ta birlik (3) mavjud.",
                            "Har qanday ikki xonali sonni xona qo‘shiluvchilari yig‘indisi shaklida yozish mumkin: 56 = 50 + 6 yoki 48 = 40 + 8. Sonlarni xonadan o‘tmasdan qo‘shish va ayirishda o‘nliklarga o‘nliklar, birliklarga birliklar qo‘shiladi yoki ayiriladi.",
                        ],
                        "key_rules": [
                            "Sonlar nuri 0 nuqtadan boshlanadi va unda sonlar teng oraliqlar bilan ketma-ket joylashtiriladi.",
                            "10 ta birlik 1 ta o‘nlikni, 10 ta o‘nlik esa 1 ta yuzlikni (100 ni) tashkil etadi.",
                            "Ikki xonali sonni o‘nlik va birlik yig‘indisi ko‘rinishida yozish xona qo‘shiluvchilari yig‘indisi deyiladi (masalan: 78 = 70 + 8).",
                            "0, 2, 4, 6, 8 raqamlari bilan tugaydigan sonlar juft sonlar; 1, 3, 5, 7, 9 bilan tugaydigan sonlar toq sonlardir.",
                        ],
                        "examples": [
                            {
                                "title": "Xona tarkibiga ajratish (16-bet)",
                                "text": "78 = 7 ta o‘nlik + 8 ta birlik = 70 + 8; 30 = 3 ta o‘nlik + 0 ta birlik.",
                            },
                            {
                                "title": "Sonlar nurida hisoblash (15-bet)",
                                "text": "34 + 21 ni topishda 34 ga avval 20 ni qo‘shib 54 ga, so‘ng 1 ni qo‘shib 55 ga boramiz: 34 + 21 = 55.",
                            },
                            {
                                "title": "Darslikdagi masala (13-bet)",
                                "text": "Tikuvchi 54 metr matoning 12 metridan liboslar tikdi. Qolgan mato: 54 − 12 = 42 metr.",
                            },
                        ],
                        "quiz": [
                            q(
                                "78 sonida nechta o‘nlik va nechta birlik bor?",
                                "7 ta o‘nlik va 8 ta birlik",
                                [
                                    "8 ta o‘nlik va 7 ta birlik",
                                    "70 ta o‘nlik va 8 ta birlik",
                                    "7 ta o‘nlik va 80 ta birlik",
                                ],
                                "Ikki xonali sonning chap raqami o‘nlikni, o‘ng raqami birlikni bildiradi: 78 = 7 ta o‘nlik va 8 ta birlik.",
                            ),
                            q(
                                "56 soni xona qo‘shiluvchilari yig‘indisi ko‘rinishida to‘g‘ri yozilgan javobni toping.",
                                "50 + 6",
                                ["5 + 6", "40 + 16", "50 + 60"],
                                "56 soni 5 ta o‘nlik (50) va 6 ta birlikdan (6) iborat, demak xona qo‘shiluvchilari yig‘indisi 50 + 6.",
                            ),
                            q(
                                "Tikuvchi 54 metr matoning 12 metridan liboslar tikdi. Necha metr mato qoldi?",
                                "42 metr",
                                ["32 metr", "44 metr", "66 metr"],
                                "O‘nlikdan o‘nlikni, birlikdan birlikni ayiramiz: 54 − 12 = (50 − 10) + (4 − 2) = 42 metr.",
                            ),
                            q(
                                "Do‘konda 40 ta o‘yinchoq bor edi. Yana 30 ta o‘yinchoq keltirildi va 50 tasi sotildi. Nechta o‘yinchoq qoldi?",
                                "20 ta",
                                ["10 ta", "30 ta", "40 ta"],
                                "Avval jami o‘yinchoqlarni topamiz: 40 + 30 = 70 ta. Sotilgach qolgani: 70 − 50 = 20 ta.",
                            ),
                        ],
                    },
                    {
                        "title": "100 ichida sonlarni xonadan o‘tib qo‘shish usullari",
                        "summary": "Birliklarni o‘nlikka to‘ldirib qo‘shish, ustun shaklida xonadan o‘tib qo‘shish va o‘rin almashtirish xossasi.",
                        "book_page": "17–31-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Ikki sonni qo‘shganda birliklar yig‘indisi 10 yoki undan katta chiqsa, bunday amal xonadan o‘tib qo‘shish deyiladi. Og‘zaki hisoblashda birinchi sonni yaxlit o‘nlikka to‘ldirib olish qulay: masalan, 35 + 8 ifodasida 8 sonini 5 va 3 ga ajratamiz, avval 35 + 5 = 40, so‘ngra 40 + 3 = 43 hosil bo‘ladi.",
                            "Ustun shaklida yozma qo‘shishda birliklar birliklar tagiga, o‘nliklar esa o‘nliklar tagiga yoziladi. Masalan, 48 + 27 ni hisoblashda avval birliklarni qo‘shamiz: 8 + 7 = 15. Birliklar xonasiga 5 ni yozib, 1 ta o‘nlikni o‘nliklar xonasiga ko‘chiramiz: 4 + 2 + 1 = 7 o‘nlik. Natija: 75.",
                            "Qo‘shiluvchilarning o‘rnini almashtirgan bilan yig‘indi o‘zgarmaydi: 3 + 39 ni hisoblashdan ko‘ra 39 + 3 = 42 deb hisoblash ancha oson. Matnli masalalarda «ta ko‘p» yoki «ta ortiq» deyilsa, qo‘shish amali bajariladi.",
                        ],
                        "key_rules": [
                            "Birliklar yig‘indisi 10 ga yetsa, u 1 ta yangi o‘nlik bo‘lib o‘nliklar xonasiga qo‘shiladi.",
                            "Qo‘shishning o‘rin almashtirish xossasi: qo‘shiluvchilar o‘rni almashsa ham yig‘indi o‘zgarmaydi (a + b = b + a).",
                            "Ustun shaklida qo‘shish har doim eng kichik xonadan — birliklar xonasidan boshlanadi.",
                        ],
                        "examples": [
                            {
                                "title": "Ustun shaklida hisoblash (26-bet)",
                                "text": "48 + 27: 8 birlik + 7 birlik = 15 birlik (5 yoziladi, 1 o‘nlik yodda); 4 o‘nlik + 2 o‘nlik + 1 o‘nlik = 7 o‘nlik. Yig‘indi: 75.",
                            },
                            {
                                "title": "Ikki bosqichli masala (29-bet)",
                                "text": "Anvar 1 daqiqada 34 ta so‘z, Nodira undan 18 ta ko‘p so‘z o‘qidi. Nodira: 34 + 18 = 52 ta so‘z; ikkalasi birgalikda: 34 + 52 = 86 ta so‘z o‘qigan.",
                            },
                        ],
                        "quiz": [
                            q(
                                "Qaysi ifodaning qiymati 74 ga teng?",
                                "36 + 38",
                                ["25 + 33", "28 + 48", "31 + 19"],
                                "36 + 38 = (30 + 30) + (6 + 8) = 60 + 14 = 74. Qolganlari: 58, 76 va 50.",
                            ),
                            q(
                                "Do‘konda tushgacha 42 kg, tushdan keyin esa 19 kg shakar sotildi. Bir kunda jami necha kilogramm shakar sotilgan?",
                                "61 kg",
                                ["51 kg", "60 kg", "63 kg"],
                                "2 + 9 = 11 (1 yoziladi, 1 o‘nlik yodda), 4 + 1 + 1 = 6 o‘nlik. Jami: 42 + 19 = 61 kg.",
                            ),
                            q(
                                "Muzeyga 1-sinfdan 27 nafar, 2-sinfdan esa undan 8 nafar ko‘p o‘quvchi bordi. 2-sinfdan necha nafar o‘quvchi muzeyga borgan?",
                                "35 nafar",
                                ["33 nafar", "36 nafar", "62 nafar"],
                                "2-sinf o‘quvchilari soni 1-sinfdan 8 nafar ko‘p: 27 + 8 = 35 nafar.",
                            ),
                            q(
                                "48 + 27 yig‘indini hisoblaganda birliklar xonasiga qaysi raqam yoziladi va o‘nliklar xonasiga nechta o‘nlik ko‘chiriladi?",
                                "5 yozilib, 1 ta o‘nlik ko‘chiriladi",
                                [
                                    "1 yozilib, 5 ta o‘nlik ko‘chiriladi",
                                    "5 yozilib, o‘nlik ko‘chirilmaydi",
                                    "7 yozilib, 1 ta o‘nlik ko‘chiriladi",
                                ],
                                "8 + 7 = 15 bo‘lgani uchun birliklar xonasiga 5 yoziladi va 1 ta o‘nlik o‘nliklar xonasiga ko‘chiriladi (48 + 27 = 75).",
                            ),
                        ],
                    },
                    {
                        "title": "100 ichida xonadan o‘tib ayirish va amallarni tekshirish",
                        "summary": "Yaxlit o‘nliklardan va 100 dan ayirish, o‘nlikdan qarz olib ustun shaklida ayirish hamda natijalarni tekshirish.",
                        "book_page": "32–51-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Yaxlit o‘nlikdan bir xonali yoki ikki xonali sonni ayirishda 1 ta o‘nlikni 10 ta birlikka maydalab olamiz. Masalan, 40 − 15 ni hisoblashda 4 ta o‘nlikdan 1 ta o‘nlikni birliklar xonasiga bersak, 3 ta o‘nlik va 10 ta birlik hosil bo‘ladi: 10 − 5 = 5 birlik, 3 − 1 = 2 o‘nlik, demak 40 − 15 = 25.",
                            "100 sonidan ikki xonali sonni ayirishda ham xuddi shu qoida ishlaydi: 100 = 90 + 10 deb olinadi. Masalan, 100 − 25 ni topishda 90 − 20 = 70 va 10 − 5 = 5, javob 75 chiqadi. Ikki xonali sondan ustun shaklida ayirganda (masalan, 41 − 16) birlik kamlik qilsa (1 < 6), o‘nlikdan 1 o‘nlik qarz olib 11 − 6 = 5 va 3 − 1 = 2 deb hisoblaymiz: javob 25.",
                            "Hisoblashda xato qilmaslik uchun natijani teskari amal bilan tekshiramiz. Qo‘shish amali ayirish bilan tekshiriladi: yig‘indidan qo‘shiluvchilardan biri ayirilsa, ikkinchi qo‘shiluvchi chiqishi shart. Ayirish amali esa qo‘shish bilan tekshiriladi: ayirmaga ayriluvchini qo‘shganda kamayuvchi hosil bo‘lishi kerak.",
                        ],
                        "key_rules": [
                            "Kamayuvchining birligi ayriluvchining birligidan kichik bo‘lsa, o‘nliklar xonasidan 1 ta o‘nlik (10 ta birlik) olib qo‘shiladi.",
                            "100 dan ayirish usuli: 100 sonini 9 ta o‘nlik va 10 ta birlikka ajratib ayiramiz (100 − 35 = 65).",
                            "Qo‘shishni tekshirish: 24 + 32 = 56 bo‘lsa, 56 − 32 = 24 bo‘lishi kerak.",
                            "Ayirishni tekshirish: 56 − 12 = 44 bo‘lsa, 44 + 12 = 56 bo‘lishi kerak.",
                        ],
                        "examples": [
                            {
                                "title": "100 dan ayirishga doir masala (43-bet)",
                                "text": "Ustada 100 ta mix bor edi. Stol yasash uchun 64 ta mix ishlatildi. Stul uchun qolgan mixlar: 100 − 64 = 36 ta.",
                            },
                            {
                                "title": "Ayirishni tekshirish (49-bet)",
                                "text": "76 − 59 = 17. Tekshirish: 17 + 59 = 76. Kamayuvchi hosil bo‘ldi, demak to‘g‘ri hisoblangan.",
                            },
                        ],
                        "quiz": [
                            q(
                                "100 ta mixdan stol yasash uchun 64 tasi sarflandi. Qolgan mixlar stul yasashga ishlatilgan bo‘lsa, stul uchun nechta mix ketgan?",
                                "36 ta",
                                ["26 ta", "34 ta", "46 ta"],
                                "100 − 64 = (90 − 60) + (10 − 4) = 30 + 6 = 36 ta mix.",
                            ),
                            q(
                                "41 − 16 ifodaning qiymatini toping.",
                                "25",
                                ["24", "27", "35"],
                                "4 o‘nlikdan 1 o‘nlik olsak, 11 − 6 = 5 va 3 − 1 = 2 o‘nlik qoladi. Javob: 25.",
                            ),
                            q(
                                "Samolyotda 84 ta o‘rindiq bor. Unga 59 nafar yo‘lovchi chiqqach, nechta bo‘sh o‘rindiq qoldi?",
                                "25 ta",
                                ["23 ta", "35 ta", "37 ta"],
                                "Bo‘sh o‘rindiqlar sonini topish uchun 84 dan 59 ni ayiramiz: 84 − 59 = 25 ta.",
                            ),
                            q(
                                "56 − 12 = 44 ayirish amali to‘g‘ri bajarilganini qo‘shish yordamida qanday tekshiramiz?",
                                "44 + 12 = 56",
                                ["56 + 12 = 68", "56 + 44 = 100", "44 − 12 = 32"],
                                "Ayirishni tekshirish uchun ayirmaga (44) ayriluvchi (12) qo‘shiladi: 44 + 12 = 56 (kamayuvchi chiqdi).",
                            ),
                        ],
                    },
                ],
            },
            # -----------------------------------------------------------------
            # 2-BOB
            # -----------------------------------------------------------------
            {
                "title": "2-bob. Geometrik shakllar va ko‘paytirish amali",
                "description": (
                    "Yassi va fazoviy geometrik shakllar, ko‘pburchak perimetri, bir xil qo‘shiluvchilar "
                    "yig‘indisi sifatida ko‘paytirish amali hamda bir xonali sonlarni ko‘paytirish jadvali."
                ),
                "page_range": "52–87-betlar",
                "midterm_title": "2-bob bo‘yicha Oraliq nazorat testi",
                "midterm_description": (
                    "Geometrik shakllar, perimetr hisoblash va ko‘paytirish jadvali bo‘yicha "
                    "15 daqiqalik oraliq nazorat testi."
                ),
                "midterm_questions": [
                    q(
                        "Tomonlari 6 cm, 8 cm va 10 cm bo‘lgan uchburchakning perimetrini toping.",
                        "24 cm",
                        ["18 cm", "22 cm", "26 cm"],
                        "Uchburchak perimetri uning uchala tomoni uzunliklari yig‘indisiga teng: 6 + 8 + 10 = 24 cm.",
                    ),
                    q(
                        "To‘g‘ri to‘rtburchak shaklidagi gilamning bo‘yi 10 metr, eni 5 metr. Gilamning perimetri necha metr?",
                        "30 metr",
                        ["15 metr", "25 metr", "50 metr"],
                        "Perimetr: 10 + 5 + 10 + 5 = 30 metr.",
                    ),
                    q(
                        "7 × 4 + 12 ifodaning qiymatini hisoblang.",
                        "40",
                        ["36", "42", "84"],
                        "Avval ko‘paytirish bajariladi: 7 × 4 = 28. So‘ngra 28 + 12 = 40.",
                    ),
                    q(
                        "4 ta kemaning har birida 6 nafardan yo‘lovchi va 3 nafardan ekipaj a’zosi bor. Kemalarda jami necha nafar kishi bor?",
                        "36 nafar",
                        ["24 nafar", "27 nafar", "32 nafar"],
                        "Har bir kemada 6 + 3 = 9 nafar kishi bor. 4 ta kemada: 4 × 9 = 36 nafar kishi.",
                    ),
                    q(
                        "Quyonchaning har bir sakrash uzunligi 2 metrga teng. Agar u biror marta ham sakramasa (0 marta sakrasa), turgan joyidan necha metr siljiydi?",
                        "0 metr",
                        ["1 metr", "2 metr", "4 metr"],
                        "Har qanday sonni 0 ga ko‘paytirganda 0 hosil bo‘ladi: 2 × 0 = 0 metr.",
                    ),
                ],
                "lessons": [
                    {
                        "title": "Yassi va fazoviy shakllar. Ko‘pburchak perimetri",
                        "summary": "Kvadrat va to‘g‘ri to‘rtburchak xossalari, ko‘pburchak perimetrini hisoblash hamda kub, shar, silindr va konus.",
                        "book_page": "52–67-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Qog‘oz tekisligiga to‘liq joylashadigan uchburchak, kvadrat, to‘g‘ri to‘rtburchak, beshburchak va doira yassi geometrik shakllardir. To‘g‘ri to‘rtburchakning barcha burchaklari to‘g‘ri bo‘lib, qarama-qarshi tomonlari o‘zaro teng bo‘ladi; uning uzun tomoni bo‘yi, qisqa tomoni eni deyiladi. Kvadrat esa hamma tomonlari o‘zaro teng bo‘lgan to‘g‘ri to‘rtburchakdir.",
                            "Ko‘pburchakning barcha tomonlari uzunliklari yig‘indisi uning perimetri deb ataladi. Masalan, bo‘yi 17 cm va eni 5 cm bo‘lgan to‘g‘ri to‘rtburchakning perimetri 5 cm + 17 cm + 5 cm + 17 cm = 44 cm ga teng. Tomoni 3 cm bo‘lgan kvadratning perimetri esa 3 + 3 + 3 + 3 = 12 cm bo‘ladi.",
                            "Atrofimizdagi buyumlar esa fazoviy geometrik shakllarga o‘xshaydi: koptok — sharga, quti va kubik — kubga, konserva bankasi yoki stakan — silindrga, bayram qalpoqchasi yoki muzqaymoq noni esa konusga misol bo‘ladi.",
                        ],
                        "key_rules": [
                            "Kvadratning barcha 4 ta tomoni o‘zaro teng bo‘ladi.",
                            "To‘g‘ri to‘rtburchakning qarama-qarshi tomonlari (bo‘ylari o‘zaro, enlari o‘zaro) teng bo‘ladi.",
                            "Ko‘pburchakning perimetri uning barcha tomonlari uzunliklari yig‘indisiga teng.",
                            "Kub, shar, silindr va konus — fazoviy geometrik shakllardir.",
                        ],
                        "examples": [
                            {
                                "title": "To‘g‘ri to‘rtburchak perimetri (63-bet)",
                                "text": "To‘g‘ri to‘rtburchakning eni 14 cm, bo‘yi 6 cm bo‘lsa, uning perimetri: 14 + 6 + 14 + 6 = 40 cm.",
                            },
                            {
                                "title": "Hayotiy masala (63-bet)",
                                "text": "Bo‘yi 20 metr, eni 30 metr bo‘lgan yer maydonini o‘rash uchun 20 + 30 + 20 + 30 = 100 metr devor qurish kerak.",
                            },
                        ],
                        "quiz": [
                            q(
                                "Tomoni 5 cm bo‘lgan kvadratning perimetri necha santimetrga teng?",
                                "20 cm",
                                ["10 cm", "15 cm", "25 cm"],
                                "Kvadratning 4 ta tomoni ham 5 cm dan: 5 + 5 + 5 + 5 = 20 cm.",
                            ),
                            q(
                                "To‘g‘ri to‘rtburchakning qarama-qarshi tomonlari haqidagi qaysi fikr to‘g‘ri?",
                                "Qarama-qarshi tomonlari o‘zaro teng bo‘ladi",
                                [
                                    "Faqat uchta tomoni bo‘ladi",
                                    "Barcha tomonlari har xil uzunlikda bo‘ladi",
                                    "Tomonlari va uchlari bo‘lmaydi",
                                ],
                                "To‘g‘ri to‘rtburchakning qarama-qarshi tomonlari (bo‘yi bo‘yiga, eni eniga) o‘zaro tengdir.",
                            ),
                            q(
                                "Bo‘yi 20 metr, eni 30 metr bo‘lgan to‘g‘ri to‘rtburchak shaklidagi maydonni to‘liq o‘rash uchun necha metr devor qurish kerak?",
                                "100 metr",
                                ["50 metr", "80 metr", "90 metr"],
                                "Maydon perimetrini topamiz: 20 + 30 + 20 + 30 = 100 metr.",
                            ),
                            q(
                                "Bayram qalpoqchasi va muzqaymoqning uchli noni qaysi fazoviy geometrik shaklga o‘xshaydi?",
                                "Konus",
                                ["Silindr", "Kub", "Kvadrat"],
                                "Asosi doira va uchi bitta cho‘qqiga torayib boruvchi fazoviy shakl konus deyiladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Ko‘paytirish amali, ma’nosi va xossalari",
                        "summary": "Bir xil qo‘shiluvchilar yig‘indisini ko‘paytma shaklida yozish, ko‘paytirish hadlari va o‘rin almashtirish qonuni.",
                        "book_page": "68–75-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Bir nechta teng (bir xil) guruhlardagi narsalar sonini topishda bir xil qo‘shiluvchilar yig‘indisi hosil bo‘ladi. Masalan, 4 ta likopchaning har birida 5 tadan shirinlik bo‘lsa, jami shirinliklarni 5 + 5 + 5 + 5 = 20 deb topamiz. Bir xil qo‘shiluvchilarni qo‘shishni qisqa qilib ko‘paytirish amali («×» belgisi) bilan yozamiz: 4 × 5 = 20.",
                            "4 × 5 = 20 tengligida 4 — birinchi ko‘paytuvchi (nechta guruh borligini bildiradi), 5 — ikkinchi ko‘paytuvchi (har bir guruhda nechtadan narsa borligini bildiradi), 20 esa ko‘paytma deb ataladi. Bu ifoda «4 bilan 5 ning ko‘paytmasi 20 ga teng» deb o‘qiladi.",
                            "Xuddi qo‘shish amalidagi kabi, ko‘paytirishda ham o‘rin almashtirish xossasi o‘rinli: ko‘paytuvchilarning o‘rnini almashtirgan bilan ko‘paytma o‘zgarmaydi. Masalan, 4 ta 2 talik guruh ham (4 × 2 = 8), 2 ta 4 talik guruh ham (2 × 4 = 8) bir xil 8 natijani beradi.",
                        ],
                        "key_rules": [
                            "Ko‘paytirish — bir xil (teng) qo‘shiluvchilar yig‘indisini qisqa yozish amalidir.",
                            "Ko‘paytirish amalining tarkibiy qismlari: 1-ko‘paytuvchi, 2-ko‘paytuvchi va ko‘paytma.",
                            "Ko‘paytuvchilarning o‘rnini almashtirgan bilan ko‘paytma o‘zgarmaydi (a × b = b × a).",
                        ],
                        "examples": [
                            {
                                "title": "Yig‘indini ko‘paytmaga aylantirish (69–71-betlar)",
                                "text": "3 + 3 + 3 + 3 = 12 yig‘indisida 4 ta 3 talik qatnashgan, uni 4 × 3 = 12 ko‘rinishida yozamiz.",
                            },
                            {
                                "title": "2 soniga ko‘paytirish masalasi (71-bet)",
                                "text": "Oila har kuni 2 tadan non sotib olsa, bir haftada (7 kunda) 7 × 2 = 14 ta non olib kelinadi.",
                            },
                        ],
                        "quiz": [
                            q(
                                "5 + 5 + 5 + 5 = 20 yig‘indisi ko‘paytirish amali bilan qanday yoziladi?",
                                "4 × 5 = 20",
                                ["5 × 5 = 20", "4 + 5 = 20", "5 × 3 = 20"],
                                "5 soni 4 marta qo‘shilgani uchun 4 × 5 = 20 (yoki 5 × 4 = 20) ko‘rinishida yoziladi.",
                            ),
                            q(
                                "4 × 5 = 20 tengligida 20 soni qanday nomlanadi?",
                                "Ko‘paytma",
                                ["Yig‘indi", "Birinchi ko‘paytuvchi", "Ayirma"],
                                "Ko‘paytirish amalining natijasi ko‘paytma deb ataladi.",
                            ),
                            q(
                                "Har kuni 2 tadan non sotib olinsa, bir haftada (7 kunda) jami nechta non olib kelinadi?",
                                "14 ta",
                                ["9 ta", "12 ta", "16 ta"],
                                "Bir haftada 7 kun bor: 7 × 2 = 14 ta non.",
                            ),
                            q(
                                "2 × 9 ko‘paytmaning qiymati nechaga teng?",
                                "18",
                                ["16", "17", "19"],
                                "2 × 9 = 9 × 2 = 9 + 9 = 18.",
                            ),
                        ],
                    },
                    {
                        "title": "Bir xonali sonlarning ko‘paytirish jadvali (0, 1 va 10 bilan ko‘paytirish)",
                        "summary": "3 dan 9 gacha sonlarni ko‘paytirish jadvali, 0, 1 va 10 ga ko‘paytirish qoidalari hamda «marta ko‘p» masalalari.",
                        "book_page": "76–87-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Bir xonali sonlarning ko‘paytirish jadvalini puxta bilish katta hisoblashlarni bir zumda bajarishga yordam beradi. Masalan, 6 × 7 = 42, 7 × 8 = 56, 8 × 9 = 72, 9 × 9 = 81. Agar biror ko‘paytmani unutib qo‘ysangiz, o‘rin almashtirish xossasidan yoki oldingi natijaga bitta ko‘paytuvchini qo‘shish usulidan foydalanishingiz mumkin (masalan, 6 × 8 = 48 bo‘lsa, 6 × 9 = 48 + 6 = 54).",
                            "Ko‘paytirishda uchta juda muhim maxsus qoida bor. Birinchisi: har qanday sonni 1 ga ko‘paytirsak, shu sonning o‘zi hosil bo‘ladi (1 × 8 = 8). Ikkinchisi: har qanday sonni 0 ga ko‘paytirsak, har doim 0 hosil bo‘ladi (9 × 0 = 0). Uchinchisi: bir xonali sonni 10 ga ko‘paytirish uchun shu sonning o‘ng tomoniga bitta 0 raqamini yozish kifoya (4 × 10 = 40).",
                            "Masalalarda «necha marta ko‘p» iborasi kelsa, ko‘paytirish amali bajariladi («nechta ko‘p» deyilsa qo‘shish bajarilishidan farqlang!). Masalan, birinchi savatda 10 ta, ikkinchi savatda undan 2 marta ko‘p olma bo‘lsa, ikkinchi savatda 10 × 2 = 20 ta olma bo‘ladi.",
                        ],
                        "key_rules": [
                            "Har qanday sonni 1 ga ko‘paytirganda shu sonning o‘zi chiqadi: a × 1 = a.",
                            "Har qanday sonni 0 ga ko‘paytirganda natija doimo 0 ga teng bo‘ladi: a × 0 = 0.",
                            "Sonni 10 ga ko‘paytirganda o‘sha shuncha o‘nlik hosil bo‘ladi: 7 × 10 = 70.",
                            "Masalada «marta ko‘p» deyilsa ko‘paytiriladi, «ta ko‘p» deyilsa qo‘shiladi.",
                        ],
                        "examples": [
                            {
                                "title": "Darslikdagi patir non masalasi (87-bet)",
                                "text": "1 kg undan 4 dona patir non yopilsa, 7 kg undan 7 × 4 = 28 dona patir non yopiladi.",
                            },
                            {
                                "title": "«Marta ko‘p» masalasi (86-bet)",
                                "text": "Avtodo‘kon 1-kuni 10 ta, 2-kuni undan 2 marta ko‘p mashina sotuvga jo‘natdi. 2-kuni: 10 × 2 = 20 ta; ikki kunda jami: 10 + 20 = 30 ta mashina.",
                            },
                        ],
                        "quiz": [
                            q(
                                "7 × 8 ko‘paytmaning qiymatini toping.",
                                "56",
                                ["48", "54", "64"],
                                "Ko‘paytirish jadvaliga ko‘ra 7 × 8 = 56.",
                            ),
                            q(
                                "1 kg undan 4 dona patir non yopilsa, 7 kg undan necha dona patir non yopiladi?",
                                "28 dona",
                                ["11 dona", "24 dona", "32 dona"],
                                "Har bir kilogramm undan 4 tadan non chiqqani uchun: 7 × 4 = 28 dona.",
                            ),
                            q(
                                "Avtodo‘kon sotuvga birinchi kuni 10 ta, ikkinchi kuni esa undan 2 marta ko‘p yengil mashina jo‘natdi. Avtodo‘kon ikki kunda jami nechta mashina jo‘natgan?",
                                "30 ta",
                                ["12 ta", "20 ta", "22 ta"],
                                "2-kuni: 10 × 2 = 20 ta mashina. Ikki kunda jami: 10 + 20 = 30 ta mashina.",
                            ),
                            q(
                                "8 × 0 + 9 × 1 ifodaning qiymati nechaga teng?",
                                "9",
                                ["0", "17", "18"],
                                "8 × 0 = 0 va 9 × 1 = 9. Ularning yig‘indisi: 0 + 9 = 9.",
                            ),
                        ],
                    },
                ],
            },
            # -----------------------------------------------------------------
            # 3-BOB
            # -----------------------------------------------------------------
            {
                "title": "3-bob. Sonlarni bo‘lish, ifodalar va tenglamalar",
                "description": (
                    "Sonlarni teng guruhlarga bo‘lish, ko‘paytirish va bo‘lish bog‘liqligi, millimetr va "
                    "katakli shakllar yuzi, qavsli va harfli ifodalar hamda tenglamalar yechish."
                ),
                "page_range": "88–139-betlar",
                "midterm_title": "3-bob bo‘yicha Oraliq nazorat testi",
                "midterm_description": (
                    "Bo‘lish amali, uzunlik birliklari, amallar tartibi, harfli ifodalar va tenglamalar "
                    "yuzasidan 15 daqiqalik oraliq nazorat."
                ),
                "midterm_questions": [
                    q(
                        "O‘rmonchilar 90 ta daraxt ko‘chatini 9 ta qatorga teng miqdorda ekishdi. Har bir qatorga nechtadan ko‘chat ekilgan?",
                        "10 tadan",
                        ["8 tadan", "9 tadan", "11 tadan"],
                        "90 ta ko‘chatni 9 ta teng qatorga bo‘lamiz: 90 ÷ 9 = 10 tadan.",
                    ),
                    q(
                        "32 + 9 × (19 − 16) sonli ifodaning qiymatini hisoblang.",
                        "59",
                        ["50", "68", "123"],
                        "1) Qavs ichi: 19 − 16 = 3; 2) Ko‘paytirish: 9 × 3 = 27; 3) Qo‘shish: 32 + 27 = 59.",
                    ),
                    q(
                        "7 cm 9 mm kesma uzunligini millimetrlarda ifodalang.",
                        "79 mm",
                        ["16 mm", "70 mm", "97 mm"],
                        "1 cm = 10 mm bo‘lgani uchun 7 cm = 70 mm. Demak, 70 mm + 9 mm = 79 mm.",
                    ),
                    q(
                        "Shuhrat bog‘da tushgacha 64 kg, tushdan keyin yana x kg olma terdi. Agar u jami 97 kg olma tergan bo‘lsa (64 + x = 97), tushdan keyin necha kilogramm olma tergan?",
                        "33 kg",
                        ["23 kg", "31 kg", "37 kg"],
                        "x = 97 − 64 = 33 kg.",
                    ),
                    q(
                        "48 ÷ x = 8 tenglamada noma’lum bo‘luvchi x nechaga teng?",
                        "6",
                        ["5", "7", "8"],
                        "Noma’lum bo‘luvchini topish uchun bo‘linuvchini bo‘linmaga bo‘lamiz: x = 48 ÷ 8 = 6.",
                    ),
                ],
                "lessons": [
                    {
                        "title": "Bo‘lish amali va ko‘paytirish jadvali asosida bo‘lish",
                        "summary": "Teng guruhlarga taqsimlash, bo‘linuvchi, bo‘luvchi va bo‘linma, 0 ga bo‘lish taqiqi hamda bo‘lishni tekshirish.",
                        "book_page": "88–111-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Narsalarni teng guruhlarga ajratish yoki teng taqsimlash uchun bo‘lish amali («÷» belgisi) bajariladi. Masalan, 18 ta sabzini 3 tadan qilib ajratsak, 18 − 3 − 3 − 3 − 3 − 3 − 3 = 0, ya’ni 6 ta guruh hosil bo‘ladi: 18 ÷ 3 = 6. Tenglikda 18 — bo‘linuvchi, 3 — bo‘luvchi, 6 esa bo‘linma deb ataladi.",
                            "Bo‘lish amali ko‘paytirishga teskari amaldir: ko‘paytmani ko‘paytuvchilardan biriga bo‘lsak, ikkinchi ko‘paytuvchi kelib chiqadi. Masalan, 4 × 7 = 28 ekanidan 28 ÷ 7 = 4 va 28 ÷ 4 = 7 ekani ma’lum bo‘ladi. Shu bois bo‘lish natijasi ko‘paytirish bilan tekshiriladi.",
                            "Bo‘lishning muhim qoidalarini yodda tuting: har qanday sonni 1 ga bo‘lsak shu sonning o‘zi chiqadi (94 ÷ 1 = 94); noldan farqli sonni o‘ziga bo‘lsak 1 chiqadi (52 ÷ 52 = 1). Eng qat’iy qoida esa — sonni 0 ga bo‘lish mumkin emas!",
                        ],
                        "key_rules": [
                            "Bo‘lish hadlari: bo‘linuvchi ÷ bo‘luvchi = bo‘linma (15 ÷ 3 = 5).",
                            "Sonni 0 ga bo‘lish mumkin emas!",
                            "Har qanday sonni 1 ga bo‘lganda o‘zi chiqadi (a ÷ 1 = a); o‘z-o‘ziga bo‘lganda 1 chiqadi (a ÷ a = 1).",
                            "Masalada «marta kam» deyilsa, bo‘lish amali bajariladi.",
                        ],
                        "examples": [
                            {
                                "title": "Teng taqsimlash masalasi (107-bet)",
                                "text": "Jasur 28 ta quyonni 4 ta katakka teng taqsimladi. Har bir katakda: 28 ÷ 4 = 7 tadan quyon bor.",
                            },
                            {
                                "title": "Bo‘lishni ko‘paytirish bilan tekshirish (111-bet)",
                                "text": "56 kg kartoshka 8 ta qopchaga teng solindi: 56 ÷ 8 = 7 kg. Tekshirish: 7 × 8 = 56 kg.",
                            },
                        ],
                        "quiz": [
                            q(
                                "15 ÷ 3 = 5 tengligida 3 soni qanday nomlanadi?",
                                "Bo‘luvchi",
                                ["Bo‘linuvchi", "Bo‘linma", "Ko‘paytuvchi"],
                                "15 — bo‘linuvchi, 3 — bo‘luvchi, 5 esa bo‘linma deb ataladi.",
                            ),
                            q(
                                "Jasur 28 ta quyonni 4 ta katakka teng taqsimladi. Har bir katakda nechtadan quyon bor?",
                                "7 tadan",
                                ["6 tadan", "8 tadan", "9 tadan"],
                                "28 ÷ 4 = 7, chunki 4 × 7 = 28.",
                            ),
                            q(
                                "56 kg kartoshka 8 ta qopchaga teng qadoqlandi. Har bir qopchaga necha kilogrammdan kartoshka solingan?",
                                "7 kg",
                                ["6 kg", "8 kg", "9 kg"],
                                "56 ÷ 8 = 7 kg (tekshirish: 8 × 7 = 56).",
                            ),
                            q(
                                "Bo‘lish amaliga oid quyidagi qoidalardan qaysi biri to‘g‘ri?",
                                "Sonni 0 ga bo‘lish mumkin emas",
                                [
                                    "Har qanday sonni 0 ga bo‘lganda 0 chiqadi",
                                    "Sonni o‘ziga bo‘lganda 0 chiqadi",
                                    "Sonni 1 ga bo‘lganda 1 chiqadi",
                                ],
                                "Matematikada hech qanday sonni 0 ga bo‘lish mumkin emas.",
                            ),
                        ],
                    },
                    {
                        "title": "Millimetr, katakli shakllar yuzi hamda sonli va harfli ifodalar",
                        "summary": "Millimetr o‘lchov birligi, kataklar sanab yuza topish, qavsli ifodalarda amallar tartibi va harfli ifodalar.",
                        "book_page": "112–127-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Santimetrdan ham kichik narsalar uzunligini aniq o‘lchash uchun millimetr (qisqacha mm) birligidan foydalanamiz. Chizg‘ichdagi 0 va 1 santimetr orasidagi 10 ta eng mayda bo‘linmaning har biri 1 millimetrga teng, ya’ni 1 cm = 10 mm. Shuningdek, 1 dm = 10 cm = 100 mm va 1 m = 10 dm ekanini esda saqlang. Katakli daftarga chizilgan to‘g‘ri to‘rtburchakni tashkil qilgan kataklar soni esa shu shaklning yuzini ifodalaydi.",
                            "Sonlar va amal ishoralaridan tuzilgan yozuv sonli ifoda deyiladi. Bir nechta amal qatnashgan sonli ifodaning qiymatini topishda qat’iy tartibga amal qilinadi: 1) avval qavs ichidagi amallar; 2) so‘ngra chapdan o‘ngga ko‘paytirish va bo‘lish amallari; 3) oxirida chapdan o‘ngga qo‘shish va ayirish amallari bajariladi.",
                            "Tarkibida sonlar va amallar bilan birga lotin harflari — a («a»), b («be»), x («iks»), y («igrek») qatnashgan ifodalar harfli ifodalar deb ataladi. Masalan, «x va 5 ning yig‘indisi» x + 5 ko‘rinishida, «y va 5 ning bo‘linmasi» esa y ÷ 5 ko‘rinishida yoziladi.",
                        ],
                        "key_rules": [
                            "Uzunlik birliklari bog‘lanishi: 1 cm = 10 mm, 1 dm = 10 cm = 100 mm, 1 m = 10 dm.",
                            "Katakli daftardagi to‘g‘ri to‘rtburchak yuzi uning ichidagi kataklar soniga teng (masalan, 3 qator va 4 ustun bo‘lsa: 3 × 4 = 12 katak).",
                            "Amallarni bajarish tartibi: 1) ( ) qavs ichi; 2) × va ÷; 3) + va −.",
                            "Harflar, sonlar va amal belgilaridan tuzilgan yozuv harfli ifoda deyiladi (a + 7, 10 − y, x × 4).",
                        ],
                        "examples": [
                            {
                                "title": "Amallar tartibi (121-bet)",
                                "text": "6 ÷ 2 + 7 × 5 ifodada: 1) 6 ÷ 2 = 3; 2) 7 × 5 = 35; 3) 3 + 35 = 38.",
                            },
                            {
                                "title": "Qavsli ifoda (120-bet)",
                                "text": "82 − (46 − 14) ifodada avval qavs ichi hisoblanadi: 46 − 14 = 32, so‘ngra 82 − 32 = 50.",
                            },
                        ],
                        "quiz": [
                            q(
                                "4 cm 5 mm necha millimetrga teng?",
                                "45 mm",
                                ["9 mm", "40 mm", "54 mm"],
                                "4 cm = 40 mm bo‘lgani uchun 40 mm + 5 mm = 45 mm.",
                            ),
                            q(
                                "Katakli daftarga bo‘yi 4 katak, eni 3 katak bo‘lgan to‘g‘ri to‘rtburchak chizildi. Uning yuzi nechta katakka teng?",
                                "12 ta katak",
                                ["7 ta katak", "14 ta katak", "16 ta katak"],
                                "3 qatorning har birida 4 tadan katak joylashgan: 3 × 4 = 12 ta katak.",
                            ),
                            q(
                                "6 ÷ 2 + 7 × 5 ifodaning qiymatini toping.",
                                "38",
                                ["32", "42", "50"],
                                "Avval bo‘lish va ko‘paytirish bajariladi: 6 ÷ 2 = 3 va 7 × 5 = 35. So‘ngra qo‘shamiz: 3 + 35 = 38.",
                            ),
                            q(
                                "«10 va y ning ayirmasi» harfli ifoda ko‘rinishida qanday yoziladi?",
                                "10 − y",
                                ["y − 10", "10 + y", "10 ÷ y"],
                                "10 kamayuvchi, y ayriluvchi bo‘lgani uchun ifoda 10 − y shaklida yoziladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Amal tarkibiy qismlari orasidagi bog‘lanish va tenglamalar",
                        "summary": "Tenglama tushunchasi hamda qo‘shish, ayirish, ko‘paytirish va bo‘lish qatnashgan tenglamalarni yechish qoidalari.",
                        "book_page": "128–139-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Ikki pallali tarozi muvozanatda turganda uning chap va o‘ng pallalaridagi yuklar teng bo‘ladi. Agar bir pallada noma’lum x kg quti va 3 kg tosh, ikkinchi pallada 5 kg tosh bo‘lsa, x + 3 = 5 tengligi hosil bo‘ladi. Harf bilan belgilangan noma’lum son qatnashgan tenglik tenglama deb ataladi. Tenglamani yechish — tenglikni to‘g‘ri qiladigan ana shu noma’lum sonni topish demakdir.",
                            "Qo‘shish va ayirishga doir tenglamalarni yechish qoidalari: noma’lum qo‘shiluvchini topish uchun yig‘indidan ma’lum qo‘shiluvchi ayiriladi (x + 9 = 14 bo‘lsa, x = 14 − 9 = 5). Noma’lum kamayuvchini topish uchun ayirmaga ayriluvchi qo‘shiladi (x − 17 = 34 bo‘lsa, x = 34 + 17 = 51). Noma’lum ayriluvchini topish uchun esa kamayuvchidan ayirma ayiriladi (35 − x = 30 bo‘lsa, x = 35 − 30 = 5).",
                            "Ko‘paytirish va bo‘lishga doir tenglamalarda ham hadlar bog‘lanishidan foydalanamiz: noma’lum ko‘paytuvchini topish uchun ko‘paytmani ma’lum ko‘paytuvchiga bo‘lamiz (9 × y = 72 bo‘lsa, y = 72 ÷ 9 = 8). Noma’lum bo‘linuvchini topish uchun bo‘linmani bo‘luvchiga ko‘paytiramiz (x ÷ 3 = 6 bo‘lsa, x = 6 × 3 = 18), noma’lum bo‘luvchini topish uchun esa bo‘linuvchini bo‘linmaga bo‘lamiz (18 ÷ x = 6 bo‘lsa, x = 18 ÷ 6 = 3).",
                        ],
                        "key_rules": [
                            "Tenglama — noma’lum son qatnashgan tenglikdir; tenglamani yechish noma’lumni topishdir.",
                            "Noma’lum qo‘shiluvchi = yig‘indi − ma’lum qo‘shiluvchi.",
                            "Noma’lum kamayuvchi = ayirma + ayriluvchi; noma’lum ayriluvchi = kamayuvchi − ayirma.",
                            "Noma’lum ko‘paytuvchi = ko‘paytma ÷ ma’lum ko‘paytuvchi; noma’lum bo‘linuvchi = bo‘linma × bo‘luvchi; noma’lum bo‘luvchi = bo‘linuvchi ÷ bo‘linma.",
                        ],
                        "examples": [
                            {
                                "title": "Ayirishga doir tenglama (135-bet)",
                                "text": "x − 29 = 15 tenglamada x kamayuvchi. Uni topish uchun: x = 15 + 29, x = 44. Tekshirish: 44 − 29 = 15.",
                            },
                            {
                                "title": "Ko‘paytirishga doir tenglama (136-bet)",
                                "text": "7 × a = 56 tenglamada a noma’lum ko‘paytuvchi. a = 56 ÷ 7, a = 8. Tekshirish: 7 × 8 = 56.",
                            },
                        ],
                        "quiz": [
                            q(
                                "x − 17 = 34 tenglamada noma’lum x nechaga teng?",
                                "51",
                                ["17", "41", "52"],
                                "Noma’lum kamayuvchini topish uchun ayirmaga ayriluvchini qo‘shamiz: x = 34 + 17 = 51.",
                            ),
                            q(
                                "9 × y = 72 tenglamaning yechimini toping.",
                                "8",
                                ["6", "7", "9"],
                                "Noma’lum ko‘paytuvchini topish uchun ko‘paytma ma’lum ko‘paytuvchiga bo‘linadi: y = 72 ÷ 9 = 8.",
                            ),
                            q(
                                "x ÷ 3 = 6 tenglamada noma’lum x nechaga teng?",
                                "18",
                                ["2", "9", "15"],
                                "Noma’lum bo‘linuvchini topish uchun bo‘linma bo‘luvchiga ko‘paytiriladi: x = 6 × 3 = 18.",
                            ),
                            q(
                                "Fermerda 65 ta qoramol bor edi. U x ta qoramolni korxonaga topshirgach, 37 ta qoramol qoldi (65 − x = 37). x nechaga teng?",
                                "28",
                                ["22", "27", "38"],
                                "Noma’lum ayriluvchini topish uchun kamayuvchidan ayirmani ayiramiz: x = 65 − 37 = 28.",
                            ),
                        ],
                    },
                ],
            },
            # -----------------------------------------------------------------
            # 4-BOB
            # -----------------------------------------------------------------
            {
                "title": "4-bob. Butunning bo‘laklari, vaqt va ma’lumotlar bilan ishlash",
                "description": (
                    "Aylana va doira, sirkul, radius va diametr, butunning yarmi, uchdan biri va choragi, "
                    "soat hamda vaqt birliklari, jadvallar va koordinata yordamida joylashuvni aniqlash."
                ),
                "page_range": "140–190-betlar",
                "midterm_title": "4-bob bo‘yicha Oraliq nazorat testi",
                "midterm_description": (
                    "Aylana elementlari, butunning teng bo‘laklari, vaqt birliklari, jadvallar va "
                    "koordinata mavzulari bo‘yicha 15 daqiqalik oraliq sinov."
                ),
                "midterm_questions": [
                    q(
                        "Aylananing diametri 12 cm bo‘lsa, uning radiusi necha santimetrga teng?",
                        "6 cm",
                        ["4 cm", "8 cm", "24 cm"],
                        "Diametr ikkita radiusga teng bo‘lgani uchun radius diametrning yarmiga teng: 12 ÷ 2 = 6 cm.",
                    ),
                    q(
                        "Malika maktabga ertalab soat 7:30 da yetib keldi va soat 12:45 da uyga jo‘nab ketdi. U maktabda qancha vaqt bo‘lgan?",
                        "5 soat-u 15 minut",
                        ["4 soat-u 45 minut", "5 soat-u 30 minut", "6 soat-u 15 minut"],
                        "7:30 dan 12:30 gacha 5 soat, 12:30 dan 12:45 gacha yana 15 minut — jami 5 soat-u 15 minut.",
                    ),
                    q(
                        "Poyezd yo‘lga 2 soat-u 10 minut vaqt sarflab, soat 8:50 da Samarqandga yetib keldi. Poyezd Toshkentdan soat nechada yo‘lga chiqqan?",
                        "6:40 da",
                        ["6:30 da", "6:50 da", "7:40 da"],
                        "8 soat 50 minutdan 2 soat 10 minutni ayiramiz: 8 − 2 = 6 soat, 50 − 10 = 40 minut, ya’ni 6:40 da.",
                    ),
                    q(
                        "Maktabga 29 ta parta olib kelish kerak. Yuk mashinasiga bir safarda ko‘pi bilan 8 ta parta yuklash mumkin. Mashina kamida necha marta borib kelishi zarur?",
                        "4 marta",
                        ["3 marta", "5 marta", "6 marta"],
                        "3 marta qatnasa 8 × 3 = 24 ta parta keladi va yana 5 ta parta qolib ketadi. Shu sababli 4-marta ham borishi shart.",
                    ),
                    q(
                        "Kesma 3 ta teng bo‘lakka bo‘lingan. Agar har bir bo‘lakning uzunligi 23 cm bo‘lsa, butun kesmaning uzunligi necha santimetr?",
                        "69 cm",
                        ["46 cm", "63 cm", "79 cm"],
                        "Uchta teng bo‘lak yig‘indisi: 23 + 23 + 23 = 69 cm.",
                    ),
                ],
                "lessons": [
                    {
                        "title": "Aylana, doira va butunning teng bo‘laklari",
                        "summary": "Sirkul bilan aylana chizish, markaz, radius va diametr, butunning yarmi, uchdan biri hamda choragi.",
                        "book_page": "140–154-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Uzuk yoki gardish aylanaga, tanga va likopcha yuzasi esa doiraga o‘xshaydi: aylana doiraning chegarasidir. Daftarga tekis va aniq aylana chizish uchun sirkul deb ataluvchi maxsus asbob ishlatiladi (sirkulning ignali oyog‘i bilan ehtiyotkor ishlash, do‘stiga ignali tomoni bilan uzatmaslik zarur!). Sirkul ignasi qo‘yilgan nuqta aylana markazi deyiladi.",
                            "Aylana markazini aylana ustidagi ixtiyoriy nuqta bilan tutashtiruvchi kesma radius deyiladi; bir aylananing barcha radiuslari o‘zaro teng bo‘ladi. Aylana markazidan o‘tib, uning ikki nuqtasini tutashtiruvchi kesma esa diametr deb ataladi. Diametr ikkita radiusdan iborat, ya’ni radiusdan 2 marta uzun bo‘ladi (masalan, radius 4 cm bo‘lsa, diametr 8 cm).",
                            "Bir butun narsani (masalan, non, pitsa yoki doirani) 2 ta teng qismga bo‘lsak, har bir qism butunning yarmi (ikkidan biri) deyiladi. Butunni 3 ta teng qismga bo‘lsak, har bir bo‘lak uchdan biri; 4 ta teng qismga bo‘lsak, har bir bo‘lak butunning choragi (to‘rtdan biri) deb ataladi. Bo‘laklar faqat o‘zaro teng bo‘lgandagina ulush hisoblanadi.",
                        ],
                        "key_rules": [
                            "Sirkul — aylana chizish uchun mo‘ljallangan asbob; sirkul oyoqlari kengaytirilsa, kattaroq aylana chiziladi.",
                            "Radius — aylana markazini aylana nuqtasi bilan tutashtiruvchi kesma; diametr — markaz orqali o‘tuvchi kesma (diametr = 2 × radius).",
                            "Butunni 2 ta teng qismga bo‘lish — yarmi (ikkidan biri), 3 ta teng qismga bo‘lish — uchdan biri, 4 ta teng qismga bo‘lish — choragi (to‘rtdan biri).",
                        ],
                        "examples": [
                            {
                                "title": "Sirkul bilan amaliy ish (143-bet)",
                                "text": "Sirkul oyoqlari orasini 3 cm qilib aylana chizsak, uning har bir radiusi 3 cm ga, diametri esa 3 + 3 = 6 cm ga teng bo‘ladi.",
                            },
                            {
                                "title": "Pitsa bo‘laklari masalasi (151-bet)",
                                "text": "Zafar, Diyor va Madina teng bo‘laklarga bo‘lingan pitsadan bittadan yeyishdi va 1 ta bo‘lak ortib qoldi. Pitsa 4 ta teng bo‘lakka bo‘lingan, ortib qolgan bo‘lak — pitsaning choragi (to‘rtdan biri).",
                            },
                        ],
                        "quiz": [
                            q(
                                "Daftarga aylana chizish uchun qaysi o‘quv asbobidan foydalaniladi?",
                                "Sirkul",
                                ["Tarozi", "Termometr", " Sekundomer"],
                                "Sirkul — aylana va yoylarni aniq chizish uchun mo‘ljallangan chizma asbobidir.",
                            ),
                            q(
                                "Aylananing radiusi 4 cm bo‘lsa, uning diametri necha santimetrga teng?",
                                "8 cm",
                                ["2 cm", "4 cm", "12 cm"],
                                "Diametr radiusdan 2 marta uzun bo‘ladi: 4 × 2 = 8 cm.",
                            ),
                            q(
                                "Butun pishiriq 4 ta teng bo‘lakka bo‘lindi. Har bir bo‘lak pishiriqning qanday qismi deyiladi?",
                                "Choragi (to‘rtdan biri)",
                                ["Yarmi (ikkidan biri)", "Uchdan biri", "Ikki barobari"],
                                "Butunning 4 ta teng bo‘lagidan har biri uning choragi yoki to‘rtdan biri deb ataladi.",
                            ),
                            q(
                                "Hasan va Husan teng bo‘laklarga bo‘lingan pitsadan bittadan bo‘lak yeyishdi va yana bitta teng bo‘lak ortib qoldi. Har bir bola pitsaning qanday qismini yegan?",
                                "Uchdan birini",
                                ["Yarmini", "Choragini", "Butunini"],
                                "2 ta yeyilgan va 1 ta ortib qolgan bo‘lak jami 3 ta teng bo‘lakni tashkil etadi, demak har bir bo‘lak — uchdan bir qism.",
                            ),
                        ],
                    },
                    {
                        "title": "Vaqt va vaqt o‘lchov birliklari. Soat",
                        "summary": "Sutka, soat va minut birliklari, strelkali hamda elektron soatlar bo‘yicha vaqtni o‘qish va hisoblash.",
                        "book_page": "155–161-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Vaqt hodisalarning qancha davom etishini ifodalaydi, soat esa vaqtni o‘lchovchi asbobdir. Oddiy (strelkali) soatda kichik mil soatlarni, katta mil esa minutlarni ko‘rsatadi. Soat yuzasida 60 ta mayda chiziqcha bo‘lib, ikkita yonma-yon chiziqcha orasi 1 minutni, ikkita ketma-ket son (masalan, 12 dan 1 gacha) orasi esa 5 minutni bildiradi.",
                            "Minut mili siferblatni to‘liq bir marta aylanib chiqquncha 60 minut, ya’ni 1 soat vaqt o‘tadi. Minut mili yarim aylanib 6 soniga kelganda 30 minut (yarim soat) o‘tadi: agar soat mili 7 va 8 orasida, minut mili 6 da tursa, vaqt 7:30 («soat yetti yarim») bo‘ladi. Kun va tun birgalikda 1 sutkani tashkil etadi va 1 sutka = 24 soatga teng.",
                            "Elektron soatlarda nuqtalardan chapda soat, o‘ngda minut yoziladi: masalan, 1:07 — «birdan 7 minut o‘tdi», 12:45 — «o‘n ikkidan 45 minut o‘tdi» yoki «15 ta kam bir». Kun tartibini soatga qarab to‘g‘ri rejalashtirish o‘quvchining darsga va dam olishga o‘z vaqtida ulgurishini ta’minlaydi.",
                        ],
                        "key_rules": [
                            "1 sutka = 24 soat; 1 soat = 60 minut; yarim soat = 30 minut.",
                            "Soatning kichik mili soatni, katta (uzun) mili minutlarni ko‘rsatadi.",
                            "Minut mili 12 ni ko‘rsatsa, to‘liq soat bo‘ladi; 6 ni ko‘rsatsa, yarim soat (30 minut) o‘tgan bo‘ladi.",
                        ],
                        "examples": [
                            {
                                "title": "Avtobus harakati masalasi (159-bet)",
                                "text": "Avtobus soat 6:30 da shaharga jo‘nadi va yo‘lga 1 soat sarfladi. U manzilga soat 7:30 da yetib boradi.",
                            },
                            {
                                "title": "Film davomiyligi masalasi (158-bet)",
                                "text": "Film soat 8:30 da boshlanib, 3 soat-u 15 minut davom etsa, u soat 11:45 da tugaydi (8 + 3 = 11 soat, 30 + 15 = 45 minut).",
                            },
                        ],
                        "quiz": [
                            q(
                                "Soatning katta (uzun) mili nimani ko‘rsatadi?",
                                "Minutlarni",
                                ["Soatlarni", "Hafta kunlarini", "Yil oylarini"],
                                "Soatning kichik mili soatni, katta (uzun) mili esa minutlarni ko‘rsatadi.",
                            ),
                            q(
                                "Bir sutka necha soatga, bir soat esa necha minutga teng?",
                                "1 sutka = 24 soat, 1 soat = 60 minut",
                                [
                                    "1 sutka = 12 soat, 1 soat = 60 minut",
                                    "1 sutka = 24 soat, 1 soat = 100 minut",
                                    "1 sutka = 30 soat, 1 soat = 30 minut",
                                ],
                                "Vaqt o‘lchov birliklariga ko‘ra 1 sutka 24 soatdan, 1 soat esa 60 minutdan iborat.",
                            ),
                            q(
                                "Agar minut mili 6 sonini, soat mili esa 7 va 8 sonlari orasini ko‘rsatib turgan bo‘lsa, soat necha bo‘lgan?",
                                "7:30 (yetti yarim)",
                                ["6:07", "7:06", "8:30 (sakkiz yarim)"],
                                "Minut mili 6 sonida turganda 6 × 5 = 30 minutni ko‘rsatadi, demak soat 7:30 (yetti yarim).",
                            ),
                            q(
                                "Film namoyishi soat 8:30 da boshlandi va 3 soat-u 15 minut davom etdi. Film soat nechada tugaydi?",
                                "11:45 da",
                                ["10:45 da", "11:15 da", "11:30 da"],
                                "8 soat + 3 soat = 11 soat; 30 minut + 15 minut = 45 minut. Demak, film 11:45 da tugaydi.",
                            ),
                        ],
                    },
                    {
                        "title": "Jadvallar, koordinata va mantiqiy topshiriqlar",
                        "summary": "Qator va ustunlardan tuzilgan jadvallarni o‘qish, shaxmat taxtasi va chiptalarda koordinata hamda mantiqiy masalalar.",
                        "book_page": "162–190-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Ko‘p sonli ma’lumotlarni tartibli saqlash, tez solishtirish va tahlil qilish uchun jadvallardan foydalanamiz. Har bir jadval gorizontal qatorlar, vertikal ustunlar va ularning kesishmasidagi kataklardan tuziladi. Masalan, ob-havo jadvalidan qaysi kuni yomg‘ir yog‘ganini, sinflar jadvalidan esa jami nechta o‘quvchi darsga qatnashganini bir qarashda topish mumkin.",
                            "Ajoyib jadval namunalaridan biri bu — shaxmat taxtasidir. Shaxmat taxtasi 64 ta oq va qora katakdan iborat bo‘lib, o‘yinda 32 ta dona qatnashadi. Unda ustunlar a, b, c, d, e, f, g, h harflari bilan, qatorlar esa 1 dan 8 gacha sonlar bilan belgilanadi: harf va son birgalikda katak manzilini — koordinatasini bildiradi (masalan, e4 yoki c4 katagi).",
                            "Kundalik hayotda kino, teatr va konsert zallarida o‘z o‘rindig‘imizni topishda ham koordinatadan foydalanamiz. Chiptada «34-qator, 54-joy» deb yozilgan bo‘lsa, dastlab 34-qatorni, so‘ngra shu qatordagi 54-o‘rindiqni topamiz. Darslik yakunidagi mantiqiy masalalarda esa shoshilmay mulohaza yuritish muhim: masalan, 5 metrlik yog‘ochni 1 metrlik bo‘laklarga ajratish uchun 5 marta emas, balki 4 joyidan arralash kifoya!",
                        ],
                        "key_rules": [
                            "Jadval qatorlar (gorizontal) va ustunlardan (vertikal) tashkil topadi.",
                            "Shaxmat taxtasida 64 ta katak (8 ta harfli ustun va 8 ta raqamli qator) bo‘ladi; katak manzili e4, d5 kabi yoziladi.",
                            "Teatr va konsert chiptalarida joylashuvni aniqlash uchun avval qator tartib raqami, keyin o‘rindiq (joy) raqami topiladi.",
                            "Yog‘och yoki lentani n ta bo‘lakka ajratish uchun n − 1 ta joyidan kesiladi.",
                        ],
                        "examples": [
                            {
                                "title": "Sinflar jadvali masalasi (165-bet)",
                                "text": "2-«A» sinfda 34, 2-«B» sinfda 31, 2-«D» sinfda 35 nafar o‘quvchi bo‘lsa, uchala sinfda jami: 34 + 31 + 35 = 100 nafar o‘quvchi o‘qiydi.",
                            },
                            {
                                "title": "Mantiqiy topshiriq (186-bet)",
                                "text": "Uzunligi 5 metr bo‘lgan yog‘ochni 1 metrlik bo‘laklarga ajratish uchun uni 4 joyidan arralash kerak (4 marta arralanganda 5 ta bo‘lak hosil bo‘ladi).",
                            },
                        ],
                        "quiz": [
                            q(
                                "Shaxmat taxtasi jami nechta oq va qora katakdan iborat?",
                                "64 ta",
                                ["32 ta", "48 ta", "100 ta"],
                                "Shaxmat taxtasida 8 ta qator va 8 ta ustun bor: 8 × 8 = 64 ta katak.",
                            ),
                            q(
                                "Teatr chiptasida «15-qator, 8-joy» deb yozilgan bo‘lsa, o‘rindiqni qanday tartibda topamiz?",
                                "Avval 15-qatorni, so‘ngra shu qatordagi 8-o‘rindiqni topamiz",
                                [
                                    "Avval 8-qatorni, so‘ngra 15-o‘rindiqni topamiz",
                                    "15 va 8 ni qo‘shib, 23-o‘rindiqqa o‘tiramiz",
                                    "Istalgan qatordagi 8-o‘rindiqqa o‘tiramiz",
                                ],
                                "Koordinata qoidasiga ko‘ra, dastlab qator tartib raqami (15-qator), keyin undagi o‘rindiq raqami (8-joy) topiladi.",
                            ),
                            q(
                                "Jadvalga ko‘ra 2-«A» sinfda 34 nafar, 2-«B» sinfda 31 nafar va 2-«D» sinfda 35 nafar o‘quvchi bor. Uchala sinfda jami necha nafar o‘quvchi o‘qiydi?",
                                "100 nafar",
                                ["90 nafar", "98 nafar", "105 nafar"],
                                "34 + 31 + 35 = 65 + 35 = 100 nafar o‘quvchi.",
                            ),
                            q(
                                "Uzunligi 5 metr bo‘lgan yog‘ochni har biri 1 metrlik bo‘laklarga ajratish uchun uning necha joyidan arralash kerak?",
                                "4 joyidan",
                                ["3 joyidan", "5 joyidan", "6 joyidan"],
                                "Har bir arralash bitta bo‘lak ajratadi, oxirgi 4-arralashda birdaniga 4- va 5-bo‘laklar hosil bo‘ladi.",
                            ),
                        ],
                    },
                ],
            },
        ],
    },
    # =========================================================================
    # 2. ONA TILI (2-SINF)
    # =========================================================================
    {
        "grade_number": 2,
        "name": "Ona tili",
        "slug": "2-sinf-ona-tili",
        "pdf_source": "2-sinf/Ona tili va o'qish savodxonligi 2-sinf_1-qism.pdf",
        "icon": "pen-tool",
        "color": "#4F46E5",
        "description": (
            "Unli va undosh tovushlar, bo‘g‘in ko‘chirish, bosh harflar imlosi, gap turlari va "
            "tinish belgilari, so‘z yasovchi qo‘shimchalar, shaxs-narsa, belgi va harakat "
            "bildiruvchi so‘zlar hamda o‘qish savodxonligi va lug‘at boyligini oshirish kursi."
        ),
        "final_title": "2-sinf «Ona tili» fanidan Yakuniy nazorat testi",
        "final_description": (
            "2-sinf Ona tili va o‘qish savodxonligi (1-qism) darsligidagi imlo, grammatika, "
            "tinish belgilari, matn tahlili va lug‘at boyligi yuzasidan 30 daqiqalik yakuniy sinov."
        ),
        "final_questions": [
            q(
                "Qaysi qatordagi barcha so‘zlar satrdan satrga bo‘g‘in ko‘chirish qoidasiga muvofiq to‘g‘ri bo‘lingan?",
                "mak-tab, sinf-dosh, O‘z-be-kis-ton",
                [
                    "o-ila, a-ka, u-ka",
                    "to-‘g‘ri, ko‘-ngil, sh-ahar",
                    "ma-’no, ta’l-im, o‘-quvchi",
                ],
                "Bir harfdan iborat bo‘g‘in satrda yolg‘iz qoldirilmaydi hamda ko‘chirilmaydi; o‘, g‘, sh, ch birikmalari ajratilmaydi.",
            ),
            q(
                "Darslik qoidasiga ko‘ra, yulduz va sayyoralarga atab qo‘yilgan nomlar qanday yoziladi?",
                "Bosh harf bilan yoziladi (masalan: Quyosh, Oy, Mars)",
                [
                    "Kichik harf bilan yoziladi (masalan: quyosh, oy, mars)",
                    "Faqat qo‘shtirnoq ichida kichik harf bilan yoziladi",
                    "Faqat gap boshida kelsagina bosh harf bilan yoziladi",
                ],
                "Osmon jismlari, yulduz va sayyoralarning atoqli nomlari (Quyosh, Oy, Yer, Mars) doimo bosh harf bilan yoziladi.",
            ),
            q(
                "«O‘rmonda qo‘rqmas sher yashar edi» gapidagi «qo‘rqmas» so‘zi qaysi so‘roqqa javob bo‘ladi va nimani bildiradi?",
                "Qanday? — shaxs yoki narsaning belgisini bildiradi",
                [
                    "Kim? — shaxsni bildiradi",
                    "Nima? — narsaning nomini bildiradi",
                    "Nima qildi? — harakatni bildiradi",
                ],
                "«Qo‘rqmas» so‘zi sherning belgi-xususiyatini bildirib, «qanday?» so‘rog‘iga javob bo‘ladi.",
            ),
            q(
                "Darslikdagi lug‘atga ko‘ra, «bir asr» necha yilga teng vaqt o‘lchovidir?",
                "100 yilga",
                ["10 yilga", "50 yilga", "1000 yilga"],
                "Asr — 100 yilga teng bo‘lgan vaqt o‘lchov birligidir («asir» esa tutqunlikka tushgan odam).",
            ),
            q(
                "Sanash ohangi bilan o‘qiladigan quyidagi gaplarning qaysi birida vergul to‘g‘ri qo‘yilgan?",
                "Nodira choynak, piyola, qoshiq va likopchalarni yuvdi.",
                [
                    "Nodira, choynak piyola qoshiq va likopchalarni yuvdi.",
                    "Nodira choynak, piyola, qoshiq, va, likopchalarni yuvdi.",
                    "Nodira choynak piyola, qoshiq va likopchalarni, yuvdi.",
                ],
                "Sanash ohangi bilan aytilgan uyushiq so‘zlar orasiga vergul qo‘yiladi, «va» bog‘lovchisidan oldin esa vergul qo‘yilmaydi.",
            ),
            q(
                "Qaysi qatordagi barcha so‘zlar imlo qoidasiga ko‘ra xatosiz yozilgan?",
                "mikrob, million, mikroskop",
                [
                    "mikro‘b, milyon, mikrasko‘p",
                    "mikrob, milyon, mikrosko‘p",
                    "mikro‘b, million, mikraskop",
                ],
                "Talaffuzi va yozilishi farqlanadigan ushbu so‘zlar «mikrob», «million», «mikroskop» shaklida yoziladi.",
            ),
            q(
                "«Men kelajakda o‘qituvchi bo‘lmoqchiman, ... bilganlarimni boshqalarga o‘rgatishni yaxshi ko‘raman» gapidagi nuqtalar o‘rniga qaysi so‘z mos keladi?",
                "chunki",
                ["ammo", "lekin", "biroq"],
                "Gapning ikkinchi qismi sababni izohlab kelgani uchun «chunki» bog‘lovchi so‘zi qo‘llanadi.",
            ),
            q(
                "Harakatning hozir emas, kelgusida (masalan, ertaga) bajarilishini bildiruvchi gapni toping.",
                "Men ertaga bog‘da olma teraman.",
                [
                    "Men hozir bog‘da olma teryapman.",
                    "Men kecha bog‘da olma terdim.",
                    "Bog‘da qizil olmalar pishibdi.",
                ],
                "Harakat bildiruvchi so‘zga «-a» («-y») qo‘shimchasi qo‘shilsa (teraman, o‘qiyman), harakat kelgusida bajarilishini anglatadi.",
            ),
        ],
        "chapters": [
            # -----------------------------------------------------------------
            # 1-BOB
            # -----------------------------------------------------------------
            {
                "title": "1-bob. O‘zbekiston – mening Vatanim! Bo‘g‘in, gap va bosh harflar imlosi",
                "description": (
                    "Vatanparvarlik va ilmga intilish mavzulari, unli va undosh tovushlar, so‘zlarni "
                    "bo‘g‘inga ajratish, gap turlari, tinish belgilari hamda atoqli otlar imlosi."
                ),
                "page_range": "5–15-betlar",
                "midterm_title": "1-bob bo‘yicha Oraliq nazorat testi",
                "midterm_description": (
                    "Bo‘g‘in va bo‘g‘in ko‘chirish, gap turlari, tinish belgilari, bosh harflar imlosi "
                    "hamda 1-bo‘lim matnlari yuzasidan 15 daqiqalik sinov."
                ),
                "midterm_questions": [
                    q(
                        "O‘zbekiston Respublikasi tarkibida nechta viloyat va nechta respublika mavjud?",
                        "1 ta respublika (Qoraqalpog‘iston Respublikasi) va 12 ta viloyat",
                        [
                            "14 ta viloyat",
                            "2 ta respublika va 10 ta viloyat",
                            "1 ta respublika va 10 ta viloyat",
                        ],
                        "Vatanimiz O‘zbekiston tarkibida Qoraqalpog‘iston Respublikasi, 12 ta viloyat va Toshkent shahri bor.",
                    ),
                    q(
                        "Tandir olovini va cho‘g‘ini to‘g‘rilash uchun ishlatiladigan uzun tayoq nima deb ataladi?",
                        "Kosov",
                        ["Rapida", "Savat", "Patnis"],
                        "Kosov — tandir cho‘g‘ini to‘g‘rilash tayog‘i; rapida — non yopishda qo‘lga kiyiladigan moslama; savat — non solinadigan idish.",
                    ),
                    q(
                        "«Yumronqoziq» so‘zida nechta bo‘g‘in bor?",
                        "4 ta bo‘g‘in (yum-ron-qo-ziq)",
                        [
                            "3 ta bo‘g‘in (yum-ron-qoziq)",
                            "5 ta bo‘g‘in (yu-mron-qo-zi-q)",
                            "2 ta bo‘g‘in (yumron-qoziq)",
                        ],
                        "So‘zda 4 ta unli tovush (u, o, o, i) bor, demak u 4 ta bo‘g‘indan iborat: yum-ron-qo-ziq.",
                    ),
                    q(
                        "Osmon jismlari va koinot tuzilishini o‘rganuvchi olim qanday ataladi?",
                        "Astronom",
                        ["Geolog", "Biolog", "Me’mor"],
                        "Darslik lug‘atiga ko‘ra, yulduzlar, sayyoralar va koinot tuzilishini o‘rganuvchi olim astronom deyiladi.",
                    ),
                    q(
                        "Anvar Obidjonning «Mahallamiz jarchisi» she’rida mehmon kelayotganini xabar qilib shoxda shaqillagan qush qaysi?",
                        "Hakka",
                        ["Qaldirg‘och", "Musicha", "Bulbul"],
                        "She’r «Shoxda shaqillar Hakka: – Mehmon kelyapti, aka!» misralari bilan boshlanadi.",
                    ),
                ],
                "lessons": [
                    {
                        "title": "Vatanparvarlik nima? Unli va undoshlar hamda bo‘g‘in ko‘chirish",
                        "summary": "Vatan va hamjihatlik tushunchasi, milliy so‘zlar lug‘ati, so‘zlarni bo‘g‘inga ajratish va bo‘g‘in ko‘chirish qoidalari.",
                        "book_page": "5–9-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Vatan — biz tug‘ilib o‘sgan muqaddas yurt, oilamiz, mahallamiz va go‘zal O‘zbekistonimizdir. Vatanni sevish uni obod qilish, tabiatini asrash, a’lo o‘qish va atrofdagilarga ko‘maklashishda namoyon bo‘ladi. Sa’dullo Quronovning «Chumolining jasorati» hikoyasida o‘tloqqa o‘t ketganda mitti chumoli qochmasdan og‘izchasida suv tashib olovni o‘chirishga kirishadi. Uning fidoyiligini ko‘rgan barcha jonzotlar «bir yoqadan bosh chiqarib», ya’ni hamjihat bo‘lib yong‘inni o‘chiradilar.",
                            "Nutqimizdagi so‘zlar unli va undosh tovushlardan tarkib topadi. O‘zbek yozuvida 6 ta unli harf (a, o, i, u, o‘, e) bo‘lib, bo‘g‘in hosil qilishda aynan unli tovushlar asosiy o‘rin tutadi: so‘zda nechta unli tovush bo‘lsa, shuncha bo‘g‘in bo‘ladi. Masalan: Va-tan (2 bo‘g‘in), chu-mo-li (3 bo‘g‘in), O‘z-be-kis-ton (4 bo‘g‘in).",
                            "Daftarga yozayotganda satrga sig‘may qolgan so‘z keyingi satrga bo‘g‘inlab ko‘chiriladi. Bunda bir harfdan iborat bo‘g‘inni satr oxirida qoldirib ham, yangi satrga yolg‘iz ko‘chirib ham bo‘lmaydi (masalan, o-na, a-ka, o-i-la so‘zlari bo‘g‘in ko‘chirilmaydi). Shuningdek, o‘, g‘, sh, ch harf birikmalari bitta tovushni ifodalagani uchun hech qachon bir-biridan ajratilmaydi, tutuq belgisi (’) esa oldingi bo‘g‘inda qoldiriladi (ta’-lim, ne’-mat).",
                        ],
                        "key_rules": [
                            "So‘zda nechta unli tovush bo‘lsa, shuncha bo‘g‘in bo‘ladi (masalan: Va-tan — 2 bo‘g‘in).",
                            "Bir harfdan iborat bo‘g‘in satr oxirida yolg‘iz qoldirilmaydi va keyingi satrga ko‘chirilmaydi.",
                            "«sh», «ch», «ng» harf birikmalari hamda «o‘», «g‘» harflari bo‘g‘in ko‘chirishda ajratilmaydi.",
                            "«Bir yoqadan bosh chiqarib» iborasi ahil va hamjihat bo‘lib birgalikda harakat qilish ma’nosini bildiradi.",
                        ],
                        "examples": [
                            {
                                "title": "Bo‘g‘inlarga ajratish namunasi (5-bet)",
                                "text": "Va-tan (2 bo‘g‘in), vi-lo-yat (3 bo‘g‘in), va-tan-par-var-lik (5 bo‘g‘in), tip-ra-ti-kan (4 bo‘g‘in).",
                            },
                            {
                                "title": "Matn lug‘ati bilan ishlash (6 va 9-betlar)",
                                "text": "Rapida — tandirga non yopishda qo‘lga taqiladigan qalin aylana moslama; jazirama — juda issiq; qovjiramoq — suvsizlikdan so‘lib, qurib qolish.",
                            },
                        ],
                        "quiz": [
                            q(
                                "«Chumolining jasorati» hikoyasida qo‘llangan «bir yoqadan bosh chiqarib» iborasi qanday ma’noni anglatadi?",
                                "Ahil va hamjihat bo‘lib birgalikda harakat qilish",
                                [
                                    "Har tomonga tartibsiz qochib ketish",
                                    "Bitta kiyimni navbat bilan kiyish",
                                    "Ishni boshqalarga tashlab tomosha qilish",
                                ],
                                "«Bir yoqadan bosh chiqarib» iborasi birdamlik, ahillik va hamjihatlik bilan ish ko‘rishni bildiradi.",
                            ),
                            q(
                                "So‘зда nechta bo‘g‘in borligini qanday aniqlaymiz?",
                                "So‘zdagi unli tovushlar soniga qarab",
                                [
                                    "So‘zdagi undosh tovushlar soniga qarab",
                                    "So‘zdagi barcha harflar soniga qarab",
                                    "Bosh harflar soniga qarab",
                                ],
                                "Har bir unli tovush bitta bo‘g‘in hosil qiladi, shuning uchun so‘zda nechta unli bo‘lsa, shuncha bo‘g‘in bo‘ladi.",
                            ),
                            q(
                                "Qaysi so‘zni satrdan satrga bo‘g‘inlab ko‘chirib bo‘lmaydi?",
                                "ona",
                                ["vatan", "chumoli", "yaylov"],
                                "«O-na» so‘zining birinchi bo‘g‘ini bitta «o» harfidan iborat; bir harfli bo‘g‘inni satrda yolg‘iz qoldirib bo‘lmaydi.",
                            ),
                            q(
                                "«Suvsizlik yoki issiqdan so‘lib, qurib qolish» ma’nosini bildiruvchi so‘zni toping.",
                                "Qovjiramoq",
                                ["Tumtaraqay", "Shopirmoq", "Junjikmoq"],
                                "Darslik lug‘atiga ko‘ra, suvsizlikdan so‘lib quruqshab qolish «qovjiramoq» deyiladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Xalq maqollari hamda gap turlari va tinish belgilari",
                        "summary": "Vatan va birlik haqidagi maqollar, darak (xabar), so‘roq, buyruq hamda undov gaplar va ularning tinish belgilari.",
                        "book_page": "10–11-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Xalqimizning ko‘p asrlik hayotiy tajribasi va dono o‘gitlari maqollarda jamlangan. «Kuch — birlikda», «Harakatda — barakat», «Vatanga falokat — o‘zingga halokat» kabi maqollar bizni ahillikka, mehnatsevarlikka va yurtni e’zozlashga chorlaydi. Anvar Obidjonning «Mahallamiz jarchisi» she’rida esa o‘zbek xalqining mehmondo‘stligi «Mehmon kelgan uyda — to‘y» deya tarannum etiladi.",
                            "Tugallangan biror fikrni bildirgan so‘z yoki so‘zlar bog‘lanmasi gap deyiladi. Yozuvda har bir yangi gap bosh harf bilan boshlanadi. Gaplar aytilish maqsadi va ohangiga ko‘ra turlicha bo‘ladi: biror voqea-hodisa haqida xabar beruvchi gap xabar (darak) gap deyiladi va uning oxiriga nuqta (.) qo‘yiladi. Masalan: «U hozir ikkinchi sinfda o‘qiydi.»",
                            "Biror narsani bilish, so‘rash maqsadida aytilgan gap so‘roq gap deyiladi va oxiriga so‘roq belgisi (?) qo‘yiladi («Tozami idish-tovoq?»). Iltimos, maslahat yoki buyurish mazmunidagi gaplar buyruq gap deyiladi («Damlab qo‘ying ko‘k choyni.»). Agar gap kuchli his-hayajon, quvonch yoki chaqiriq bilan aytilsa, uning oxiriga undov belgisi (!) qo‘yiladi («Mehmon kelyapti, aka!»).",
                        ],
                        "key_rules": [
                            "Gap tugallangan fikrni bildiradi va doimo bosh harf bilan boshlanadi.",
                            "Xabar (darak) mazmunidagi gap oxiriga nuqta (.) qo‘yiladi.",
                            "So‘roq mazmunidagi gap oxiriga so‘roq belgisi (?) qo‘yiladi.",
                            "Kuchli his-hayajon yoki qat’iy chaqiriq bilan aytilgan gap oxiriga undov belgisi (!) qo‘yiladi.",
                        ],
                        "examples": [
                            {
                                "title": "Gap turlariga misollar (11-bet)",
                                "text": "Xabar gap: «Shoxda hakka shaqilladi.» So‘roq gap: «Bog‘da yana nima bor?» Buyruq gap: «Yo‘lakka suv sepib qo‘y.»",
                            },
                            {
                                "title": "Qofiyadosh so‘zlar (10–11-betlar)",
                                "text": "She’r misralari oxiridagi ohangdosh so‘zlar qofiya hosil qiladi: hakka — aka, palovni — mo‘ylovni, bolakay — shay, anor — bor.",
                            },
                        ],
                        "quiz": [
                            q(
                                "«Ayting-chi, siz hushtak chala olasizmi» gapining oxiriga qaysi tinish belgisi qo‘yilishi kerak?",
                                "So‘roq belgisi (?)",
                                ["Nuqta (.)", "Vergul (,)", "Ikki nuqta (:)"],
                                "Gapda savol so‘ralayotgani uchun u so‘roq gap hisoblanadi va oxiriga so‘roq belgisi (?) qo‘yiladi.",
                            ),
                            q(
                                "Quyidagi gaplardan qaysi biri buyruq mazmunidagi gap hisoblanadi?",
                                "Yo‘lakka suv sepib qo‘y.",
                                [
                                    "Bog‘da shirin anorlar pishdi.",
                                    "Jarchi haqida eshitganmisiz?",
                                    "Kuzda barglar sarg‘ayadi.",
                                ],
                                "«Yo‘lakka suv sepib qo‘y» gapida biror ishni bajarish buyurilmoqda.",
                            ),
                            q(
                                "«Chumolining jasorati» hikoyasidagi birdamlik g‘oyasiga eng mos keluvchi maqolni toping.",
                                "Kuch — birlikda.",
                                [
                                    "Tulkining hiylasi ko‘p.",
                                    "Echki yugurib kiyik bo‘lolmas.",
                                    "Bo‘rining o‘zi to‘ysa ham, ko‘zi to‘ymas.",
                                ],
                                "Barcha jonzotlar birlashib yong‘inni o‘chirgani «Kuch — birlikda» maqoli mazmuniga to‘la mos keladi.",
                            ),
                            q(
                                "She’r misralari oxirida kelib, ohangdoshlik hosil qiluvchi so‘zlar (masalan: «anor — bor», «qizaloq — idish-tovoq») nima deyiladi?",
                                "Qofiyadosh so‘zlar",
                                ["Qarama-qarshi so‘zlar", "So‘roq so‘zlar", "Bog‘lovchi so‘zlar"],
                                "She’r qatorlari oxiridagi tovush tarkibi ohangdosh bo‘lgan so‘zlar qofiyadosh so‘zlar deyiladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Katta bo‘lsam, Nobel mukofotini olaman! Atoqli otlar va bosh harflar imlosi",
                        "summary": "Ilm-fan qadri, Nobel mukofoti va yosh astronom orzusi hamda ism-familiya, davlat va sayyora nomlarining yozilishi.",
                        "book_page": "12–15-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Dunyoni ilm-fan va olimlarning mehnati rivojlantiradi. Shu bois xalqimiz «Bilagi zo‘r birni yiqar, bilimi zo‘r — mingni», «Ilmli uy — charog‘on, ilmsiz uy — zimiston» deydi. Jahondagi eng nufuzli ilmiy mukofotlardan biri shved ixtirochisi Alfred Nobel nomi bilan ataluvchi Nobel mukofoti bo‘lib, u 1901-yildan buyon fizika, kimyo, tibbiyot, adabiyot, tinchlik va iqtisodiyot sohalarida insoniyatga katta foyda keltirgan olimlarga topshiriladi.",
                            "Darslikdagi «Nobel olaman!» matnining qahramoni — 2-sinf o‘quvchisi Muhammad Haydarov tabiiy fanlarga juda qiziqadi. U katta bo‘lganda astronom bo‘lishni, fazoviy kemalar yasab Oy va Marsni o‘rganishni hamda Nobel mukofotini olgan ilk o‘zbekistonlik olim bo‘lishni orzu qiladi. Buning uchun matematika, fizika va kimyo fanlarini chuqur o‘rganish zarurligini anglaydi.",
                            "Ushbu matn orqali muhim imlo qoidasini o‘rganamiz: kishilarning ism va familiyalari (Muhammad Haydarov, Alfred Nobel), davlat va shahar nomlari (O‘zbekiston, Shvetsiya, Toshkent) hamda yulduz, sayyora va osmon jismlariga atab qo‘yilgan nomlar (Quyosh, Oy, Yer, Mars) doimo bosh harf bilan yoziladi.",
                        ],
                        "key_rules": [
                            "Kishilarning ismi va familiyasi bosh harf bilan yoziladi: Muhammad Haydarov, Sa’dullo Quronov.",
                            "Davlatlar, respublikalar, viloyatlar va shaharlar nomi bosh harf bilan yoziladi: O‘zbekiston, Shvetsiya, Samarqand.",
                            "Yulduz va sayyoralar, turli osmon jismlariga atab qo‘yilgan nomlar bosh harf bilan yoziladi: Quyosh, Oy, Mars, Yupiter.",
                        ],
                        "examples": [
                            {
                                "title": "Osmon jismlari imlosi (15-bet)",
                                "text": "To‘g‘ri yozilishi: «Fazogirlar kelajakda Oy va Marsga uchishadi.» (Oy va Mars — osmon jismlari nomi).",
                            },
                            {
                                "title": "Ilm haqida maqol (12-bet)",
                                "text": "«Bilmaganini so‘rab o‘rgangan — olim, orlanib so‘ramagan — o‘ziga zolim.» (Orlanmoq — uyalmoq, tortinmoq).",
                            },
                        ],
                        "quiz": [
                            q(
                                "«Fazogirlar fazoviy kemada oy va marsga uchishdi» gapida qaysi so‘zlar bosh harf bilan yozilishi shart?",
                                "Oy va Marsga",
                                [
                                    "Fazoviy va Kemada",
                                    "Faqat Marsga so‘zi",
                                    "Uchishdi so‘zi",
                                ],
                                "Osmon jismlari va sayyoralarga atab qo‘yilgan nomlar (Oy, Mars) bosh harf bilan yoziladi.",
                            ),
                            q(
                                "«Bilagi zo‘r birni yiqar, ...» maqolining to‘g‘ri davomini toping.",
                                "bilimi zo‘r — mingni.",
                                [
                                    "uyqusi zo‘r — o‘nni.",
                                    "boyligi zo‘r — yuzni.",
                                    "ovozi zo‘r — barchani.",
                                ],
                                "Xalq maqoli: «Bilagi zo‘r birni yiqar, bilimi zo‘r — mingni».",
                            ),
                            q(
                                "Quyosh va 200 milliarddan ortiq yulduzlarni o‘z ichiga olgan ulkan koinot tizimi nima deb ataladi?",
                                "Galaktika",
                                ["Mikroskop", "Globus", "Kompas"],
                                "Darslik lug‘atida (117-bet) Quyosh va milliardlab yulduzlarni o‘z ichiga olgan ulkan tizim galaktika deb izohlangan.",
                            ),
                            q(
                                "Qaysi qatordagi barcha so‘zlar bosh harflar imlosiga ko‘ra to‘g‘ri yozilgan?",
                                "Alfred Nobel, Shvetsiya, O‘zbekiston",
                                [
                                    "alfred Nobel, shvetsiya, O‘zbekiston",
                                    "Alfred nobel, Shvetsiya, o‘zbekiston",
                                    "alfred nobel, shvetsiya, o‘zbekiston",
                                ],
                                "Kishilarning ism-familiyalari hamda davlat nomlari har doim bosh harf bilan yoziladi.",
                            ),
                        ],
                    },
                ],
            },
            # -----------------------------------------------------------------
            # 2-BOB
            # -----------------------------------------------------------------
            {
                "title": "2-bob. Men, sen, u va ular. So‘z yasash, tabriknoma va joy nomlari",
                "description": (
                    "Maktab, do‘stlik va mahalla mavzulari, «-dosh» qo‘shimchasi bilan yangi so‘z yasash, "
                    "tabriknoma yozish qoidalari, mahalla va ko‘cha nomlari imlosi hamda olmoshlar."
                ),
                "page_range": "16–42-betlar",
                "midterm_title": "2-bob bo‘yicha Oraliq nazorat testi",
                "midterm_description": (
                    "«-dosh» qo‘shimchasi, tabriknoma imlosi, joy nomlarining yozilishi va takrorni "
                    "bartaraf etish mavzulari bo‘yicha 15 daqiqalik sinov."
                ),
                "midterm_questions": [
                    q(
                        "Quyidagi so‘zlardan qaysi biriga «-dosh» qo‘shimchasini qo‘shib yangi so‘z yasab bo‘lmaydi?",
                        "kitob",
                        ["sinf", "mahalla", "qishloq"],
                        "Sinfdosh, mahalladosh, qishloqdosh so‘zlari yasaladi, ammo «kitob» so‘ziga «-dosh» qo‘shilmaydi.",
                    ),
                    q(
                        "Muhabbat Hamidovaning «Shippak» hikoyasida Firdavs nima sababdan maktabga hovlida kiyiladigan shippakda borib qoldi?",
                        "Ertalab o‘z vaqtida uyg‘onmay, shoshilinchda etigini kiyishni unutgani uchun",
                        [
                            "Etigi yirtilib qolgani uchun",
                            "Havo juda issiq bo‘lgani uchun",
                            "Maktabda shippak kiyish buyurilgani uchun",
                        ],
                        "Uyquchi Firdavs kech turib shoshilganidan yomg‘irli kunda hovli shippagini almashtirishni unutib qo‘yadi.",
                    ),
                    q(
                        "Eduard Uspenskiyning «Sharikning tug‘ilgan kuni» hikoyasida do‘stlari kuchukcha Sharikka necha yoshga moslab suyakli pirog pishirishdi?",
                        "3 yoshga moslab (uchta suyak qo‘yib)",
                        [
                            "1 yoshga moslab (bitta suyak qo‘yib)",
                            "10 yoshga moslab (o‘nta suyak qo‘yib)",
                            "15 yoshga moslab (o‘n beshta suyak qo‘yib)",
                        ],
                        "Do‘stlari «uch yosh — juda itlarbop yosh!» deya pirog ustiga sham o‘rniga 3 ta suyak qo‘yishadi.",
                    ),
                    q(
                        "«Biror ishni ixtiyoriy holda ko‘pchilik bilan birgalikda bajarish, ko‘mak berish» xalqimizda nima deyiladi?",
                        "Hashar",
                        ["Majlis", "Ta’na", "Suyunchi"],
                        "Mahalla va el-yurtda obodonlashtirish yoki yordam uchun ko‘pchilik bo‘lib ko‘ngilli ishlash hashar deyiladi («Hashar — elga yarashar»).",
                    ),
                    q(
                        "«Hovli olma, ... ol» maqolida tushirib qoldirilgan so‘zni toping.",
                        "qo‘shni",
                        ["mashina", "gilam", "daraxt"],
                        "Ahil qo‘shnichilik qadri haqidagi mashhur o‘zbek maqoli: «Hovli olma, qo‘shni ol».",
                    ),
                ],
                "lessons": [
                    {
                        "title": "Maktabim – ikkinchi uyim. So‘z yasovchi «-dosh» qo‘shimchasi",
                        "summary": "Maktab odobi va tartib-intizom, ko‘chma ma’noli iboralar hamda «-dosh» qo‘shimchasi yordamida so‘z yasash.",
                        "book_page": "16–26-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Maktab — bizga ilm va odob o‘rgatadigan muqaddas dargoh, ikkinchi uyimizdir. Dilrabo Saydullayevaning «Maktabim» she’rida maktab «ilmning o‘chog‘i, ona kabi quchog‘i», mehribon ustoz esa «qalbi oftob, qalbi yoz» deya ta’riflanadi. Muhabbat Hamidovaning «Shippak» hikoyasi esa har bir o‘quvchi kun tartibiga amal qilib, ertalab barvaqt turishi va darsga kechikmasligi zarurligini eslatadi.",
                            "«Shippak» hikoyasida yozuvchi jonli o‘xshatishlardan foydalangan: dadasining jiddiy ovozi «momaqaldiroqday jarangladi», uyquchi Firdavsning «ko‘zi moshday ochildi», oyisi esa qaynoq choy sovishi uchun uni «piyoladan piyolaga shopirdi». Bunday iboralar nutqimizni ta’sirchan va obrazli qiladi.",
                            "Tilimizda ba’zi so‘zlarga maxsus qo‘shimchalar qo‘shib, yangi ma’noli so‘zlar hosil qilinadi. Shulardan biri «-dosh» qo‘shimchasidir: u bir joyda o‘qiydigan, birga yashaydigan yoki bir maqsad birlashtirgan shaxslarni bildiradi. Masalan: parta + dosh = partadosh, sinf + dosh = sinfdosh, Vatan + dosh = vatandosh, mahalla + dosh = mahalladosh.",
                        ],
                        "key_rules": [
                            "«-dosh» qo‘shimchasi so‘zga qo‘shilib, birgalik va sheriklik ma’nosidagi yangi shaxs nomini yasaydi: sinfdosh, partadosh, suhbatdosh.",
                            "«-dosh» qo‘shimchasi har qanday so‘zga ham qo‘shilavermaydi (masalan, «kitob», «o‘quvchi», «do‘st» so‘zlariga qo‘shilmaydi).",
                            "Suyuqlikni sovitish yoki aralashtirish uchun idishdan idishga olib qayta quyish «shopirish» deyiladi.",
                        ],
                        "examples": [
                            {
                                "title": "«-dosh» bilan so‘z yasash (18-bet)",
                                "text": "sinf → sinfdosh, qishloq → qishloqdosh, Vatan → vatandosh, shahar → shahardosh, mahalla → mahalladosh.",
                            },
                            {
                                "title": "Obrazli iboralar izohi (19–20-betlar)",
                                "text": "«Ko‘zi moshday ochildi» — uyqusi darrov tarqab sergak tortdi; «maktab darvozasining naq tumshug‘ida» — darvozaning shundoqqina oldida.",
                            },
                        ],
                        "quiz": [
                            q(
                                "Qaysi qatordagi barcha so‘zlarga «-dosh» qo‘shimchasini qo‘shib yangi so‘z yasash mumkin?",
                                "sinf, parta, mahalla, Vatan",
                                [
                                    "kitob, daftar, qalam, ruchka",
                                    "do‘st, o‘quvchi, bola, ustoz",
                                    "olma, anor, behi, nok",
                                ],
                                "Sinfdosh, partadosh, mahalladosh va vatandosh so‘zlari tilimizda faol qo‘llanadi.",
                            ),
                            q(
                                "«Maktabim» she’rida «Qalbi oftob, qalbi yoz» deya kimga ta’rif berilgan?",
                                "Mehribon ustozga",
                                ["Haydovchiga", "Qorovulga", "Sotuvchiga"],
                                "She’rda: «Bunda mehribon ustoz, Qalbi oftob, qalbi yoz» deb ustozlar ulug‘langan.",
                            ),
                            q(
                                "«Shippak» hikoyasida Firdavsning oyisi nima sababdan shirin choyni piyoladan piyolaga shopirdi?",
                                "Issiq choy tezroq sovib, Firdavs ichib olishi uchun",
                                [
                                    "Piyolalarni yuvish uchun",
                                    "Choyning rangini o‘zgartirish uchun",
                                    "Mehmonlarga ko‘rsatish uchun",
                                ],
                                "Qaynoq choy piyoladan piyolaga quyib shopirilsa, tez soviydi.",
                            ),
                            q(
                                "Bir qishloqda birga yashovchi kishilar «-dosh» qo‘shimchasi yordamida qanday ataladi?",
                                "Qishloqdosh",
                                ["Sinfdosh", "Partadosh", "Xizmatdosh"],
                                "Qishloq + dosh = qishloqdosh.",
                            ),
                        ],
                    },
                    {
                        "title": "Tug‘ilgan kuning bilan! Tabriknoma yozish va undov belgisi",
                        "summary": "Samimiy sovg‘a va do‘stlik qadri, tabriknoma matnining qismlari hamda murojaatdan so‘ng undov belgisi.",
                        "book_page": "27–34-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Tug‘ilgan kun — har bir inson hayotidagi quvonchli bayram. Abdurahmon Akbarning «Eng yaxshi sovg‘a» she’rida 10 yoshga to‘lgan kenjatoy To‘langa do‘stlari rangli kitob, koptok va bir dasta gul sovg‘a qilishadi. To‘lan eng ko‘p Bahodirning gulidan quvonadi, chunki u gullarni do‘stim uchun deb o‘z qo‘li bilan mehr berib o‘stirgan edi.",
                            "Bayram va tug‘ilgan kunlarda yaqinlarimizga chiroyli tilaklar yozilgan tabriknoma taqdim etamiz. Tabriknoma uch qismdan tuziladi: 1) kimga yozilayotgani — samimiy murojaat («Sevimli onajonimiz!», «Qadrli do‘stim Umarbek!»); 2) bayram tabrigi va ezgu tilaklar (salomatlik, uzoq umr, o‘qishda muvaffaqiyat); 3) tabriknoma yozuvchisining hurmat so‘zi va ismi («Hurmat bilan do‘sting Muhammad.»).",
                            "Tabriknoma yozishda muhim tinish belgisi qoidasiga amal qilinadi: tabriknoma boshida tabriklanayotgan kishi ismidan (murojaatdan) so‘ng ko‘pincha undov belgisi (!) qo‘yiladi va keyingi qator bosh harf bilan boshlanadi. Masalan: «Qadrli do‘stim Hasan!»",
                        ],
                        "key_rules": [
                            "Tabriknoma murojaat, tabrik-tilaklar va yozuvchining imzosidan (ismidan) iborat bo‘ladi.",
                            "Tabriknoma matnida tabriklanayotgan kishi ismidan so‘ng ko‘pincha undov belgisi (!) qo‘yiladi.",
                            "Lug‘at: «tavallud» — tug‘ilish («tavallud kuningiz» — tug‘ilgan kuningiz); «bama’ni» — aqlli, o‘ylab ish qiladigan.",
                        ],
                        "examples": [
                            {
                                "title": "Tabriknoma namunasi (32–33-betlar)",
                                "text": "«Aziz dugonam Soliha! Seni tug‘ilgan kuning bilan chin qalbimdan qutlayman! Senga salomatlik va o‘qishlaringda muvaffaqiyat tilayman! Hurmat bilan Madina.»",
                            },
                            {
                                "title": "Matn qahramoni (34-bet)",
                                "text": "Fyodor amaki aslida kichik bola bo‘lsa ham, 4 yoshida o‘qishni o‘rgangani, juda bama’ni va mustaqil bo‘lgani uchun uni «amaki» deb chaqirishardi.",
                            },
                        ],
                        "quiz": [
                            q(
                                "Tabriknoma boshida tabriklanayotgan kishi ismidan so‘ng («Qadrli do‘stim Hasan...») odatda qaysi tinish belgisi qo‘yiladi?",
                                "Undov belgisi (!)",
                                ["So‘roq belgisi (?)", "Nuqtali vergul (;)", "Qavs ())"],
                                "Darslik qoidasiga (33-bet) ko‘ra, tabriknomada murojaat qilingan kishi ismidan so‘ng undov belgisi (!) qo‘yiladi.",
                            ),
                            q(
                                "Tabriknomaning eng oxirgi qismida nima yoziladi?",
                                "Tabriknomani yozgan kishining hurmat so‘zi va ismi",
                                [
                                    "Yangi ertakning sarlavhasi",
                                    "Sovg‘aning narxi",
                                    "Dars jadvali",
                                ],
                                "Tabriknoma yakunida uni kim yozgani («Mehr bilan farzandlaringiz», «Hurmat bilan Madina») ko‘rsatiladi.",
                            ),
                            q(
                                "«Eng yaxshi sovg‘a» she’rida 10 yoshga to‘lgan To‘lan nima uchun Bahodir bergan gullardan eng ko‘p xursand bo‘ldi?",
                                "Bahodir u gullarni do‘sti uchun o‘z qo‘li bilan o‘stirgani sababli",
                                [
                                    "Gullar do‘kondagi eng qimmat sovg‘a bo‘lgani uchun",
                                    "To‘lan kitob va koptokni yoqtirmagani uchun",
                                    "Gullar sun’iy plastmassadan yasalgani uchun",
                                ],
                                "O‘z mehnati va chin mehr bilan tayyorlangan sovg‘a eng qadrli sovg‘a hisoblanadi.",
                            ),
                            q(
                                "«Tavallud kuningiz muborak bo‘lsin!» jumlasidagi «tavallud» so‘zi qanday ma’noni bildiradi?",
                                "Tug‘ilish",
                                ["Sayohat", "Imtihon", "Hashar"],
                                "Darslik lug‘atiga (118-bet) ko‘ra, «tavallud» — tug‘ilish demakdir.",
                            ),
                        ],
                    },
                    {
                        "title": "Mening mahallam. Joy nomlari imlosi va takrorning oldini olish",
                        "summary": "Qo‘shnichilik odobi, mahalla va ko‘cha nomlarini bosh harf bilan yozish hamda «u, bu, shu» so‘zlaridan o‘rinli foydalanish.",
                        "book_page": "35–42-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Bir qancha oilalar ahil-inoq bo‘lib jam yashaydigan hudud mahalla deb ataladi. Kamola Sodiq qizining «Kimni qo‘shni deymiz?» suhbatida bobo nabirasi Temurga uyning to‘rt tomonidagi qirqtadan hovli qo‘shni hisoblanishini tushuntiradi. Kavsar Turdiyevaning «Mahalla — ota-ona» she’rida esa bola betob bo‘lib qolganda barcha qo‘shnilar meva, tansiq taom va dori ko‘tarib hol so‘rab kirgani mehr bilan tasvirlanadi.",
                            "Har bir mahalla va ko‘chaning o‘z atoqli nomi bo‘ladi. Imlo qoidasiga ko‘ra, mahalla yoki ko‘chalarga atab qo‘yilgan nomlar bosh harf bilan yoziladi, «mahallasi» va «ko‘chasi» so‘zlari esa kichik harfda yoziladi. Masalan: Sariosiyo mahallasi, Chorbog‘ mahallasi, Abu Rayhon Beruniy ko‘chasi.",
                            "Matn tuzayotganda ayni bir so‘zni har bir gapda qayta-qayta takrorlash nutq husnini buzadi. Darslikning 38-betida o‘rgatilganidek, takrorning oldini olish uchun keyingi gapda o‘sha so‘z o‘rniga «u», «bu», «shu», «undan» kabi so‘zlardan foydalanamiz. Masalan: «Mahallamiz nomi — Sariosiyo. Bu nom „tegirmonboshi“ degan ma’noni bildiradi.»",
                        ],
                        "key_rules": [
                            "Mahalla va ko‘chalarga atab qo‘yilgan nomlar bosh harf bilan yoziladi: Chorbog‘ mahallasi, Navoiy ko‘chasi.",
                            "Matnda bir xil so‘z yoki jumlani qayta-qayta takrorlamaslik uchun «u», «bu», «shu» kabi so‘zlardan foydalanamiz.",
                            "Lug‘at: «tansiq» — kam tayyorlanadigan, sevib iste’mol qilinadigan yegulik; «dili vayron» — ko‘ngli xafa holat.",
                        ],
                        "examples": [
                            {
                                "title": "Takrorni bartaraf etish (38-bet)",
                                "text": "Takrorli: «Men Abu Rayhon Beruniy ko‘chasida yashayman. Abu Rayhon Beruniy ko‘chasidan keyingi ko‘cha...» To‘g‘risi: «Men Abu Rayhon Beruniy ko‘chasida yashayman. Undan keyingi ko‘cha...»",
                            },
                            {
                                "title": "Qo‘shnichilik maqollari (42-bet)",
                                "text": "«Bir bolaga yetti qo‘shni — ota-ona», «Yon qo‘shni — jon qo‘shni», «Oila tinch — yurt tinch».",
                            },
                        ],
                        "quiz": [
                            q(
                                "Mahalla va ko‘cha nomlari imlo qoidasiga ko‘ra to‘g‘ri yozilgan qatorni toping.",
                                "Chorbog‘ mahallasi, Abu Rayhon Beruniy ko‘chasi",
                                [
                                    "chorbog‘ mahallasi, abu rayhon beruniy ko‘chasi",
                                    "Chorbog‘ Mahallasi, Abu Rayhon Beruniy Ko‘chasi",
                                    "chorbog‘ Mahallasi, Abu rayhon beruniy ko‘chasi",
                                ],
                                "Mahalla va ko‘chaga atab qo‘yilgan nom bosh harf bilan, «mahallasi» va «ko‘chasi» so‘zlari kichik harf bilan yoziladi.",
                            ),
                            q(
                                "Matnda bir xil so‘zni qayta-qayta takrorlamaslik uchun qaysi yordamchi olmosh so‘zlardan foydalanamiz?",
                                "u, bu, shu",
                                ["kim, nima, qayer", "va, hamda, ammo", "tez, sekin, ohista"],
                                "Oldingi gapda aytilgan ot so‘zni takrorlamaslik uchun keyingi gapda «u», «bu», «shu» so‘zlari ishlatiladi.",
                            ),
                            q(
                                "«Mahalla — ota-ona» she’rida qo‘llangan «tansiq taom» birikmasidagi «tansiq» so‘zi nimani anglatadi?",
                                "Kam tayyorlanadigan, sevib iste’mol qilinadigan yegulik",
                                [
                                    "Juda sho‘r va achchiq ovqat",
                                    "Har kuni uch mahal yeyiladigan oddiy non",
                                    "Muzlatib qo‘yilgan sovuq ichimlik",
                                ],
                                "Darslik lug‘atiga (40 va 118-betlar) ko‘ra, tansiq — kam tayyorlanadigan va sevib yeyiladigan taomdir.",
                            ),
                            q(
                                "«Bir bolaga yetti qo‘shni — ...» maqolining davomini toping.",
                                "ota-ona",
                                ["begona", "mehmon", "o‘qituvchi"],
                                "O‘zbek xalq maqoli: «Bir bolaga yetti qo‘shni — ota-ona».",
                            ),
                        ],
                    },
                ],
            },
            # -----------------------------------------------------------------
            # 3-BOB
            # -----------------------------------------------------------------
            {
                "title": "3-bob. Tabiat ne’matlari. Belgi, shaxs-narsa va harakat bildiruvchi so‘zlar",
                "description": (
                    "Qishlaydigan hayvonlar, yerosti boyliklari va sayohatchi qushlar mavzulari hamda "
                    "qanday?, kim?, nima? va nima qildi? so‘roqlariga javob bo‘luvchi so‘zlar."
                ),
                "page_range": "43–68-betlar",
                "midterm_title": "3-bob bo‘yicha Oraliq nazorat testi",
                "midterm_description": (
                    "Shaxs, narsa, belgi va harakat bildiruvchi so‘zlar hamda 3-bo‘lim matnlari "
                    "yuzasidan 15 daqiqalik oraliq sinov."
                ),
                "midterm_questions": [
                    q(
                        "O‘zbekistondagi ilk neft koni 1876-yilda qayerda topilgan?",
                        "Farg‘ona viloyatining Qamishboshi qishlog‘ida",
                        [
                            "Xorazm viloyatining Xiva shahrida",
                            "Samarqand viloyatining Urgut tumanida",
                            "Toshkent shahrining Chorsu hududida",
                        ],
                        "«Qora oltin» matniga (53-bet) ko‘ra, yurtimizdagi ilk neft koni 1876-yili Farg‘ona viloyatining Qamishboshi qishlog‘ida topilgan.",
                    ),
                    q(
                        "Ertalab quyosh chiqadigan tomonga (sharqqa) qarab tursak, chap va o‘ng tomonimizda dunyoning qaysi tomonlari joylashadi?",
                        "Chap tomonda shimol, o‘ng tomonda janub",
                        [
                            "Chap tomonda janub, o‘ng tomonda shimol",
                            "Chap tomonda g‘arb, o‘ng tomonda sharq",
                            "Chap tomonda sharq, o‘ng tomonda g‘arb",
                        ],
                        "Darslikning 62-betiga ko‘ra, sharqqa qarab tursak, orqamiz g‘arb, chap tomonimiz shimol, o‘ng tomonimiz janub bo‘ladi.",
                    ),
                    q(
                        "Qaysi qatorda faqat «kim?» so‘rog‘iga javob bo‘ladigan (shaxsni bildiruvchi) so‘zlar berilgan?",
                        "geolog, konchi, bola, o‘qituvchi",
                        [
                            "ayiq, tulki, laylak, qaldirg‘och",
                            "oltin, neft, ko‘mir, kumush",
                            "uchdi, qazidi, o‘qidi, sayradi",
                        ],
                        "O‘zbek tilida faqat insonlarni (shaxsni) bildiruvchi so‘zlarga «kim?» (ko‘plikda «kimlar?») so‘rog‘i beriladi.",
                    ),
                    q(
                        "Xudoyberdi Komilovning «Kim qanday uxlaydi?» she’rida qaysi jonivor xilvatda shiftga osilib uxlashi aytilgan?",
                        "Ko‘rshapalak",
                        ["Tipratikan", "Musicha", "Mushukcha"],
                        "She’rda: «Xilvatda ko‘rshapalak Uxlar shiftga osilib» deyilgan (47-bet).",
                    ),
                    q(
                        "«Kuzda sarg‘ayib yerga to‘kilgan barglar» bir so‘z bilan nima deb ataladi?",
                        "Xazon",
                        ["Maysa", "Izg‘irin", "Ruda"],
                        "Darslik lug‘atiga (118-bet) ko‘ra, kuzda sarg‘ayib to‘kilgan barg xazon deyiladi.",
                    ),
                ],
                "lessons": [
                    {
                        "title": "Qishda uxlaydigan hayvonlar. Shaxs va narsaning belgisini bildiruvchi so‘zlar",
                        "summary": "Qishki uyquga ketuvchi hayvonlar, «Qizil kitob» jonivorlari hamda «qanday?», «qanaqa?» so‘rog‘iga javob bo‘luvchi sifatlar.",
                        "book_page": "43–50-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Sovuq tushib oziq kamayganda qo‘ng‘ir ayiq, tipratikan, ko‘k sug‘ur va yumronqoziq kabi hayvonlar oktyabr-noyabr oylaridan mart oyigacha o‘z inida qishki uyquga ketadi. Qo‘ng‘ir ayiq va ko‘k sug‘ur noyob tur sifatida O‘zbekiston «Qizil kitob»iga kiritilgan bo‘lib, ularni muhofaza qilish barchamizning burchimizdir.",
                            "Xalq og‘zaki ijodi va adabiyotda har bir hayvon ma’lum bir sifat timsoli sanaladi: tulki — ayyor, it — vafodor, sher — jasur va kuchli, qo‘y — yuvosh, ot — ziyrak, toshbaqa — sekin, tuya esa sabrli va chidamli deb ta’riflanadi. «Qish ro‘moli» hikoyasida esa qishki qor «oppoq va qalin ro‘mol»ga qiyoslanadi.",
                            "Odam, hayvon yoki narsalarning rangi, hajmi, ta’mi va xususiyatini (belgisini) bildiruvchi so‘zlarni aniqlash uchun «qanday?» yoki «qanaqa?» so‘rog‘ini beramiz. Masalan: qanday tulki? — ayyor tulki; qanaqa ro‘mol? — oppoq va qalin ro‘mol; qanday sher? — qo‘rqmas sher.",
                        ],
                        "key_rules": [
                            "Odam, hayvon yoki narsalarga xos belgi-sifatlarni bildiruvchi so‘zlarga «qanday?» yoki «qanaqa?» so‘rog‘i beriladi.",
                            "Qo‘ng‘ir ayiq, ko‘k sug‘ur, tipratikan va yumronqoziq qishda uxlaydigan hayvonlardir.",
                            "Lug‘at: «izg‘irin» — achchiq sovuq shamol; «mizg‘imoq» — ozgina uxlash; «mudramoq» — yarim uyqu holatda bo‘lish.",
                        ],
                        "examples": [
                            {
                                "title": "Belgi bildiruvchi so‘zlar (48–49-betlar)",
                                "text": "ayyor (qanday?) tulki, vafodor (qanday?) it, sabrli (qanday?) tuya, qo‘rqmas (qanday?) sher.",
                            },
                            {
                                "title": "Maqollar ma’nosi (47-bet)",
                                "text": "«Arslon izidan qaytmas, yigit — so‘zidan» — mard va jasur inson bergan va’dasining ustidan chiqadi.",
                            },
                        ],
                        "quiz": [
                            q(
                                "Odam, hayvon yoki narsalarga xos belgi va sifatlarni bildiruvchi so‘zlar qaysi so‘roqlarga javob bo‘ladi?",
                                "Qanday? yoki qanaqa?",
                                [
                                    "Kim? yoki kimlar?",
                                    "Nima? yoki nimalar?",
                                    "Nima qildi? yoki nima qilyapti?",
                                ],
                                "Belgi-sifat bildiruvchi so‘zlar (oppoq, jasur, shirin, qalin) «qanday?», «qanaqa?» so‘roqlariga javob bo‘ladi.",
                            ),
                            q(
                                "Quyidagi hayvonlardan qaysilari oktyabr oyidan mart oyigacha inida qishki uyquga ketadi?",
                                "Qo‘ng‘ir ayiq, ko‘k sug‘ur, tipratikan",
                                [
                                    "Ot, qo‘y, tuya",
                                    "It, mushuk, bo‘ri",
                                    "Chumchuq, musicha, qarg‘a",
                                ],
                                "Darslikning 43 va 49-betlarida ko‘k sug‘ur, qo‘ng‘ir ayiq, tipratikan va yumronqoziq qishda uxlashi ko‘rsatilgan.",
                            ),
                            q(
                                "«Tez orada butun borliq qishning oppoq va qalin ro‘moliga o‘ranadi» gapida nechta belgi bildiruvchi («qanday?») so‘z qatnashgan?",
                                "2 ta (oppoq, qalin)",
                                [
                                    "1 ta (borliq)",
                                    "3 ta (qishning, ro‘moliga, o‘ranadi)",
                                    "4 ta (tez, orada, qishning, ro‘moliga)",
                                ],
                                "Qanday ro‘moliga? — «oppoq» va «qalin» ro‘moliga (2 ta sifat).",
                            ),
                            q(
                                "Xalq tilida «sabrli va suvsizlikka chidamli» sifatiga ega deb ta’riflanadigan jonivor qaysi?",
                                "Tuya",
                                ["Tulki", "To‘tiqush", "Quyon"],
                                "Darslikning 48-betida tulki — ayyor, to‘tiqush — sergap, tuya esa sabrli va chidamli deb ko‘rsatilgan.",
                            ),
                        ],
                    },
                    {
                        "title": "Yer ostida nima bor? Narsa va shaxsni bildiruvchi so‘zlar (kim?, nima?)",
                        "summary": "«Qora oltin» (neft), foydali qazilmalar va yerosti suvlari hamda shaxs (kim?) va narsa (nima?) nomlari.",
                        "book_page": "51–59-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Yer osti — behisob xazinalar makoni. U yerda oltin, kumush, mis rudalari, toshko‘mir, tabiiy gaz, marmar, osh tuzi va neft kabi foydali qazilmalar hamda chuchuk yerosti suvlari mavjud. Yer osti boyliklarini qidirib topadigan mutaxassislar geologlar deb ataladi. Po‘lat Mo‘min «Geolog so‘zi» she’rida tog‘ jinslarini «bobma-bob o‘qiladigan kitob»ga o‘xshatadi.",
                            "Neft juda ko‘p sohalarda foyda keltirgani uchun «qora oltin» deb nom olgan. U 1500–2000 metr chuqurlikdan temir quvurlar yordamida qazib olinadi. Neftdan avtomobil va samolyotlar uchun yonilg‘i, plastmassa, sun’iy ip, sham, tish pastasi, kir yuvish vositalari hamda tibbiyot vazelini tayyorlanadi.",
                            "Ona tilimizda so‘zlarga so‘roq berishda qat’iy qoida bor: faqat insonlarga — shaxsni bildiruvchi so‘zlarga «kim?» (ko‘plikda «kimlar?») so‘rog‘i beriladi (kim? — geolog, bola; kimlar? — konchilar, bolalar). Narsalar, tabiat boyliklari, o‘simliklar va hayvonlarni bildiruvchi barcha so‘zlarga esa «nima?» (ko‘plikda «nimalar?») so‘rog‘i beriladi (nima? — oltin, neft, quduq, ayiq; nimalar? — boyliklar).",
                        ],
                        "key_rules": [
                            "Shaxsni (odamlarni) bildirgan so‘zlarga «kim?» yoki «kimlar?» deb so‘roq beramiz: bola, geolog, ustozlar.",
                            "Narsalar, tabiat hodisalari va hayvonlar nomini bildiruvchi so‘zlarga «nima?» yoki «nimalar?» deb so‘roq beramiz: neft, quvur, boyliklar.",
                            "Foydali qazilmalar cheklangan tabiat ne’mati bo‘lgani uchun ulardan tejamkorlik va oqilona foydalanish zarur.",
                        ],
                        "examples": [
                            {
                                "title": "So‘roqlar farqi (54 va 59-betlar)",
                                "text": "Kim? — neftchi, quruvchi, olim. Nima? — neft, quduq, toshko‘mir, toshbaqa. Nimalar? — qazilmalar, quvurlar.",
                            },
                            {
                                "title": "Yerosti suvlari (57-bet)",
                                "text": "Yomg‘ir va qor suvlari yerga singib yerosti suvlarini hosil qiladi; cho‘l hududlarida quduq qazib ichimlik suvi chiqariladi.",
                            },
                        ],
                        "quiz": [
                            q(
                                "Nima uchun neftni xalq tilida «qora oltin» deb atashadi?",
                                "Qora rangli suyuqlik bo‘lib, yonilg‘i va ko‘plab zarur mahsulotlar olinadigan qimmatli boylik bo‘lgani uchun",
                                [
                                    "Oltin tangalarni qoraga bo‘yashda ishlatilgani uchun",
                                    "Faqat zargarlik uzuklari yasalgani uchun",
                                    "Daryo yuzasida qalqib yurgani uchun",
                                ],
                                "Neftdan mashina va samolyot yonilg‘isi, plastmassa, dori-darmon va ro‘zg‘or buyumlari olingani bois «qora oltin» deyiladi.",
                            ),
                            q(
                                "Yer ostidagi foydali qazilma konlarini qidirib topuvchi mutaxassis kim?",
                                "Geolog",
                                ["Astronom", "Oshpaz", "Tikuvchi"],
                                "Yer qatlamlari va qazilma boyliklarni o‘rganuvchi olim va mutaxassis geolog deyiladi.",
                            ),
                            q(
                                "Quyidagi so‘zlarning qaysi biriga «nimalar?» so‘rog‘i beriladi?",
                                "boyliklar",
                                ["bolalar", "geologlar", "quruvchilar"],
                                "Bolalar, geologlar, quruvchilar shaxsni bildirib «kimlar?» so‘rog‘iga; boyliklar esa narsani bildirib «nimalar?» so‘rog‘iga javob bo‘ladi.",
                            ),
                            q(
                                "Tarkibida metall va uning birikmalari bo‘lgan tabiiy tog‘ xomashyosi nima deb ataladi?",
                                "Ruda",
                                ["Patnis", "Xazon", "Rapida"],
                                "Darslik lug‘atiga (118-bet) ko‘ra, tarkibida metall bo‘lgan tabiiy mineral xomashyo ruda deyiladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Sayohatchi qushlar. Harakatni bildiruvchi so‘zlar (nima qildi?, nima qilyapti?)",
                        "summary": "Ko‘chmanchi va o‘troq qushlar, dunyo tomonlari hamda shaxs va narsalarning harakatini bildiruvchi so‘zlar.",
                        "book_page": "60–68-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Qaldirg‘och, laylak, bulbul, zarg‘aldoq, turna va yovvoyi g‘ozlar sovuq tushishi bilan oziq topish qiyinlashgani sababli issiq janubiy o‘lkalarga (Afrika va Janubiy Osiyoga) uchib ketadi, bahorda esa yana yurtimizga qaytadi. Bunday qushlar ko‘chmanchi (sayohatchi) qushlar deyiladi. Chumchuq va musicha kabi qushlar esa qishda ham biz bilan qoladi — qorli kunlarda ularga don va uvoq sepib, inlar qurib g‘amxo‘rlik qilishimiz kerak.",
                            "Sayohatchi qushlar yo‘lini dunyoning to‘rt tomoniga qarab nekbinlik bilan topadi: bular — shimol, janub, sharq va g‘arb. Quyosh har kuni sharqdan chiqadi va g‘arbga botadi; shimolda havo sovuqroq, janubda esa issiqroq bo‘ladi.",
                            "Quddus Muhammadiyning «Qanotli do‘stlar» she’rida qushlarning jo‘shqin harakati «uchib kelar», «yozishar», «chalar», «o‘yin tushdi», «sayrab berar» kabi so‘zlar bilan tasvirlangan. Shaxs yoki narsalarning ish-harakatini ifodalovchi bunday so‘zlarga «nima qildi?», «nima qilyapti?», «nima qilmoqchi?» so‘roqlarini beramiz.",
                        ],
                        "key_rules": [
                            "Harakatni ifodalovchi so‘zlarga «nima qildi?», «nima qilyapti?», «nima qilmoqchi?» kabi so‘roqlar beriladi.",
                            "Dunyoning 4 ta asosiy tomoni bor: shimol, janub, sharq (quyosh chiqar tomon) va g‘arb (quyosh botar tomon).",
                            "Kuzda issiq o‘lkalarga uchib ketib, bahorda qaytadigan qushlar ko‘chmanchi qushlar deyiladi.",
                        ],
                        "examples": [
                            {
                                "title": "Harakat bildiruvchi so‘zlar (66-bet)",
                                "text": "Nima qildi? — uchib keldi, o‘yin tushdi. Nima qilyapti? — sayrayapti, uchib boryapti. Nima qilmoqchi? — in qurmoqchi.",
                            },
                            {
                                "title": "Oq laylak tavsifi (67-bet)",
                                "text": "Oq laylak uzun oyoqli qush bo‘lib, tumshug‘i va oyoqlari qizil, tana pati oq, qanot uchidagi patlari esa qora bo‘ladi.",
                            },
                        ],
                        "quiz": [
                            q(
                                "Quyosh har kuni dunyoning qaysi tomonidan chiqib, qaysi tomoniga botadi?",
                                "Sharqdan chiqib, g‘arbga botadi",
                                [
                                    "G‘arbdan chiqib, sharqqa botadi",
                                    "Shimoldan chiqib, janubga botadi",
                                    "Janubdan chiqib, shimolga botadi",
                                ],
                                "Darslikning 62-betida tushuntirilganidek, quyosh chiqadigan tomon sharq, botadigan tomon esa g‘arbdir.",
                            ),
                            q(
                                "«Qaldirg‘och osmonda charx urib uchdi» gapidagi harakatni bildiruvchi so‘zni toping.",
                                "uchdi",
                                ["qaldirg‘och", "osmonda", "jajji"],
                                "Qaldirg‘och nima qildi? — «uchdi» (harakatni bildiruvchi so‘z).",
                            ),
                            q(
                                "Quddus Muhammadiyning «Qushlar qishda qayda qo‘noqlar?» she’riga ko‘ra, qishda uchib ketmay qoladigan qushni va unga yordam berish yo‘lini toping.",
                                "Chumchuq — qor yog‘ganda don, uvoq sepish va in qurish kerak",
                                [
                                    "Qaldirg‘och — suv purkab turish kerak",
                                    "Laylak — qafasga solib qo‘yish kerak",
                                    "Bulbul — shoxlarini kesib tashlash kerak",
                                ],
                                "Chumchuq qishda sovuqdan qo‘rqmay qoladi, biroq yer qor bilan qoplanganda oziq topishga qiynalgani uchun don va uvoq sepib yordam beriladi.",
                            ),
                            q(
                                "Oq laylakning tashqi ko‘rinishi to‘g‘ri tasvirlangan javobni belgilang.",
                                "Tumshug‘i va oyoqlari qizil, pati oq, qanot patlari qora",
                                [
                                    "Tumshug‘i ko‘k, oyoqlari kalta va sariq, pati yashil",
                                    "Butun tanasi qop-qora, tumshug‘i oq",
                                    "Oyoqlari yashil, patlari qizil va sariq",
                                ],
                                "67-betdagi ma’lumotga ko‘ra, oq laylakning tumshug‘i va uzun oyoqlari qizil, pati oq, qanot patlari qora bo‘ladi.",
                            ),
                        ],
                    },
                ],
            },
            # -----------------------------------------------------------------
            # 4-BOB
            # -----------------------------------------------------------------
            {
                "title": "4-bob. Sog‘ tanda sog‘lom aql va Kasbim – faxrim",
                "description": (
                    "Salomatlik, foydali nonushta, tana a’zolari, hunarmandchilik va kasblar mavzulari, "
                    "bog‘lovchi so‘zlar, sanash ohangida vergul, kasb yasovchi qo‘shimchalar va kelasi zamon."
                ),
                "page_range": "69–118-betlar",
                "midterm_title": "4-bob bo‘yicha Oraliq nazorat testi",
                "midterm_description": (
                    "Imlo qoidalari, bog‘lovchilar, vergulning qo‘llanishi, kasb-hunar qo‘shimchalari "
                    "hamda 4–5-bo‘lim matnlari yuzasidan 15 daqiqalik sinov."
                ),
                "midterm_questions": [
                    q(
                        "She’r, hikoya, ertak kabi badiiy yoki ilmiy asarlarni yozgan inson nima deb ataladi?",
                        "Muallif",
                        ["Qahramon", "Jarchi", "Mirshab"],
                        "Darslikning 71-betidagi qoidaga ko‘ra, asarni yozgan odam «muallif» deyiladi.",
                    ),
                    q(
                        "Kasallik vaqtida ichilgan antibiotik doridan so‘ng tanadagi foydali bakteriyalarni tezroq tiklash uchun shifokorlar nima iste’mol qilishni maslahat beradilar?",
                        "Qatiq yoki yogurt",
                        ["Muzqaymoq va gazli suv", "Qovurilgan kartoshka", "Shirin konfetlar"],
                        "78-betdagi matnga ko‘ra, qatiq va yogurt foydali bakteriyalarga boy bo‘lib, ichak faoliyatini tez tiklaydi.",
                    ),
                    q(
                        "Odam tanasida suyaklarni birlashtirib harakatga keltiradigan va bosh miya buyrug‘ini bajaradigan nechta mushak bor?",
                        "600 dan ortiq",
                        ["20 ta", "60 ta", "100 ta"],
                        "97-betdagi matnga ko‘ra, odam tanasida 600 dan ortiq mushak mavjud bo‘lib, nafas olish va yurak urishida ham qatnashadi.",
                    ),
                    q(
                        "«Hunarning foydasi» rivoyatida qaroqchilar qo‘liga tushib qolgan savdogarning o‘g‘li qanday qilib tutqunlikdan qutuldi?",
                        "Gilam to‘qib, uning naqshlari orasiga o‘zi saqlanayotgan joy xaritasini ustalik bilan joylashtirdi",
                        [
                            "Qaroqchilarga ko‘p oltin va’da qilib qochib ketdi",
                            "Kaptar oyog‘iga xat bog‘lab otasiga uchirdi",
                            "Devor ostidan uzun yerosti yo‘li qazidi",
                        ],
                        "Mohir gilamdo‘z yigit to‘qigan gilamidagi naqshlar orasiga manzil xaritasini tushiradi va otasi shu orqali uni qutqaradi (100–101-betlar).",
                    ),
                    q(
                        "Qaysi qatorda rasm chizadigan kasb egasining nomi to‘g‘ri ko‘rsatilgan?",
                        "Rassom",
                        ["Chizuvchi", "Bo‘yoqsoz", "Suratdo‘z"],
                        "Darslikning 106-betidagi qoidaga ko‘ra, hamma so‘zga ham «-uvchi» qo‘shib bo‘lmaydi: rasm chizadigan kishini «chizuvchi» emas, «rassom» deymiz.",
                    ),
                ],
                "lessons": [
                    {
                        "title": "Bakteriya va mikroblar. Qiyin so‘zlar imlosi va bog‘lovchi so‘zlar",
                        "summary": "Ko‘zga ko‘rinmas mikroorganizmlar, ozodalik qoidalari, talaffuzi farqlanuvchi so‘zlar imlosi hamda «chunki, ammo, lekin» so‘zlari.",
                        "book_page": "69–80-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Atrofimizda va tanamizda ko‘zga ko‘rinmaydigan millionlab mitti jonzotlar — bakteriya va mikroblar yashaydi. Ularni faqat kattalashtirib ko‘rsatuvchi asbob — mikroskop yordamidagina ko‘rish mumkin. Ogden Neshning «Mikrob» she’rida uqtirilganidek, zararli mikroblar yuvilmagan qo‘l, kir buyumlar va niqobsiz yo‘talganda tarqalib, tumov hamda angina kabi kasalliklarni keltirib chiqaradi.",
                            "Biroq barcha bakteriyalar ham zararli emas! Oshqozon va ichaklarimizda yashaydigan foydali bakteriyalar ovqatni hazm qilishga ko‘maklashadi, qon va suyaklar uchun zarur K vitamini hamda hujayralar o‘sishi uchun biotin ishlab chiqaradi. Kuchli shamollaganda ichiladigan antibiotik yovuz bakteriyalar bilan birga foydali bakteriyalarni ham nobud qilgani bois, davolangach qatiq va yogurt ichib ularni qayta tiklash lozim.",
                            "Tilimizda aytilishi bilan yozilishi farq qiladigan so‘zlar bor: ularni «mikrob» («mikro‘b» emas), «million» («milyon» emas), «mikroskop» («mikrasko‘p» emas) shaklida xatosiz yozishni yodda tuting. Shuningdek, gap qismlarini o‘zaro bog‘lashda sababni tushuntirish uchun «chunki», zid fikrni bildirish uchun esa «ammo» va «lekin» so‘zlaridan foydalanamiz.",
                        ],
                        "key_rules": [
                            "Mayda, ko‘zga ko‘rinmas zarralarni kattalashtirib ko‘rsatuvchi asbob mikroskop deyiladi.",
                            "To‘g‘ri imlo: mikrob, million, mikroskop, vitamin, bakteriya, muallif.",
                            "Gapda sababni izohlash uchun «chunki», qarama-qarshi fikrni ulash uchun «ammo», «lekin» so‘zlari ishlatiladi.",
                        ],
                        "examples": [
                            {
                                "title": "Bog‘lovchi so‘zlarni qo‘llash (74-bet)",
                                "text": "«Bakteriyalar inson uchun foydali, lekin hammasi ham emas.» «Nega qatiq yoki yogurt? Chunki ular foydali bakteriyalar bilan to‘la.»",
                            },
                            {
                                "title": "She’r va muallif (70–71-betlar)",
                                "text": "«Bo‘lsang toza, ozoda, Mikrob sendan qochadi» — «Mikrob» she’rining muallifi Ogden Nesh.",
                            },
                        ],
                        "quiz": [
                            q(
                                "Ko‘z bilan ko‘rib bo‘lmaydigan mitti bakteriya va mikroblarni qaysi asbob yordamida ko‘rish mumkin?",
                                "Mikroskop",
                                ["Termometr", "Sirkul", "Kompas"],
                                "Mikroskop ko‘zga ko‘rinmas mayda zarra va organizmlarni bir necha yuz marta kattalashtirib ko‘rsatadi.",
                            ),
                            q(
                                "«Bakteriyalar inson tanasi uchun foydali, ... ularning hammasi ham foydali emas» gapidagi bo‘sh o‘ringa qaysi so‘z mos keladi?",
                                "lekin",
                                ["chunki", "shuning uchun", "ham"],
                                "Ikkinchi qism birinchi fikrni chegaralab, zid ma’no bildirgani uchun «lekin» (yoki «ammo») so‘zi qo‘yiladi.",
                            ),
                            q(
                                "Ichaklarimizda yashovchi foydali bakteriyalar tanamiz uchun qanday foydali ish bajaradi?",
                                "Ovqatni hazm qilishga yordam beradi hamda K vitamini va biotin hosil qiladi",
                                [
                                    "Angina va tumov kasalliklarini keltirib chiqaradi",
                                    "Tishlarni yemirib zararlaydi",
                                    "Tana haroratini ko‘tarib isitma chiqaradi",
                                ],
                                "73-betdagi ma’lumotga ko‘ra, ichakdagi foydali bakteriyalar ovqat hazm qilishda va K vitamini hamda biotin sintezida qatnashadi.",
                            ),
                            q(
                                "«Karimaning onasi tikuvchi, ... Karima shifokor bo‘lmoqchi» gapida mazmunan eng mos bog‘lovchi so‘zni toping.",
                                "ammo",
                                ["chunki", "shu sababli", "uchun"],
                                "Ikki xil kasb tanlovi qiyoslangani uchun «ammo» (yoki «lekin») zidlov bog‘lovchisi qo‘llanadi (116-bet).",
                            ),
                        ],
                    },
                    {
                        "title": "Foydali nonushta va tanamizni o‘rganamiz. Sanash ohangi va vergul",
                        "summary": "Sog‘lom nonushta qoidalari, tana a’zolari va ko‘chma ma’noli iboralar hamda sanash ohangida vergulning ishlatilishi.",
                        "book_page": "81–97-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "«Nonushtaga „5“ baho!» matnida tushuntirilishicha, ertalabki nonushta salomatlik va a’lo o‘qishning muhim garovidir. Uyqudan kamida yarim soat ertaroq turib badantarbiya qilsak, tana a’zolari uyg‘onib ishtaha ochiladi. Nonushta qilmay kelgan o‘quvchining miyasi och qorin bilan band bo‘lib, darsni yaxshi tahlil qila olmaydi; kechasi to‘q qoringa uxlash ham oshqozonga zarar yetkazadi.",
                            "Po‘lat Mo‘minning «Ibn Sino ulashar davo» she’rida sut, tuxum, oshko‘kat, olma («mevalar shohi») hamda yurakka quvvat beruvchi bargak (danagi olib quritilgan o‘rik) va turshak maqtaladi. Farid Usmonning «Shamol nega shamollamas?» she’ri ko‘p harakat va sport shamollashdan asrashini, «Yo‘qolgan quloq» she’ri esa kattalar gapiga quloq solmaydigan sho‘x bolalarga nisbatan ko‘chma ma’noda «quloqsiz» deyilishini eslatadi.",
                            "Yozuvda bir xil so‘roqqa javob bo‘lib, ketma-ket sanash ohangi bilan o‘qiladigan so‘zlar orasiga vergul (,) qo‘yiladi. Oxirgi ikki so‘z orasida «va» bog‘lovchisi kelsa, «va»dan oldin vergul qo‘yilmaydi: «Nonushtada sut mahsulotlari, yong‘oq, mayiz va ho‘l mevalardan ko‘p-ko‘p yeyishni odat qiling.»",
                        ],
                        "key_rules": [
                            "Gapda sanash ohangi bilan o‘qiladigan so‘zlar orasiga vergul (,) qo‘yiladi; «va» so‘zidan oldin vergul qo‘yilmaydi.",
                            "Kechasi to‘q qoringa uxlash va ertalab nonushta qilmaslik oshqozonni kasal qiladi.",
                            "Lug‘at: «bargak» — danagi olib quritilgan o‘rik; «sihat» — tan sog‘ligi; «xasta» — kasal.",
                        ],
                        "examples": [
                            {
                                "title": "Sanash ohangi va vergul (85-bet)",
                                "text": "«Maktabimizda suzish, kurash, gimnastika, shaxmat to‘garaklari bor.» «Dasturxonga non, sariyog‘, asal va murabbo qo‘yildi.»",
                            },
                            {
                                "title": "Tana qismlari lug‘ati (90-bet)",
                                "text": "Bosh qismi: peshona, qosh, ko‘z, burun, iyak; qo‘l qismi: yelka, tirsak, bilak, kaft, barmoq; oyoq qismi: son, tizza, boldir, to‘piq, tovon.",
                            },
                        ],
                        "quiz": [
                            q(
                                "«Nonushtada sut mahsulotlari, yong‘oq, mayiz va ho‘l mevalardan yeyish foydali» gapida vergullar nima uchun qo‘yilgan?",
                                "Bir xil so‘roqqa javob bo‘luvchi so‘zlar sanash ohangi bilan aytilgani uchun",
                                [
                                    "Gapda savol so‘ralgani uchun",
                                    "Har bir so‘z yangi gap bo‘lgani uchun",
                                    "Atoqli otlar qatnashgani uchun",
                                ],
                                "Sanash ohangi bilan ketma-ket kelgan uyushiq so‘zlar yozuvda bir-biridan vergul bilan ajratiladi.",
                            ),
                            q(
                                "Po‘lat Mo‘minning «Ibn Sino ulashar davo» she’rida yurakka quvvat beruvchi ne’mat sifatida nima tilga olingan?",
                                "Bargak va turshak",
                                ["Muz va qor", "Tuz va murch", "Qahva va choy"],
                                "She’rda (87-bet): «Yurakka kerak Bargak va turshak» deyilgan (bargak — danaksiz quritilgan o‘rik).",
                            ),
                            q(
                                "«Nonushtaga „5“ baho!» matniga ko‘ra, oshqozonni qaysi zararli odatlar kasal qiladi?",
                                "Kechasi uyqudan oldin to‘yib ovqatlanish va ertalab nonushta qilmaslik",
                                [
                                    "Ertalab yarim soat vaqtliroq uyg‘onish",
                                    "Nonushtada ho‘l meva va yong‘oq yeyish",
                                    "Ovqatni shoshilmasdan me’yorida yeyish",
                                ],
                                "84-betda ta’kidlanganidek, kechqurun to‘q qoringa uxlash ham, nonushtani qoldirish ham oshqozonga zarar yetkazadi.",
                            ),
                            q(
                                "Quyidagi tana a’zolaridan qaysilari faqat qo‘l qismiga tegishli?",
                                "Yelka, tirsak, bilak, kaft, barmoq",
                                [
                                    "Son, tizza, boldir, to‘piq, tovon",
                                    "Peshona, qosh, ko‘z, burun, iyak",
                                    "Bo‘yin, bel, tovon, tizza",
                                ],
                                "90-betdagi sxemaga ko‘ra, yelka, tirsak, bilak, kaft va barmoq qo‘l qismlari; son, tizza, boldir, to‘piq va tovon esa oyoq qismlaridir.",
                            ),
                        ],
                    },
                    {
                        "title": "Hunar – hunardan unar va Kasblar. Kasb qo‘shimchalari hamda kelasi zamon",
                        "summary": "Milliy hunarmandchilik, rivoyat janri, kasb-hunar yasovchi qo‘shimchalar hamda kelgusida bajariladigan harakat ifodasi.",
                        "book_page": "98–118-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "O‘zbekiston qadimdan o‘z hunarmandlari bilan mashhur: Rishton kulolchiligi, Chust pichoqchiligi va do‘ppido‘zligi, Marg‘ilon ipakchiligi, Buxoro zargarligi va Xiva yog‘och o‘ymakorligi dunyo sayyohlarini hayratga soladi. Xalqimizda og‘izdan og‘izga o‘tib keladigan, qisman tarixiy hayotga asoslangan ibratli hikoyalar rivoyat deyiladi; «Hunarning foydasi» rivoyati va «Bir yigitga qirq hunar oz» maqoli hunarning bebaho boylik ekanini uqtiradi.",
                            "Tilimizda kasb va hunar egalari nomini yasovchi bir qator unumli qo‘shimchalar mavjud: «-chi» (temirchi, ishchi), «-do‘z» (gilamdo‘z, do‘ppido‘z), «-soz» (soatsoz), «-kor» (shifokor, binokor), «-paz» (oshpaz) hamda «-uvchi» (qur + uvchi = quruvchi, tik + uvchi = tikuvchi, uch + uvchi = uchuvchi). Ammo bu qo‘shimchalarni to‘g‘ri tanlash zarur: non yopuvchini novvoy, rasm chizuvchini esa rassom deymiz.",
                            "Shuningdek, harakatning qachon bajarilishiga e’tibor bering: «Men olma teryapman» desak, harakat hozir davom etayotganini bildiradi. Harakatni bildirgan so‘zga «-a» yoki «-y» qo‘shimchasini qo‘shsak («Men ertaga olma teraman», «Kechki payt kitob o‘qiyman»), shu harakat kelgusida bajarilishini anglatadi.",
                        ],
                        "key_rules": [
                            "Kasb-hunar yasovchi qo‘shimchalar: -chi, -do‘z, -soz, -kor, -paz, -uvchi (temirchi, gilamdo‘z, soatsoz, shifokor, oshpaz, tikuvchi).",
                            "Rivoyat — og‘izdan og‘izga o‘tib keladigan, qisman tarixiy haqiqatga asoslangan ibratli hikoya.",
                            "Harakat bildiruvchi so‘zga «-a», «-y» qo‘shimchalarini qo‘shish orqali kelgusida bajariladigan harakat ifodalanadi (teraman, o‘qiyman, yasayman).",
                        ],
                        "examples": [
                            {
                                "title": "Kasb nomlarini hosil qilish (99, 104, 106-betlar)",
                                "text": "soat + soz = soatsoz, do‘ppi + do‘z = do‘ppido‘z, shifo + kor = shifokor, bino + kor = binokor, qur + uvchi = quruvchi.",
                            },
                            {
                                "title": "Hozirgi va kelasi zamon qiyosi (114-bet)",
                                "text": "Hozir: «Men qushlarga in yasayapman.» Kelgusida: «Men ertaga qushlarga in yasayman.»",
                            },
                        ],
                        "quiz": [
                            q(
                                "Sopol va loydan ko‘za, kosa, lagan kabi buyumlar yasaydigan hunarmand qanday ataladi?",
                                "Kulol",
                                ["Zargar", "Duradgor", "Chevar"],
                                "Loydan sopol idishlar yasovchi usta — kulol; oltin-kumush ustasi — zargar; yog‘och ustasi — duradgor; tikuvchi — chevar.",
                            ),
                            q(
                                "«Soat», «gilam», «shifo» so‘zlaridan kasb-hunar nomi yasash uchun qo‘shimchalar to‘g‘ri moslashtirilgan qatorni toping.",
                                "soatsoz, gilamdo‘z, shifokor",
                                [
                                    "soatdo‘z, gilamkor, shifosoz",
                                    "soatpaz, gilamsoz, shifodo‘z",
                                    "soatkor, gilampaz, shifochi",
                                ],
                                "Til me’yoriga ko‘ra: soat + soz = soatsoz, gilam + do‘z = gilamdo‘z, shifo + kor = shifokor.",
                            ),
                            q(
                                "«Kundaligimdagi „2“» hikoyasida o‘qituvchi nima uchun o‘zining 2-sinfdagi kundaligidan «2» baho tushgan varaqni yirtib tashlamagan?",
                                "Inson rostgo‘y bo‘lishi, o‘z xatosini tan olib to‘g‘rilashni o‘rganishi kerakligi uchun",
                                [
                                    "Qaychi va yelim topa olmagani uchun",
                                    "«2» bahoni eng a’lo baho deb o‘ylagani uchun",
                                    "Kundalik boshqa o‘quvchiniki bo‘lgani uchun",
                                ],
                                "108-betdagi matnda ustoz rostgo‘ylik va kamchilikni tan olib tuzatish insonga to‘siqlarni yengishda kuch berishini ta’kidlaydi.",
                            ),
                            q(
                                "«Men uy vazifalarimni bajaryapman» gapini harakat ertaga bajariladigan ma’noga qanday o‘zgartiramiz?",
                                "Men ertaga uy vazifalarimni bajaraman.",
                                [
                                    "Men kecha uy vazifalarimni bajardim.",
                                    "Men hozir uy vazifalarimni bajaryapman.",
                                    "Uy vazifalari juda qiziqarli ekan.",
                                ],
                                "114-betdagi qoidaga ko‘ra, fe’lga «-a» qo‘shimchasi qo‘shilsa («bajaraman»), harakat kelgusida bajarilishini bildiradi.",
                            ),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "grade_number": 2,
        "name": "Tabiiy fanlar",
        "slug": "2-sinf-tabiiy-fanlar",
        "icon": "leaf",
        "color": "#059669",
        "description": "2-sinf «Tabiiy fanlar» darsligi (1–12-boblar) asosida tirik tabiat, odam, sayyoramiz, Quyosh sistemasi, ob-havo, energiya va magnit hodisalari.",
        "pdf_source": "2-sinf/Tabiiy fan_2_31,08,21min.pdf",
        "chapters": [
            {
                "title": "1-bo‘lim. Tabiat, o‘simliklar va hayvonlar olami",
                "description": "Ilmiy kuzatish va tajriba, tirik va jonsiz tabiat, o‘simlik organlari va hayot sikli hamda hayvonlar xilmaxilligi.",
                "page_range": "5–32-betlar",
                "lessons": [
                    {
                        "title": "Men izlanuvchiman! Tirik organizmlar va jonsiz tabiat",
                        "summary": "Tajriba o‘tkazish bosqichlari hamda tirik organizmlarning jonsiz tabiatdan farqlari.",
                        "book_page": "6–12-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Yosh tadqiqotchi tabiat sirlarini kuzatish va tajriba orqali o‘rganadi. Darslikning 6-betiga ko‘ra, tajriba o‘tkazish 6 bosqichda boradi: muammoni aniqlash, kerakli jihozlarni tayyorlash, reja tuzish, tajribani o‘tkazish, natijani qayd etish va xulosa chiqarish. Masalan, oq gulni rangli suvga solsak, poya orqali suv ko‘tarilib gul yaproqlarini bo‘yaydi.",
                            "Atrofimizdagi tabiat ikki guruhga bo‘linadi: tirik tabiat (o‘simlik, hayvon, zamburug‘, bakteriya va odam) hamda jonsiz tabiat (Quyosh, suv, havo, tosh, tuproq).",
                            "Tirik organizmlar nafas oladi, oziqlanadi, o‘sadi, rivojlanadi, harakatlanadi va o‘zidan nasl qoldiradi. Jonsiz tabiat jismlari esa o‘smaydi va oziqlanmaydi, biroq tirik organizmlar hayoti uchun suv, havo va yorug‘lik juda zarurdir.",
                        ],
                        "key_rules": [
                            "Tajriba bosqichlari: muammo -> jihozlar -> reja -> tajriba -> natijani qayd etish -> xulosa.",
                            "Tirik organizmlar: o‘simliklar, hayvonlar, zamburug‘lar, bakteriyalar va inson.",
                            "Jonsiz tabiat jismlari: suv, havo, tosh, qum, Quyosh, Oy.",
                        ],
                        "examples": [
                            {"title": "Rangli gul tajribasi (8-bet)", "text": "Oq gul poyasi rangli eritmaga solinsa, suyuqlik naychalar orqali gulbarglargacha ko‘tariladi."},
                            {"title": "Ajratish mashqi (12-bet)", "text": "Archa, quyon, qo‘ziqorin — tirik organizmlar; xarsangtosh, bulut, daryo suvi — jonsiz tabiat."},
                        ],
                        "quiz": [
                            q(
                                "Quyidagi qatorlarning qaysi birida faqat TIRIK organizmlar berilgan?",
                                "O‘simlik, hayvon, zamburug‘ va bakteriyalar",
                                ["Tosh, suv, havo va qum", "Quyosh, bulut, tog‘ va muz", "Stol, qalam, oyna va chizg‘ich"],
                                "10-betga ko‘ra, o‘simlik, hayvon, zamburug‘ va bakteriyalar tirik organizmlardir.",
                            ),
                            q(
                                "Ilmiy tajriba o‘tkazishning yakuniy bosqichi nima?",
                                "Natijalarni tahlil qilib xulosa chiqarish",
                                ["Faqat jihozlarni stolga terib qo‘yish", "Muammoni unutib yuborish", "Tajribani boshlamasdan to‘xtatish"],
                                "6-betdagi tartibga ko‘ra, tajriba natijalari qayd etilgach, yakunda xulosa qilinadi.",
                            ),
                            q(
                                "Oq gulni ko‘k rangli eritma quyilgan idishga solib qo‘ysak qanday hodisa kuzatiladi?",
                                "Eritma poya bo‘ylab ko‘tarilib, oq gulbarglar ko‘k tusga kiradi",
                                ["Gul toshga aylanib qoladi", "Idishdagi suv zumda muzlab qoladi", "Gul ildiz otib daraxtga aylanadi"],
                                "8-betdagi amaliy mashg‘ulot suv va erigan moddalarning poya orqali ko‘tarilishini isbotlaydi.",
                            ),
                        ],
                    },
                    {
                        "title": "O‘simliklarning xilmaxilligi, organlari va hayot sikli",
                        "summary": "Daraxt, buta va o‘tlar; ildiz, poya, barg, gul, meva va urug‘ hamda urug‘dan unib chiqish.",
                        "book_page": "14–24-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "O‘simliklar tashqi tuzilishiga ko‘ra uch guruhga bo‘linadi: daraxtlar (bitta yo‘g‘on yog‘ochlashgan tanali, ko‘p yillik; kesimida yillik halqalari bo‘ladi), butalar (bir nechta yog‘ochlashgan poyali, shox-shabbali ko‘p yillik) va o‘tlar (yumshoq yashil poyali).",
                            "Gulli o‘simlikning asosiy organlari: ildiz (suv va minerallarni shimadi), poya (moddalarni o‘tkazadi va tutib turadi), barg (yorug‘lik va karbonat angidrid yordamida oziq hosil qiladi), gul (ko‘payish organi), meva va urug‘ (urug‘ni himoya qiladi va yangi o‘simlik beradi).",
                            "O‘simlikning hayot sikli urug‘dan boshlanadi: urug‘ -> maysa -> nihol -> voyaga yetgan o‘simlik -> gul -> meva va yangi urug‘. Urug‘ tashqi urug‘ po‘sti, oziq zaxirasiga ega urug‘palla hamda murtakdan tuzilgan.",
                        ],
                        "key_rules": [
                            "Daraxt tanasining ko‘ndalang kesimidagi yillik halqalar soniga qarab daraxt yoshini aniqlash mumkin.",
                            "Barglar quyosh nuri va karbonat angidrid ishtirokida oziq modda hosil qiladi.",
                            "O‘simlik hayot sikli: urug‘ -> maysa -> nihol -> katta o‘simlik -> gul -> meva (urug‘).",
                        ],
                        "examples": [
                            {"title": "O‘simlik guruhlari (14–15-betlar)", "text": "Chinor va olma — daraxt; atirgul va na’matak — buta; qoqio‘t va bug‘doy — o‘t o‘simlik."},
                            {"title": "Loviya urug‘i tajribasi (20–22-betlar)", "text": "Urug‘ unib chiqishi uchun namlik (suv), havo va iliq harorat zarur."},
                        ],
                        "quiz": [
                            q(
                                "Bir nechta yog‘ochlashgan poyaga ega bo‘lgan shox-shabbali ko‘p yillik o‘simlik turi nima deyiladi?",
                                "Buta",
                                ["O‘t", "Zamburug‘", "Suvo‘t"],
                                "15-betga ko‘ra, buta bir nechta yog‘ochlashgan poyali, shox-shabbali ko‘p yillik o‘simlikdir.",
                            ),
                            q(
                                "Daraxt poyasining ko‘ndalang kesimidagi halqasimon chiziqlar nimani bildiradi?",
                                "Yillik halqalarni (daraxtning yoshini)",
                                ["Daraxt mevasining ta’mini", "Barglar sonini", "Ildizning rangini"],
                                "14-betga ko‘ra, poya kesimidagi halqalar yillik halqalar bo‘lib, daraxt necha yoshda ekanini ko‘rsatadi.",
                            ),
                            q(
                                "Urug‘ni tashqi noqulay ta’sirlardan qaysi qismi himoya qiladi?",
                                "Urug‘ po‘sti",
                                ["Gulbarg", "Yillik halqa", "Barg bandi"],
                                "21-betga ko‘ra, urug‘ po‘sti urug‘ni tashqi ta’sirlardan himoya qiladi, urug‘pallada esa oziq saqlanadi.",
                            ),
                        ],
                    },
                    {
                        "title": "Hayvonlarning xilmaxilligi va oziqlanishi",
                        "summary": "Umurtqali va umurtqasiz hayvonlar, baliq, qush, sutemizuvchi va hasharotlar hamda oziq zanjiri.",
                        "book_page": "25–32-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Hayvonot olami ichki skeleti (umurtqa pog‘onasi) bor-yo‘qligiga ko‘ra ikki katta guruhga ajratiladi: umurtqasiz hayvonlar (asalari, kapalak, chumoli kabi hasharotlar, chuvalchanglar) va umurtqali hayvonlar (baliqlar, amfibiyalar, sudralib yuruvchilar, qushlar va sutemizuvchilar).",
                            "Har bir guruhning o‘ziga xos belgilari bor: baliqlar (masalan, losos) tanasi tangachalar bilan qoplangan, jabra orqali nafas oladi va suzgichlari bilan suzadi; qushlar (chittak, laylak) tanasi pat bilan qoplangan; sutemizuvchilar (yo‘lbars, sigir, quyon) bolalarini sut bilan boqadi.",
                            "Oziqlanishiga ko‘ra hayvonlar o‘txo‘r (kiyik, quyon), yirtqich/go‘shtxo‘r (bo‘ri, burgut, yo‘lbars) va hammaxo‘r (ayiq, tipratikan) bo‘ladi. Tabiatda tirik mavjudotlar oziq zanjiri orqali bog‘langan: masalan, o‘simlik -> chigirtka -> qurbaqa -> ilon -> burgut.",
                        ],
                        "key_rules": [
                            "Umurtqasiz hayvonlarda umurtqa pog‘onasi bo‘lmaydi (masalan: asalari, kapalak, chigirtka).",
                            "Umurtqali hayvonlarga baliqlar, qushlar, sutemizuvchilar va sudralib yuruvchilar kiradi.",
                            "Oziq zanjiri har doim quyosh nuri yordamida oziq hosil qiluvchi yashil o‘simlikdan boshlanadi.",
                        ],
                        "examples": [
                            {"title": "Baliq tuzilishi (27-bet)", "text": "Losos balig‘i suvdagi kislorod bilan jabralari yordamida nafas oladi."},
                            {"title": "Oziq zanjiri (31–32-betlar)", "text": "Maysa -> chigirtka -> kaltakesak -> lochin."},
                        ],
                        "quiz": [
                            q(
                                "Baliqlar suv ostida qaysi a’zosi yordamida nafas oladi?",
                                "Jabralari yordamida",
                                ["Qanot patlari yordamida", "O‘pkasi va burni bilan", "Barglari yordamida"],
                                "27-betga ko‘ra, baliqlar jabralari yordamida nafas oladi va suzgichlari yordamida suzadi.",
                            ),
                            q(
                                "Quyidagi hayvonlardan qaysi biri UMURTQASIZ hayvonlar guruhiga kiradi?",
                                "Asalari",
                                ["Yo‘lbars", "Losos balig‘i", "Chittak qushi"],
                                "28-betga ko‘ra, asalari hasharot bo‘lib, umurtqasiz hayvonlar qatoriga kiradi.",
                            ),
                            q(
                                "To‘g‘ri tuzilgan oziq zanjirini belgilang.",
                                "O‘simlik -> chigirtka -> baqa -> burgut",
                                ["Burgut -> tosh -> o‘simlik -> suv", "Chigirtka -> quyosh -> maysa -> qum", "Baqa -> o‘simlik -> bo‘ri -> maysa"],
                                "31–32-betlarga ko‘ra, oziq zanjiri o‘simlikdan boshlanib, o‘txo‘r va yirtqich hayvonlarga ulanadi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "1-bo‘lim bo‘yicha Oraliq nazorat testi: Tirik tabiat",
                "midterm_description": "Tirik va jonsiz tabiat, o‘simlik organlari va hayvonot dunyosi bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "O‘simlikning qaysi organi guldan keyin hosil bo‘lib, urug‘ni himoya qiladi?",
                        "Meva",
                        ["Ildiz", "Po‘stloq", "Tikan"],
                        "16-betga ko‘ra, gul ko‘payishga xizmat qiladi, meva esa urug‘ni himoya qiladi va tarqalishiga ko‘maklashadi.",
                    ),
                    q(
                        "O‘simlik hayot siklining to‘g‘ri ketma-ketligini ko‘rsating.",
                        "Urug‘ -> maysa -> nihol -> voyaga yetgan o‘simlik -> gul -> meva",
                        ["Meva -> ildiz -> tosh -> maysa -> urug‘", "Gul -> urug‘ -> maysa -> qor -> nihol", "Daraxt -> maysa -> urug‘ -> barg"],
                        "18–19-betlarda o‘simlikning urug‘dan boshlanib meva va yangi urug‘ hosil qilishgacha bo‘lgan hayot sikli berilgan.",
                    ),
                    q(
                        "Bolalarini sut bilan boqadigan umurtqali hayvonni toping.",
                        "Yo‘lbars",
                        ["Asalari", "Losos", "Chigirtka"],
                        "26-betga ko‘ra, yo‘lbars sutemizuvchi umurtqali hayvondir.",
                    ),
                    q(
                        "O‘simlik barglari oziq modda hosil qilishi uchun quyosh yorug‘ligi bilan birga havodan nimani yutadi?",
                        "Karbonat angidrid gazini",
                        ["Osh tuzini", "Temir qirindisini", "Qum zarralarini"],
                        "17-betga ko‘ra, o‘simliklar yorug‘lik va karbonat angidrid yordamida oziq moddalar hosil qiladi.",
                    ),
                ],
            },
            {
                "title": "2-bo‘lim. Odam, yashash joylari va bizning sayyora",
                "description": "Odam organlari va sog‘lom turmush, tabiiy yashash muhitlari, Yer yuzasi, vulqon, zilzila va suv havzalari.",
                "page_range": "33–62-betlar",
                "lessons": [
                    {
                        "title": "Odamning tana qismlari va sog‘lom turmush tarzi",
                        "summary": "Ichki organlar vazifasi, shaxsiy gigiyena hamda foydali oziq moddalar.",
                        "book_page": "34–40-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Odam tanasi tashqi qismlar (bosh, bo‘yin, gavda, qo‘l va oyoqlar) hamda muhim ichki organlardan tuzilgan. Bosh miya fikrlash, harakat va sezgilarni boshqaradi; yurak qonni tana bo‘ylab haydaydi; o‘pkalar nafas olish orqali havodan kislorod qabul qiladi; oshqozon ovqatni hazm qiladi; jigar esa qonni zararli moddalardan tozalaydi.",
                            "Tanamiz va yashash joyimizni ozoda saqlash shaxsiy gigiyena deyiladi. Shaxsiy gigiyena buyumlari (tish cho‘tkasi, sochiq, taroq) har bir kishida alohida bo‘lishi kerak.",
                            "Sog‘lom o‘sish uchun to‘g‘ri ovqatlanish muhim: yog‘ va uglevodlar tanamizga harakat uchun energiya beradi, oqsillar tana o‘sishini ta’minlaydi, meva-sabzavotlardagi vitamin va minerallar esa kasalliklardan himoya qiladi.",
                        ],
                        "key_rules": [
                            "Bosh miya — boshqaruv markazi; O‘pkalar — nafas olish organi; Jigar — qonni zararli moddalardan tozalovchi organ.",
                            "Shaxsiy gigiyena — tana, tish, soch, tirnoq va xonadonni ozoda tutish qoidalari.",
                            "Yog‘ va uglevodlar organizmga energiya beradi, vitamin va minerallar sog‘lom rivojlanish uchun zarur.",
                        ],
                        "examples": [
                            {"title": "Gigiyena buyumlari (40-bet)", "text": "Tish cho‘tkasi, sovun, shaxsiy sochiq va taroq — kundalik gigiyena vositalaridir."},
                            {"title": "Foydali taomnoma (38–39-betlar)", "text": "Bo‘tqa va non — uglevod manbai; meva va sabzavotlar — vitaminlar xazinasi."},
                        ],
                        "quiz": [
                            q(
                                "Odamning fikrlashi, harakati va sezgilarini qaysi ichki organ boshqaradi?",
                                "Bosh miya",
                                ["Oshqozon", "O‘pka", "Tizza"],
                                "35-betga ko‘ra, bosh miya harakat, fikrlash va sezgilarni boshqaradi.",
                            ),
                            q(
                                "Qonni zararli moddalardan tozalash vazifasini qaysi organ bajaradi?",
                                "Jigar",
                                ["Tish", "Barmoq", "Quloq"],
                                "35-betdagi ma’lumotga ko‘ra, jigar qonni zararli moddalardan tozalaydi.",
                            ),
                            q(
                                "Oziq-ovqat tarkibidagi qaysi moddalar tanamizga harakatlanish uchun asosiy energiya beradi?",
                                "Yog‘ va uglevodlar",
                                ["Tosh va qumlar", "Faqat tuz", "Plastmassa"],
                                "38-betga ko‘ra, yog‘ va uglevodlar tanamizga energiya beradi.",
                            ),
                        ],
                    },
                    {
                        "title": "Yashash joylari: cho‘l, o‘rmon, tog‘ va suvdagi hayot",
                        "summary": "Turli tabiiy muhitlar va o‘simlik-hayvonlarning yashash joyiga moslashishi.",
                        "book_page": "41–52-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Har bir tirik organizm o‘zi yashaydigan tabiiy muhitga moslashgan. Cho‘llarda yoz issiq va suv kam bo‘lgani uchun saksovul, yantoq va isiriq kabi o‘simliklarning ildizi juda uzun, barglari esa mayda yoki tikansimon bo‘ladi; u yerda tuya, echkemar va toshbaqa yashaydi.",
                            "O‘rmonlar daraxt, buta va o‘tlar zich o‘sadigan maskandir. Yurtimizdagi daryo bo‘ylarida to‘qay o‘rmonlari, balandliklarda esa tog‘ o‘rmonlari uchraydi. Cho‘llarda qum ko‘chishini to‘xtatish uchun saksovuldan cho‘l o‘rmonlari barpo etiladi.",
                            "Tog‘lar — tabiiy ravishda hosil bo‘lgan ulkan balandliklar bo‘lib, u yerda archa, tog‘ echkisi va qor qoploni uchraydi. Suv muhitida esa nilufar, suvo‘tlar, baliqlar va baqalar hayot kechiradi.",
                        ],
                        "key_rules": [
                            "Cho‘l o‘simliklari: saksovul, yantoq, isiriq (qurg‘oqchilikka chidamli, uzun ildizli).",
                            "To‘qay o‘rmonlari daryo bo‘ylarida joylashadi; tog‘lar — tabiiy ravishda ko‘tarilgan ulkan balandliklardir.",
                            "O‘simlik barglari yashash joyiga qarab farqlanadi: cho‘lda mayda/tikanli, sersuv joyda yirik yaproqli.",
                        ],
                        "examples": [
                            {"title": "Moslashish misoli (50–51-betlar)", "text": "Kaktus va yantoqning barglari tikanga aylangani suvning kam bug‘lanishiga yordam beradi."},
                            {"title": "Hayvonlar makoni", "text": "Tuya — cho‘lda, qor qoploni — tog‘da, sazan balig‘i — suvda yashaydi."},
                        ],
                        "quiz": [
                            q(
                                "Daryo bo‘ylarida o‘tlar, butalar va daraxtlar zich o‘sadigan o‘rmon turi qanday ataladi?",
                                "To‘qay o‘rmonlari",
                                ["Muzlik cho‘llari", "Qum barxanlari", "Suv omborlari"],
                                "44-betga ko‘ra, to‘qay o‘rmonlari daryo bo‘ylarida uchraydi.",
                            ),
                            q(
                                "Quyidagi o‘simliklarning qaysilari cho‘l sharoitida o‘sishga moslashgan?",
                                "Saksovul, yantoq va isiriq",
                                ["Nilufar va suvo‘tlar", "Banan va kokos palmasi", "Dengiz karami"],
                                "43-betda saksovul, isiriq va yantoq cho‘l o‘simliklari sifatida keltirilgan.",
                            ),
                            q(
                                "Tabiiy ravishda hosil bo‘lgan ulkan balandliklar nima deb ataladi?",
                                "Tog‘lar",
                                ["Ko‘lmaklar", "Tekisliklar", "Quvurlar"],
                                "46-betdagi ta’rifga ko‘ra, tog‘lar tabiiy ravishda hosil bo‘lgan ulkan balandliklardir.",
                            ),
                        ],
                    },
                    {
                        "title": "Bizning sayyora: vulqonlar, zilzila va suv havzalari",
                        "summary": "Yer yuzasining o‘zgarishi, zilzila vaqtida xavfsiz harakat hamda tabiiy va sun’iy suv havzalari.",
                        "book_page": "53–62-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Yer yuzasi tekislik, qir va baland tog‘lardan iborat bo‘lib, ichki kuchlar ta’sirida o‘zgarib turadi: vulqon otilganda Yer qa’ridan qaynoq modda va kul otilib chiqadi, zilzila ro‘y berganda esa yer qisqa vaqt tebranadi.",
                            "Zilzila paytida vahimaga tushmaslik, liftdan va zinadan yugurib tushmaslik, deraza oynalaridan uzoqlashib, mustahkam stol tagiga yoki xonaning asosiy tayanch devori burchagiga turish, tebranish to‘xtagach esa tartib bilan ochiq joyga chiqish zarur.",
                            "Sayyoramizdagi suv havzalariga okean, dengiz, daryo, ko‘l va suv omborlari kiradi. Okeanlar — eng ulkan sho‘r suvli havzalardir. Suv omborlari esa inson tomonidan suv yig‘ish uchun barpo etilgan sun’iy havzadir.",
                        ],
                        "key_rules": [
                            "Zilzila vaqtida liftdan foydalanish va deraza yonida turish qat’iyan man etiladi!",
                            "Okeanlar — Yer yuzidagi eng katta sho‘r suvli tabiiy suv havzalaridir.",
                            "Daryo va ko‘l — tabiiy chuchuk suv manbalari; suv ombori — inson bunyod etgan sun’iy suv havzasi.",
                        ],
                        "examples": [
                            {"title": "Yer va suv ulushi (58-bet)", "text": "Olmani teng 3 bo‘lakka bo‘lsak, taxminan 2 bo‘lagi suvga, 1 bo‘lagi quruqlikka to‘g‘ri keladi."},
                            {"title": "Xavfsizlik mashqi (56–57-betlar)", "text": "Bino ichida zilzila boshlansa, boshni qo‘l yoki kitob bilan himoyalab, mustahkam parta tagiga kiriladi."},
                        ],
                        "quiz": [
                            q(
                                "Yer yuzidagi eng katta suv havzalari nima deb ataladi?",
                                "Okeanlar",
                                ["Suv omborlari", "Ko‘lmaklar", "Anhorlar"],
                                "58-betga ko‘ra, okeanlar Yer yuzidagi eng katta suv havzalaridir.",
                            ),
                            q(
                                "Quyidagi suv havzalaridan qaysi biri INSON tomonidan bunyod etilgan?",
                                "Suv ombori",
                                ["Okean", "Dengiz", "Tabiiy tog‘ ko‘li"],
                                "60–61-betlarga ko‘ra, suv ombori suv zaxirasini to‘plash uchun inson tomonidan quriladi.",
                            ),
                            q(
                                "Zilzila sodir bo‘layotgan vaqtda ko‘p qavatli bino ichida NIMA QILISH MUMKIN EMAS?",
                                "Liftga kirish va deraza oynasi oldida turish",
                                ["Mustahkam parta yoki stol ostiga kirib boshni himoyalash", "Xotirjamlikni saqlash", "Tebranish tugagach ustoz boshchiligida hovliga chiqish"],
                                "56–62-betlarga ko‘ra, zilzila vaqtida liftda qolib ketish va singan oynadan jarohatlanish xavfi bor.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "2-bo‘lim bo‘yicha Oraliq nazorat testi: Odam va Yer yuzasi",
                "midterm_description": "Odam tanasi, yashash joylari, zilzila xavfsizligi va suv havzalari yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Nafas olish jarayonida havodan kislorodni qabul qiluvchi organ qaysi?",
                        "O‘pkalar",
                        ["Oshqozon", "Tirsak", "Tizza"],
                        "35-betga ko‘ra, o‘pkalar havodan kislorod qabul qilib, nafas olishda ishtirok etadi.",
                    ),
                    q(
                        "Nima uchun okean va dengiz suvini to‘g‘ridan to‘g‘ri ichish mumkin emas?",
                        "Tarkibida tuz ko‘p bo‘lib, suvi sho‘r bo‘lgani uchun",
                        ["Suvi qattiq toshdan iborat bo‘lgani uchun", "Rangi qizil bo‘lgani uchun", "U yerda umuman suv yo‘qligi uchun"],
                        "58–61-betlardagi tajribada ko‘rsatilganidek, okean va dengiz suvi sho‘r bo‘ladi.",
                    ),
                    q(
                        "Cho‘lda qum ko‘chishini to‘xtatish uchun asosan qaysi o‘simlikdan cho‘l o‘rmonlari barpo qilinadi?",
                        "Saksovuldan",
                        ["Atirguldan", "Qulupnaydan", "Nilufardan"],
                        "43–45-betlarga ko‘ra, uzun ildizli saksovul cho‘l qumlarini mustahkam ushlab turadi.",
                    ),
                    q(
                        "Organizmning sog‘lom o‘sishi va kasalliklarga chidamli bo‘lishi uchun meva-sabzavotlardagi qaysi moddalar zarur?",
                        "Vitamin va minerallar",
                        ["Qum va ohak", "Tutun va chang", "Siyoh va bo‘yoq"],
                        "39-betga ko‘ra, organizm o‘sishi va rivojlanishi uchun vitamin va minerallar zarur.",
                    ),
                ],
            },
            {
                "title": "3-bo‘lim. Ob-havo, tabiiy boyliklar, Quyosh sistemasi va fasllar",
                "description": "Harorat va iqlim, foydali qazilmalar va tuproq, Quyosh sistemasi, kun-tun va yil fasllari almashinuvi.",
                "page_range": "63–94-betlar",
                "lessons": [
                    {
                        "title": "Ob-havo, haroratni o‘lchash hamda issiq va sovuq o‘lkalar",
                        "summary": "Termometr, ob-havoga ta’sir etuvchi omillar, Antarktida, Arktika va issiq cho‘llar.",
                        "book_page": "64–70-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Havo harorati quyosh nuri, shamol va yog‘inlar ta’sirida o‘zgarib turadi. Haroratni maxsus asbob — termometr yordamida o‘lchaymiz.",
                            "Quyosh nuri juda kam tushadigan qutb o‘lkalarida yil bo‘yi qahraton sovuq hukm suradi. Yer yuzidagi eng sovuq qit’a — Janubiy qutbdagi Antarktida bo‘lib, u yerda pingvinlar yashaydi; Shimoliy qutb atrofidagi Arktikada esa oq ayiqlar hayot kechiradi.",
                            "Aksincha, quyosh nuri tik va ko‘p tushadigan Afrika sahrolarida havo jazirama issiq bo‘lib, tuya, jirafa, fil va kaktussimon qurg‘oqchil o‘simliklar uchraydi.",
                        ],
                        "key_rules": [
                            "Termometr — havo, suv yoki tana haroratini o‘lchaydigan asbob.",
                            "Antarktida — Yer yuzidagi eng sovuq hudud (u yerda pingvinlar yashaydi, Arktikada esa oq ayiqlar yashaydi).",
                            "Havo haroratining o‘zgarishiga quyosh nuri, shamol va yog‘ingarchilik ta’sir etadi.",
                        ],
                        "examples": [
                            {"title": "Geografik farq (67–69-betlar)", "text": "Arktikaga sayohat qilgan kishi oq ayiqni ko‘rishi mumkin, pingvinlar esa Antarktidada yashaydi."},
                            {"title": "Amaliy o‘lchash (65-bet)", "text": "Sog‘lom odamning normal tana harorati taxminan 36,6 °C bo‘ladi."},
                        ],
                        "quiz": [
                            q(
                                "Yer yuzidagi eng sovuq hudud qaysi?",
                                "Antarktida",
                                ["Afrika cho‘li", "Qizilqum", "Farg‘ona vodiysi"],
                                "67-betga ko‘ra, Yer yuzidagi eng sovuq joy — Antarktida.",
                            ),
                            q(
                                "Havo yoki inson tanasi haroratini qaysi asbob yordamida o‘lchaymiz?",
                                "Termometr",
                                ["Chizg‘ich", "Kompas", "Magnit"],
                                "64–65-betlarga ko‘ra, harorat termometr yordamida o‘lchanadi.",
                            ),
                            q(
                                "Arktikada tabiiy holatda pingvinlarni uchratish mumkinmi?",
                                "Yo‘q, pingvinlar Janubiy yarimshardagi Antarktidada, oq ayiqlar esa Arktikada yashaydi",
                                ["Ha, pingvinlar faqat Arktikada uchib yuradi", "Pingvinlar faqat Afrika sahrosida yashaydi", "Pingvinlar daraxt shoxida uya quradi"],
                                "69-betdagi mantiqiy savolga ko‘ra, pingvinlar Antarktidada yashaydi, Arktikada uchramaydi.",
                            ),
                        ],
                    },
                    {
                        "title": "Tabiiy boyliklar, tuproq va tabiatni asrash",
                        "summary": "Suv, havo, tuproq, foydali qazilmalar hamda tosh, qum va tuproq xossalari.",
                        "book_page": "71–80-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Tabiatda mavjud bo‘lgan va inson o‘z hayotida foydalanadigan suv, havo, tuproq, o‘simliklar, hayvonlar hamda yerosti boyliklari tabiiy boyliklar deyiladi. Tabiiy gaz, neft, ko‘mir, oltin, kumush va osh tuzi foydali qazilmalardir.",
                            "Tuproq — yerning o‘simlik o‘sadigan unumdor ustki qatlami. Tosh qattiq va suv o‘tkazmaydi, qum suvni juda tez o‘tkazib yuboradi, unumdor tuproq esa namlikni hamda oziq moddalarni o‘zida yaxshi saqlaydi.",
                            "Zavod tutunlari, chiqindilar va daraxtlarni kesish tabiatga salbiy ta’sir ko‘rsatadi. Ko‘chat ekish, suvni tejash va chiqindini qayta ishlash ona tabiatni muhofaza qilishning eng muhim yo‘lidir.",
                        ],
                        "key_rules": [
                            "Tabiiy boyliklar: suv, havo, tuproq, o‘simlik va hayvonot dunyosi hamda foydali qazilmalar.",
                            "Foydali qazilmalar: tabiiy gaz, neft, ko‘mir, oltin, kumush, osh tuzi.",
                            "Tuproq unumdorligi o‘simliklardan mo‘l hosil olishning asosiy omilidir.",
                        ],
                        "examples": [
                            {"title": "80-bet testi", "text": "Foydali qazilmalar qatori: tabiiy gaz, neft, ko‘mir, oltin."},
                            {"title": "Tajriba (78–79-betlar)", "text": "Tuproqni suvga solsak, mayda pufakchalar chiqadi — bu tuproq tarkibida havo borligini ko‘rsatadi."},
                        ],
                        "quiz": [
                            q(
                                "Foydali qazilmalar nomi TO‘G‘RI yozilgan qatorni toping (80-bet).",
                                "Tabiiy gaz, neft, ko‘mir, oltin",
                                ["Qog‘oz, daftar, ruchka, kitob", "Non, qaymoq, olma, uzum", "Stol, stul, gilam, parda"],
                                "80-betdagi 3-topshiriqqa ko‘ra, tabiiy gaz, neft, ko‘mir va oltin foydali qazilmalardir.",
                            ),
                            q(
                                "Yerning o‘simliklar ildiz otib o‘sadigan ustki unumdor qatlami nima deb ataladi?",
                                "Tuproq",
                                ["Muzlik", "Shisha", "Asfalt"],
                                "74-betga ko‘ra, tuproq — o‘simliklar o‘sadigan zarur tabiiy boylikdir.",
                            ),
                            q(
                                "Insonning tabiatga IJOBIY ta’siriga qaysi amal misol bo‘ladi?",
                                "Daraxt ko‘chatlari ekish, suvni tejash va qo‘riqxonalar tashkil etish",
                                ["Daryoga chiqindi oqizish", "O‘rmonlarni kesib yuborish", "Havoni tutun bilan zaharlash"],
                                "76–77-betlarda ko‘kalamzorlashtirish va tabiiy boyliklarni asrash ijobiy faoliyat ekani ko‘rsatilgan.",
                            ),
                        ],
                    },
                    {
                        "title": "Quyosh sistemasi, kun-tun va yil fasllari",
                        "summary": "Quyosh, Yer va Oy, kun bilan tunning almashinuvi hamda to‘rt fasl xususiyatlari.",
                        "book_page": "81–94-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Quyosh — o‘zidan kuchli yorug‘lik va issiqlik tarqatadigan, Yerga eng yaqin yulduzdir. Bizning sayyoramiz — Yer Quyosh atrofida aylanadigan sayyoralar ichida Quyoshdan uzoqligiga ko‘ra 3-sayyoradir.",
                            "Oy — Yerning tabiiy yo‘ldoshi bo‘lib, o‘zidan nur chiqarmaydi, balki Quyoshdan tushgan nurni ko‘zgu kabi qaytaradi. Yer o‘z o‘qi atrofida aylangani sababli uning Quyoshga qaragan tomonida kunduz, teskari qorong‘i tomonida esa tun bo‘ladi.",
                            "Yerning Quyosh atrofida aylanishi tufayli to‘rt fasl — bahor, yoz, kuz va qish ketma-ket almashinadi. 23-sentyabrda kuzgi kun va tun tengligi kuzatilib, shundan keyin kunlar qisqarib, tunlar uzaya boshlaydi.",
                        ],
                        "key_rules": [
                            "Quyosh — Yerga eng yaqin yulduz; Oy — Yerning tabiiy yo‘ldoshi.",
                            "Yer — Quyoshdan uzoqligiga ko‘ra uchinchi sayyora.",
                            "Yerning o‘z o‘qi atrofida aylanishi natijasida kun va tun almashinadi.",
                        ],
                        "examples": [
                            {"title": "Kun va tun modeli (86-bet)", "text": "Globusga fonar tutib aylantirsak, yoritilgan qismida kunduz, soyadagi qismida tun hosil bo‘ladi."},
                            {"title": "Fasllar mehnati (90–93-betlar)", "text": "Bahorda ekin ekiladi, yozda meva-sabzavot pishadi, kuzda hosil yig‘iladi, qishda yer qor ostida dam oladi."},
                        ],
                        "quiz": [
                            q(
                                "Yerga eng yaqin bo‘lgan yulduz qaysi?",
                                "Quyosh",
                                ["Oy", "Mars", "Katta Ayiq"],
                                "82-betga ko‘ra, Quyosh — Yerga eng yaqin yulduzdir.",
                            ),
                            q(
                                "Yer Quyoshdan uzoqligiga ko‘ra nechanchi sayyora hisoblanadi?",
                                "Uchinchi sayyora",
                                ["Birinchi sayyora", "Sakkizinchi sayyora", "O‘ninchi sayyora"],
                                "84-betdagi qoidaga ko‘ra, Yer Quyoshdan uzoqligiga ko‘ra uchinchi sayyoradir.",
                            ),
                            q(
                                "Kun va tunning almashinishi qanday hodisa natijasida sodir bo‘ladi?",
                                "Yerning o‘z o‘qi atrofida aylanishi natijasida",
                                ["Bulutlarning quyoshni to‘sib qo‘yishi natijasida", "Shamolning esishi natijasida", "Daryolarning oqishi natijasida"],
                                "85–86-betlarga ko‘ra, Yer o‘z o‘qi atrofida aylangani tufayli kun va tun almashinadi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "3-bo‘lim bo‘yicha Oraliq nazorat testi: Ob-havo, boyliklar va koinot",
                "midterm_description": "Harorat, tabiiy boyliklar, Quyosh sistemasi va yil fasllari bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Yerning tabiiy yo‘ldoshi nima va u nima uchun kechasi porlab ko‘rinadi?",
                        "Oy — u Quyoshdan kelayotgan nurni qaytaradi",
                        ["Quyosh — u muzdan tuzilgan", "Mars — u bulutlardan iborat", "Kometa — u chiroq yoqadi"],
                        "82-betga ko‘ra, Oy Yerning tabiiy yo‘ldoshi bo‘lib, Quyosh nurini qaytaradi.",
                    ),
                    q(
                        "Sentyabr oyining qaysi sanasida kuzgi kun va tun davomiyligi teng bo‘ladi (92-bet)?",
                        "23-sentyabrda",
                        ["1-yanvarda", "15-iyulda", "10-dekabrda"],
                        "92-betda 23-sentyabr kuni kun va tun davomiyligi teng bo‘lishi keltirilgan.",
                    ),
                    q(
                        "Tosh, qum va tuproqdan qaysi biri suvni eng tez o‘tkazib yuboradi?",
                        "Qum",
                        ["Yaxlit granit tosh", "Temir plastina", "Shisha idish"],
                        "78–79-betlardagi tajribada qum zarralari orasidan suv tez sizib o‘tishi kuzatiladi.",
                    ),
                    q(
                        "Bahor fasliga xos bo‘lgan to‘g‘ri belgini toping.",
                        "Havo iliqlashib qorlar eriydi, yam-yashil maysalar chiqib, dalalarga ekin ekiladi",
                        ["Barglar sarg‘ayib xazon bo‘ladi va qushlar issiq o‘lkaga uchib ketadi", "Daryolar muzlab, qalin qor yog‘adi", "Kunlar eng qisqa va qahraton sovuq bo‘ladi"],
                        "90–91-betlarda bahor faslining tabiati va bahorgi dala ishlari tasvirlangan.",
                    ),
                ],
            },
            {
                "title": "4-bo‘lim. Energiya, yorug‘lik, tovush va harakat",
                "description": "Energiya va yorug‘lik, kamalak ranglari, tovush va shovqin, harakat, tezlik hamda magnit xossalari.",
                "page_range": "95–118-betlar",
                "lessons": [
                    {
                        "title": "Energiya, yorug‘lik va issiqlik. Soya va kamalak",
                        "summary": "Energiya tushunchasi, Quyosh — asosiy yorug‘lik va issiqlik manbai, soya va kamalakning 7 rangi.",
                        "book_page": "96–101-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Jismlarning harakatlanishi va ish bajara olish qobiliyati energiya deyiladi. Odam yurishi va o‘ylashi uchun energiyani oziq-ovqatdan olsa, mashinalar yoqilg‘i yoki elektrdan oladi. Yer yuzidagi eng asosiy yorug‘lik va issiqlik energiyasi manbai — Quyoshdir.",
                            "Yorug‘lik to‘g‘ri chiziq bo‘ylab tarqaladi. Agar yorug‘lik yo‘li noshaffof buyum bilan to‘sib qo‘yilsa, uning ortida soya hosil bo‘ladi. Yomg‘irdan keyin quyosh nuri suv tomchilaridan o‘tganda osmonda 7 xil rangli kamalak jilolanadi: qizil, zarg‘aldoq, sariq, yashil, havorang, ko‘k va binafsha.",
                            "101-betdagi tajribada oddiy pufak sham oloviga tutilsa darrov yoriladi, ammo ichiga suv quyilgan pufak yorilmaydi — chunki suv shamdan chiqqan issiqlikning katta qismini o‘ziga yutib oladi.",
                        ],
                        "key_rules": [
                            "Energiya — jismlarning ish bajara olish qobiliyati (108-bet).",
                            "Yorug‘lik yo‘li to‘sib qo‘yilsa, buyum ortida soya hosil bo‘ladi.",
                            "Kamalak ranglari (7 ta): qizil, zarg‘aldoq, sariq, yashil, havorang, ko‘k, binafsha.",
                        ],
                        "examples": [
                            {"title": "Suvli pufak tajribasi (100–101-betlar)", "text": "Suv issiqlikni o‘ziga tez yutgani uchun suvli pufak sham ustida darhol yorilib ketmaydi."},
                            {"title": "Energiya manbalari (97-bet)", "text": "Quyosh, shamol, oqar suv, elektr va oziq-ovqat — energiya manbalaridir."},
                        ],
                        "quiz": [
                            q(
                                "Jismlarning ish bajara olish qobiliyati nima deb ataladi (108-bet)?",
                                "Energiya",
                                ["Soya", "Shovqin", "Relyef"],
                                "108-betdagi 1-topshiriqqa ko‘ra, jismlarning ish bajara olish qobiliyati — energiyadir.",
                            ),
                            q(
                                "Yorug‘lik yo‘li biror buyum bilan to‘sib qo‘yilsa nima hosil bo‘ladi?",
                                "Soya",
                                ["Magnit", "Muzlik", "Tuproq"],
                                "98-betga ko‘ra, yorug‘lik yo‘li to‘sib qo‘yilsa soya hosil bo‘ladi.",
                            ),
                            q(
                                "Kamalakda nechta asosiy rang bor va u qaysi rangdan boshlanadi?",
                                "7 ta rang — qizil rangdan boshlanib binafsha rangda tugaydi",
                                ["3 ta rang — qora, oq va kulrang", "2 ta rang — jigarrang va pushti", "10 ta rang — oq rangdan boshlanadi"],
                                "99-betga ko‘ra, kamalakda qizil, zarg‘aldoq, sariq, yashil, havorang, ko‘k va binafsha (7 ta) rang bor.",
                            ),
                        ],
                    },
                    {
                        "title": "Atrofimizdagi tovushlar, tebranish va shovqin",
                        "summary": "Tovush qanday hosil bo‘lishi, baland va past tovushlar, ip-stakan telefoni va shovqindan saqlanish.",
                        "book_page": "102–108-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "Jismlar tebranganda tovush hosil bo‘ladi. Parta chetiga qo‘yilgan yog‘och chizg‘ichning bo‘sh uchini chertib tebratsak, tovush chiqishini eshitamiz va tebranish to‘xtagach tovush ham tinadi.",
                            "Tovushlar baland (samolyot yoki poyga mototsikli ovozi) va past (barglarning shivirlashi, pichirlash) hamda yoqimli (qushlar sayrashi, kuy) va yoqimsiz bo‘ladi. Ikki qog‘oz stakan tubini tarang ip bilan ulab «antiqa telefon» yasasak, tovush tebranishi ip bo‘ylab ikkinchi stakanga uzatiladi.",
                            "Turli tartibsiz va kuchli tovushlar bir vaqtda eshitilsa, shovqin hosil bo‘ladi. Kuchli shovqin quloq va asabga zarar yetkazgani uchun quloqchinni juda baland ovozda eshitmaslik kerak.",
                        ],
                        "key_rules": [
                            "Tovush jismlarning tebranishi natijasida hosil bo‘ladi.",
                            "Tovush havo, suv va qattiq jismlar (masalan, tarang tortilgan ip yoki yog‘och) orqali tarqaladi.",
                            "Shovqin — tartibsiz va yoqimsiz baland tovushlar yig‘indisi bo‘lib, eshitish qobiliyatiga zararli.",
                        ],
                        "examples": [
                            {"title": "Chizg‘ich tajribasi (104-bet)", "text": "Parta chetidagi chizg‘ichni tebratib, tovush tebranishdan chiqishini kuzatamiz."},
                            {"title": "Antiqa telefon (106-bet)", "text": "2 ta qog‘oz stakan va tarang tortilgan ip orqali past ovoz ham narigi uchga yetib boradi."},
                        ],
                        "quiz": [
                            q(
                                "Tovush qanday jarayon natijasida hosil bo‘ladi?",
                                "Jismlarning tebranishi natijasida",
                                ["Jismlarning harakatsiz jim turishi natijasida", "Soya tushishi natijasida", "Magnitning temirni tortishi natijasida"],
                                "102–104-betlardagi tajribalarga ko‘ra, tovush jismlar tebranganda yuzaga keladi.",
                            ),
                            q(
                                "Turli kuchli va tartibsiz tovushlar bir vaqtda eshitilsa nima hosil bo‘ladi (107-bet)?",
                                "Shovqin",
                                ["Kamalak", "Sukunat", "Harorat"],
                                "107-betga ko‘ra, turli tartibsiz tovushlar bir vaqtda eshitilsa shovqin hosil bo‘ladi.",
                            ),
                            q(
                                "Ikki qog‘oz stakan va ipdan yasalgan «antiqa telefon» ishlashi uchun ip qanday holatda turishi kerak?",
                                "Tarang tortilgan holatda",
                                ["Uzilib yerga tushgan holatda", "Suvga bo‘ktirib o‘ralgan holatda", "Tugun qilib bo‘sh tashlangan holatda"],
                                "106-betdagi mashg‘ulotga ko‘ra, tovush tebranishi uzatilishi uchun ip tarang tortilgan bo‘lishi zarur.",
                            ),
                        ],
                    },
                    {
                        "title": "Harakat, tezlik va magnit xossalari",
                        "summary": "Tortish va itarish kuchi, tez va sekin harakat, yo‘l xavfsizligi hamda magnitning temir buyumlarga ta’siri.",
                        "book_page": "109–118-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Jismlar o‘z-o‘zidan joyidan qo‘zg‘almaydi — harakat kuch ta’sirida, ya’ni tortish yoki itarish sababli yuzaga keladi («Arqon tortish» o‘yinida tortish kuchi, aravachani yurgizishda itarish kuchi ishlatiladi). Harakat tez (samolyot, gepard) yoki sekin (toshbaqa, shilliqqurt) bo‘ladi.",
                            "Yo‘llarda harakat xavfsiz bo‘lishi uchun svetofor ishlatiladi: avtomobillar yashil chiroqda harakatni boshlaydi, piyodalar esa piyodalar svetoforining qizil chirog‘i yonganda to‘xtashi shart.",
                            "Magnit — temir va po‘latdan yasalgan buyumlarni (mix, qog‘oz qistirgich, qaychi, igna) o‘ziga tortuvchi jismdir. Yog‘och, qog‘oz, rezina, shisha va plastmassa buyumlar magnitga tortilmaydi. Magnit temir buyumga yaqindan kuchliroq, uzoqdan esa kuchsizroq ta’sir qiladi.",
                        ],
                        "key_rules": [
                            "Harakat kuch ta’sirida — tortish va itarish sababli yuzaga keladi.",
                            "Magnit faqat temir (po‘lat) tarkibli buyumlarni o‘ziga tortadi; yog‘och, plastmassa, qog‘oz va shishani tortmaydi.",
                            "Magnit temir buyumlarga qog‘oz yoki yupqa karton orqali ham, yaqin masofadan kuchliroq ta’sir ko‘rsatadi.",
                        ],
                        "examples": [
                            {"title": "Magnit tajribasi (116–117-betlar)", "text": "Magnitni 2 cm masofadan yaqinlashtirsak, metall qog‘oz qistirgich magnit tomon siljiydi."},
                            {"title": "Tortilmaydigan buyumlar", "text": "Yog‘och qalam, rezina o‘chirg‘ich va plastik chizg‘ich magnitga tortilmaydi."},
                        ],
                        "quiz": [
                            q(
                                "Jismlarning harakatga kelishi nima sababli yuzaga keladi (110-bet)?",
                                "Kuch ta’sirida — tortish va itarish sababli",
                                ["Faqat soya tushishi sababli", "Rangining o‘zgarishi sababli", "Hech qanday ta’sirsiz"],
                                "110-betga ko‘ra, harakatlar kuch ta’sirida — tortish va itarish sababli yuzaga keladi.",
                            ),
                            q(
                                "Quyidagi buyumlardan qaysi biri magnitga TORTILADI?",
                                "Temir qog‘oz qistirgich va mix",
                                ["Yog‘och qalam", "Plastik shisha", "Rezina o‘chirg‘ich"],
                                "114–117-betlarga ko‘ra, magnit temir buyumlarni tortadi, yog‘och, plastik va rezinani tortmaydi.",
                            ),
                            q(
                                "Magnit bilan temir buyum orasidagi masofa qanday ta’sir ko‘rsatadi (117-bet)?",
                                "Magnit temir buyumga yaqindan ko‘proq (kuchliroq), uzoqdan kamroq ta’sir qiladi",
                                ["Uzoqlashgan sari yanada kuchliroq tortadi", "Masofaning hech qanday farqi yo‘q", "Yaqinlashtirilsa temirni yog‘ochga aylantiradi"],
                                "117-betdagi xulosaga ko‘ra, magnit temir buyumlarga yaqindan ko‘proq, uzoqdan kamroq ta’sir qiladi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "4-bo‘lim bo‘yicha Oraliq nazorat testi: Energiya, tovush va harakat",
                "midterm_description": "Energiya, yorug‘lik, tovush, harakat va magnit hodisalari bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Ichiga suv quyilgan pufakni sham oloviga yaqinlashtirganda nima uchun u darhol yorilmaydi (101-bet)?",
                        "Suv shamdan chiqqan issiqlikning katta qismini o‘ziga yutib olgani uchun",
                        ["Pufak temirdan yasalgani uchun", "Suv shamni muzlatib qo‘ygani uchun", "Olov sovuq bo‘lgani uchun"],
                        "101-betdagi tajriba xulosasi: suv shamdan chiqqan issiqlikning katta qismini o‘ziga oladi.",
                    ),
                    q(
                        "Piyodalar svetoforining qaysi chirog‘i yonganda piyoda harakatlanishdan TO‘XTASHI kerak (113-bet)?",
                        "Qizil chirog‘i yonganda",
                        ["Yashil chirog‘i yonganda", "Piyoda belgisi yashil bo‘lib yonganda", "Hech qachon to‘xtamaydi"],
                        "113-betga ko‘ra, qizil chiroq yonganda piyodalar to‘xtashi, avtomobillar esa yashil chiroqda yurishi kerak.",
                    ),
                    q(
                        "Quyidagilardan qaysi biri eng BALAND tovush chiqaradi?",
                        "Uchayotgan samolyot dvigateli",
                        ["Bargning shivirlashi", "Kapalak qanot qoqishi", "Soat millarining sekin yurishi"],
                        "103-betda samolyot va poyga mototsikli baland tovush manbalari sifatida ko‘rsatilgan.",
                    ),
                    q(
                        "Qum va temir qirindisi aralashib qolgan bo‘lsa, ularni qaysi vosita yordamida eng oson ajratib olish mumkin?",
                        "Magnit yordamida",
                        ["Termometr yordamida", "Fonar nuri yordamida", "Chizg‘ich bilan o‘lchab"],
                        "Magnit temir qirindilarini o‘ziga tortib oladi, qum esa idishda qoladi.",
                    ),
                ],
            },
        ],
        "final_title": "2-sinf «Tabiiy fanlar» fanidan Yakuniy nazorat testi",
        "final_description": "2-sinf «Tabiiy fanlar» darsligining barcha 12 bobi yuzasidan 30 daqiqalik yakuniy sinov.",
        "final_questions": [
            q(
                "Tirik organizmlarga xos bo‘lgan asosiy belgilarni ko‘rsating.",
                "Nafas olish, oziqlanish, o‘sish, rivojlanish va ko‘payish",
                ["Hech qachon o‘zgarmaslik va oziqlanmaslik", "Magnitga tortilish va zanglash", "Faqat qishda erib ketish"],
                "Tirik organizmlar jonsiz tabiatdan nafas olishi, oziqlanishi, o‘sishi va ko‘payishi bilan farqlanadi.",
            ),
            q(
                "O‘simlikning yer ostidagi qismi bo‘lib, tuproqdan suv va mineral moddalarni shimib oluvchi organi nima?",
                "Ildiz",
                ["Gulbarg", "Meva", "Urug‘ po‘sti"],
                "Ildiz o‘simlikni tuproqda mustahkam tutadi hamda suv va erigan moddalarni shimib oladi.",
            ),
            q(
                "Odam tanasidagi qaysi organ qonni tomirlar bo‘ylab to‘xtovsiz haydab turadi?",
                "Yurak",
                ["O‘pka", "Oshqozon", "Quloq"],
                "Yurak qon aylanish a’zosi bo‘lib, butun tanaga qon yetkazib beradi.",
            ),
            q(
                "Yer shari yuzasining ko‘proq qismini quruqlik egallaganmi yoki suv?",
                "Ko‘proq qismini suv (okean va dengizlar) egallagan",
                ["Ko‘proq qismini quruqlik egallagan", "Yerda umuman okean yo‘q", "Suv faqat tog‘ cho‘qqisida bor"],
                "58-betdagi misolga ko‘ra, Yer yuzasining uchdan ikki qismidan ortig‘i suv bilan qoplangan.",
            ),
            q(
                "Yer Quyosh atrofini to‘liq bir marta aylanib chiqishi natijasida qanday hodisa kuzatiladi?",
                "Bir yil o‘tadi va to‘rt yil fasli almashinadi",
                ["Faqat bitta kecha-kunduz o‘tadi", "Oy Quyoshga aylanadi", "Okeanlar qurib qoladi"],
                "Yerning o‘z o‘qi atrofida aylanishidan kun va tun, Quyosh atrofida aylanishidan yil fasllari almashinadi.",
            ),
            q(
                "Quyidagi qatorlarning qaysi birida magnitga TORTILMAYDIGAN buyumlar berilgan?",
                "Qog‘oz, yog‘och qalam, rezina va plastmassa",
                ["Temir mix, po‘lat igna va metall qistirgich", "Temir qaychi va po‘lat kalit", "Metall burama mix va igna"],
                "Qog‘oz, yog‘och, rezina va plastmassa magnitga tortilmaydigan materiallardir.",
            ),
            q(
                "Yerdagi barcha tirik mavjudotlar uchun eng asosiy tabiiy yorug‘lik va issiqlik manbai nima?",
                "Quyosh",
                ["Oy", "Cho‘ntak fonari", "Sham"],
                "98–99-betlarga ko‘ra, Quyosh — sayyoramizning asosiy tabiiy yorug‘lik va issiqlik energiyasi manbaidir.",
            ),
        ],
    },
]
