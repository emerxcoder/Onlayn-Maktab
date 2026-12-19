# Online Maktab — O‘zbekiston 1–11-sinf Onlayn O‘quv Platformasi

O‘zbekiston umumta’lim maktablarining **1–11-sinf** o‘quvchilari uchun mo‘ljallangan, to‘liq o‘zbek tilidagi (lotin yozuvida) zamonaviy onlayn o‘quv va bilimlarni nazorat qilish platformasi.

---

## 1. Texnologik stek va loyiha tuzilmasi

- **Backend:** Python 3, FastAPI, Uvicorn
- **Ma’lumotlar bazasi:** SQLite (`database/online_maktab.db`, WAL rejimida)
- **Xavfsizlik:** `bcrypt` yordamida parol xeshlash, `PyJWT` + `HttpOnly` sessiya cookie (`om_session`), Bearer token va rollarga asoslangan ruxsat nazorati (`student` / `admin`)
- **Frontend:** Toza HTML5, mobile-first CSS3 va Vanilla JavaScript (tashqi freymvorklarsiz)
- **PDF tahlil:** `PyMuPDF` (`pymupdf`) va `pypdf`

```text
OnlineMaktab/
├── 1-sinf/ ... 5-sinf/          # Asl PDF darsliklar (o‘zgartirilmaydi, faqat manba sifatida o‘qiladi)
├── backend/
│   ├── main.py                  # FastAPI ilovasi, sahifa marshrutlari va o‘zbekcha validatsiya
│   ├── database.py              # SQLite ulanishi, xavfsiz migratsiya va standart admin yaratish
│   ├── auth.py                  # bcrypt + JWT / HttpOnly cookie va admin huquq tekshiruvi
│   ├── progress.py              # 50% + 25% + 25% o‘zlashtirish foizini hisoblash xizmati
│   ├── schemas.py               # Pydantic v2 so‘rov modellari
│   └── routers/                 # Auth, Profil, O‘quv jarayoni va Admin API routerlari
├── frontend/
│   ├── css/styles.css           # Mobile-first yorug‘ EdTech dizayn tizimi
│   ├── js/common.js             # API mijoz, navigatsiya, doiraviy progress va modallar
│   ├── admin-login.html         # Alohida Administrator kirish sahifasi (/admin/login)
│   ├── admin.html               # 3 bo‘limli Administrator boshqaruv paneli (/admin)
│   └── *.html                   # Bosh sahifa, Kirish, Onboarding, Kabinet, Fan, Dars, Test, Natijalar, Profil
├── scripts/
│   ├── extract_pdfs.py          # 1–5-sinf PDF darsliklarini skanerlash va matn tahlili
│   ├── seed_db.py               # Bazani 1–11-sinflar va 16 ta faol darslik kontenti bilan to‘ldirish
│   ├── verify_e2e.py            # O‘quvchi va Admin oqimlarini tekshiruvchi E2E skripti
│   └── curriculum/              # 1–5-sinf darsliklari bo‘yicha boblar, darslar va testlar banki
├── database/
│   └── online_maktab.db         # SQLite ma’lumotlar bazasi
└── requirements.txt
```

---

## 2. PDF darsliklar tahlili va sinflar qamrovi

Platformada **1-sinfdan 11-sinfgacha** barcha sinflar mavjud:
- **16 ta faol (`active`) fan** (`1–5-sinf` PDF darsliklari asosida: **61 ta bob**, **183 ta to‘liq dars**, **61 ta oraliq nazorat**, **16 ta yakuniy nazorat**, jami **1 701 ta savol**):
  - **1-sinf:** `Alifbe`, `Matematika`, `Ona tili va O‘qish`, `Tarbiya`
  - **2-sinf:** `Matematika`, `Ona tili`, `Tabiiy fanlar`
  - **3-sinf:** `Matematika`, `Ona tili`, `Tabiiy fanlar`
  - **4-sinf:** `Matematika`, `Ona tili`, `Informatika`
  - **5-sinf:** `Matematika`, `Ona tili`, `Informatika`
- **«Tez orada» (`coming_soon`) fanlar:** `1–5-sinf`ning qolgan fanlari hamda `6–11-sinf`ning barcha asosiy fanlari qulf belgisi va tushunarli izoh oynasi bilan ko‘rinadi (soxta darslarsiz va sinfning umumiy foiziga ta’sir qilmagan holda).

### PDF matn ajratish hisoboti (`scripts/extract_pdfs.py`)
- **14 ta PDF darslikdan** lotin yozuvidagi to‘liq sahifa matnlari va mundarijalari bevosita ajratib olindi.
- **2 ta PDF darslik** (`1-sinf/Ona tili va o‘qish savodxonligi_1-qism.pdf` — 104 betdan 3 betida matn qatlami, hamda `3-sinf/MATEM_3 (Uzbek).pdf` — 192 betdan 1 betida matn qatlami) sahifalari rasm/vektor ko‘rinishida skanerlangan bo‘lib, ularning tasviriy mundarija sahifalari vizual tahlil qilindi va kitobning asl bo‘limlari asosida to‘laqonli dars hamda testlar tuzildi.

---

## 3. O‘zlashtirish foizini hisoblash qoidasi

Har bir faol fanning **100%** o‘zlashtirilishi quyidagicha shakllanadi:
1. **Mavzularni tugatish** (dars bayonini o‘qish + mavzu yakunidagi 3–4 ta mustahkamlash savolidan o‘tish) — **50%**
2. **Oraliq nazorat testlari** (har bir bob yakunida 12 ta savol, **15 daqiqa** taymer, o‘tish bali **70%**) — **25%**
3. **Yakuniy nazorat testi** (barcha dars va oraliq nazoratlar topshirilgach ochiladi; 24–25 ta savol, **30 daqiqa** taymer, o‘tish bali **70%**) — **25%**

**Umumiy sinf o‘zlashtirish foizi** — faqat o‘sha sinfdagi **faol (`active`)** fanlar foizlarining o‘rtacha arifmetik qiymatiga teng (`"Tez orada"` fanlar hisobga qo‘shilmaydi).

---

## 4. Administrator boshqaruv paneli (`/admin`)

Tizim ishga tushganda ma’lumotlar bazasida standart administrator hisobi avtomatik yaratiladi. Xavfsizlik maqsadida administrator kirishi o‘quvchi kirishidan (`/login`) to‘liq ajratilgan:
- **Administrator kirish sahifasi:** `http://127.0.0.1:8000/admin/login`
- **Login:** `admin`
- **Parol:** `Admin123!`

Xavfsizlik choralari:
- Oddiy `/login` (`POST /api/auth/login`) orqali administrator hisobi bilan kirish taqiqlangan.
- `POST /api/admin/login` faqat `role == 'admin'` hisoblarini qabul qiladi hamda brute-force himoyasiga ega (bitta IP/login bo‘yicha 15 daqiqada 5 ta noto‘g‘ri urinishdan so‘ng `429 Too Many Requests` qaytadi).
- Avtorizatsiyasiz `/admin` ochilganda hamda admin paneldan chiqilganda foydalanuvchi `/admin/login` sahifasiga yo‘naltiriladi.

Admin panel quyidagi 3 ta bo‘limdan iborat:
1. **Statistika va O‘quvchilar** — umumiy ko‘rsatkichlar hamda sinf va viloyat bo‘yicha qidiruv/filtrli o‘quvchilar jadvali.
2. **Fanlar va Darslar boshqaruvi** — 1–11-sinflar kesimida fanlar holatini `Faol` ↔ `Tez orada` ga o‘zgartirish, bob va darslarni tahrirlash hamda yangi dars qo‘shish.
3. **Testlar va Savollar boshqaruvi** — dars testi, oraliq nazorat va yakuniy nazorat savollarini ko‘rish, tahrirlash, yangi savol qo‘shish va o‘chirish.

---

## 5. O‘rnatish va ishga tushirish

1. Virtual muhit yaratish va kutubxonalarni o‘rnatish (papka nomi o‘zgartirilgan bo‘lsa `.venv` ni qaytadan yarating: `rm -rf .venv && python3 -m venv .venv`):
   ```bash
   python3 -m venv .venv
   ./.venv/bin/python -m pip install -r requirements.txt
   ```

2. Serverni `uvicorn` orqali ishga tushirish:
   ```bash
   ./.venv/bin/python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
   ```
   *(yoki `./.venv/bin/uvicorn backend.main:app --host 127.0.0.1 --port 8000`)*

3. E2E avtomatik tekshiruvni ishga tushirish:
   ```bash
   ./.venv/bin/python scripts/verify_e2e.py --asgi
   ```

4. Brauzerda ochish:
   - Asosiy manzil: `http://127.0.0.1:8000`
   - O‘quvchi kirish sahifasi: `http://127.0.0.1:8000/login`
   - Administrator kirish sahifasi: `http://127.0.0.1:8000/admin/login`
   - Admin panel: `http://127.0.0.1:8000/admin`
   - Swagger API hujjatlari: `http://127.0.0.1:8000/docs`
