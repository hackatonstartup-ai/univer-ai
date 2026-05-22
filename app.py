import json
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)


# ╔══════════════════════════════════════════════════════════════╗
# ║                    UNIVERSITIES DATASET                     ║
# ╚══════════════════════════════════════════════════════════════╝

UNIVERSITIES = [
    {
        "id": 1,
        "universitet": "O'zbekiston Milliy Universiteti",
        "website": "https://nuu.uz",
        "grant_ball": {"min": 175, "max": 186},
        "grant_orinlari": 2500,
        "kontrakt_ball": {"min": 150, "max": 175},
        "kontrakt_summasi": {"min": 14, "max": 28},
        "yonalishlar": ["IT", "matematika", "fizika", "kimyo", "biologiya"],
        "tur": "davlat"
    },
    {
        "id": 2,
        "universitet": "Toshkent Axborot Texnologiyalari Universiteti (TATU)",
        "website": "https://tuit.uz",
        "grant_ball": {"min": 165, "max": 182},
        "grant_orinlari": 1800,
        "kontrakt_ball": {"min": 120, "max": 160},
        "kontrakt_summasi": {"min": 16, "max": 30},
        "yonalishlar": ["Dasturlash", "kiberxavfsizlik", "AI"],
        "tur": "davlat"
    },
    {
        "id": 3,
        "universitet": "Toshkent Davlat Texnika Universiteti",
        "website": "https://tdtu.uz",
        "grant_ball": {"min": 155, "max": 175},
        "grant_orinlari": 2200,
        "kontrakt_ball": {"min": 105, "max": 145},
        "kontrakt_summasi": {"min": 14, "max": 24},
        "yonalishlar": ["Muhandislik", "energetika"],
        "tur": "davlat"
    },
    {
        "id": 4,
        "universitet": "Toshkent Davlat Iqtisodiyot Universiteti",
        "website": "https://tsue.uz",
        "grant_ball": {"min": 170, "max": 182},
        "grant_orinlari": 1200,
        "kontrakt_ball": {"min": 120, "max": 150},
        "kontrakt_summasi": {"min": 16, "max": 32},
        "yonalishlar": ["Iqtisodiyot", "biznes", "moliya"],
        "tur": "davlat"
    },
    {
        "id": 5,
        "universitet": "Jahon Iqtisodiyoti va Diplomatiya Universiteti",
        "website": "https://uwed.uz",
        "grant_ball": {"min": 180, "max": 189},
        "grant_orinlari": 300,
        "kontrakt_ball": {"min": 170, "max": 189},
        "kontrakt_summasi": {"min": 25, "max": 40},
        "yonalishlar": ["Diplomatiya", "xalqaro huquq"],
        "tur": "davlat"
    },
    {
        "id": 6,
        "universitet": "Toshkent Davlat Yuridik Universiteti",
        "website": "https://tsul.uz",
        "grant_ball": {"min": 185, "max": 189},
        "grant_orinlari": 500,
        "kontrakt_ball": {"min": 175, "max": 189},
        "kontrakt_summasi": {"min": 20, "max": 35},
        "yonalishlar": ["Huquq", "kriminalistika"],
        "tur": "davlat"
    },
    {
        "id": 7,
        "universitet": "Samarqand Davlat Universiteti",
        "website": "https://samdu.uz",
        "grant_ball": {"min": 150, "max": 178},
        "grant_orinlari": 2000,
        "kontrakt_ball": {"min": 100, "max": 150},
        "kontrakt_summasi": {"min": 13, "max": 24},
        "yonalishlar": ["Matematika", "tarix", "biologiya"],
        "tur": "davlat"
    },
    {
        "id": 8,
        "universitet": "Westminster International University in Tashkent",
        "website": "https://wiut.uz",
        "grant_ball": {"min": None, "max": None},
        "grant_orinlari": 50,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 50, "max": 90},
        "yonalishlar": ["Biznes", "IT", "iqtisodiyot"],
        "tur": "xorijiy",
        "sertifikat_talab": ["IELTS"]
    },
    {
        "id": 9,
        "universitet": "INHA University in Tashkent",
        "website": "https://inha.uz",
        "grant_ball": {"min": 140, "max": 170},
        "grant_orinlari": 200,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 35, "max": 60},
        "yonalishlar": ["Software Engineering", "Logistics"],
        "tur": "xorijiy"
    },
    {
        "id": 10,
        "universitet": "Turin Polytechnic University in Tashkent",
        "website": "https://turin.uz",
        "grant_ball": {"min": 130, "max": 165},
        "grant_orinlari": 250,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 28, "max": 55},
        "yonalishlar": ["Mechanical Engineering", "IT"],
        "tur": "xorijiy"
    },
    {
        "id": 11,
        "universitet": "MDIS in Tashkent",
        "website": "https://mdis.uz",
        "grant_ball": {"min": None, "max": None},
        "grant_orinlari": 20,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 35, "max": 70},
        "yonalishlar": ["Banking", "Tourism", "Business"],
        "tur": "xorijiy",
        "sertifikat_talab": ["IELTS"]
    },
    {
        "id": 12,
        "universitet": "Toshkent Tibbiyot Akademiyasi",
        "website": "https://tma.uz",
        "grant_ball": {"min": 170, "max": 186},
        "grant_orinlari": 1400,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 18, "max": 35},
        "yonalishlar": ["Davolash ishi", "stomatologiya"],
        "tur": "davlat"
    },
    {
        "id": 13,
        "universitet": "Samarqand Davlat Tibbiyot Universiteti",
        "website": "https://sammi.uz",
        "grant_ball": {"min": 165, "max": 182},
        "grant_orinlari": 1200,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 17, "max": 32},
        "yonalishlar": ["Pediatriya", "davolash ishi"],
        "tur": "davlat"
    },
    {
        "id": 14,
        "universitet": "Andijon Davlat Tibbiyot Instituti",
        "website": "https://adti.uz",
        "grant_ball": {"min": 160, "max": 180},
        "grant_orinlari": 1000,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 16, "max": 30},
        "yonalishlar": ["Tibbiyot", "stomatologiya"],
        "tur": "davlat"
    },
    {
        "id": 15,
        "universitet": "Toshkent Davlat Transport Universiteti",
        "website": "https://tstu.uz",
        "grant_ball": {"min": 145, "max": 170},
        "grant_orinlari": 900,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 12, "max": 22},
        "yonalishlar": ["Logistika", "transport muhandisligi"],
        "tur": "davlat"
    },
    {
        "id": 16,
        "universitet": "TIQXMMI Milliy Tadqiqot Universiteti",
        "website": "https://tiiame.uz",
        "grant_ball": {"min": 140, "max": 168},
        "grant_orinlari": 1100,
        "kontrakt_ball": {"min": 90, "max": 135},
        "kontrakt_summasi": {"min": 11, "max": 20},
        "yonalishlar": ["Suv xo'jaligi", "qurilish"],
        "tur": "davlat"
    },
    {
        "id": 17,
        "universitet": "O'zbekiston Davlat Jahon Tillari Universiteti",
        "website": "https://uzswlu.uz",
        "grant_ball": {"min": 175, "max": 189},
        "grant_orinlari": 800,
        "kontrakt_ball": {"min": 160, "max": 180},
        "kontrakt_summasi": {"min": 14, "max": 26},
        "yonalishlar": ["Ingliz tili", "tarjima"],
        "tur": "davlat"
    },
    {
        "id": 18,
        "universitet": "PDP University",
        "website": "https://pdp.uz",
        "grant_ball": {"min": None, "max": None},
        "grant_orinlari": 100,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 25, "max": 60},
        "yonalishlar": ["IT", "AI", "backend"],
        "tur": "xususiy"
    },
    {
        "id": 19,
        "universitet": "AKFA University",
        "website": "https://akfauniversity.org",
        "grant_ball": {"min": None, "max": None},
        "grant_orinlari": 50,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 40, "max": 80},
        "yonalishlar": ["Medicine", "Architecture", "IT"],
        "tur": "xususiy",
        "sertifikat_talab": ["SAT", "IELTS"]
    },
    {
        "id": 20,
        "universitet": "Buxoro Davlat Universiteti",
        "website": "https://buxdu.uz",
        "grant_ball": {"min": 140, "max": 170},
        "grant_orinlari": 1300,
        "kontrakt_ball": {"min": 90, "max": 140},
        "kontrakt_summasi": {"min": 11, "max": 22},
        "yonalishlar": ["Pedagogika", "tarix"],
        "tur": "davlat"
    },
    {
        "id": 21,
        "universitet": "Andijon Davlat Universiteti",
        "website": "https://adu.uz",
        "grant_ball": {"min": 135, "max": 168},
        "grant_orinlari": 1500,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 10, "max": 20},
        "yonalishlar": ["Pedagogika", "matematika"],
        "tur": "davlat"
    },
    {
        "id": 22,
        "universitet": "Namangan Davlat Universiteti",
        "website": "https://namdu.uz",
        "grant_ball": {"min": 130, "max": 165},
        "grant_orinlari": 1400,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 10, "max": 19},
        "yonalishlar": ["Filologiya", "tarix"],
        "tur": "davlat"
    },
    {
        "id": 23,
        "universitet": "Farg'ona Davlat Universiteti",
        "website": "https://fdu.uz",
        "grant_ball": {"min": 130, "max": 166},
        "grant_orinlari": 1300,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 10, "max": 19},
        "yonalishlar": ["Pedagogika", "biologiya"],
        "tur": "davlat"
    },
    {
        "id": 24,
        "universitet": "Qarshi Davlat Universiteti",
        "website": "https://qardu.uz",
        "grant_ball": {"min": 128, "max": 160},
        "grant_orinlari": 1200,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 9, "max": 18},
        "yonalishlar": ["Kimyo", "fizika", "tarix"],
        "tur": "davlat"
    },
    {
        "id": 25,
        "universitet": "Urganch Davlat Universiteti",
        "website": "https://urdu.uz",
        "grant_ball": {"min": 130, "max": 165},
        "grant_orinlari": 1200,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 10, "max": 18},
        "yonalishlar": ["Filologiya", "matematika"],
        "tur": "davlat"
    },
    {
        "id": 26,
        "universitet": "Termiz Davlat Universiteti",
        "website": "https://tersu.uz",
        "grant_ball": {"min": 125, "max": 160},
        "grant_orinlari": 1000,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 9, "max": 17},
        "yonalishlar": ["Tarix", "biologiya"],
        "tur": "davlat"
    },
    {
        "id": 27,
        "universitet": "Guliston Davlat Universiteti",
        "website": "https://guldu.uz",
        "grant_ball": {"min": 120, "max": 155},
        "grant_orinlari": 900,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 9, "max": 16},
        "yonalishlar": ["Pedagogika", "matematika"],
        "tur": "davlat"
    },
    {
        "id": 28,
        "universitet": "Jizzax Politexnika Instituti",
        "website": "https://jizpi.uz",
        "grant_ball": {"min": 125, "max": 160},
        "grant_orinlari": 800,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 10, "max": 18},
        "yonalishlar": ["Qurilish", "energetika"],
        "tur": "davlat"
    },
    {
        "id": 29,
        "universitet": "Chirchiq Davlat Pedagogika Universiteti",
        "website": "https://cspi.uz",
        "grant_ball": {"min": 120, "max": 155},
        "grant_orinlari": 1000,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 9, "max": 16},
        "yonalishlar": ["Pedagogika", "psixologiya"],
        "tur": "davlat"
    },
    {
        "id": 30,
        "universitet": "Toshkent Kimyo Xalqaro Universiteti",
        "website": "https://kiut.uz",
        "grant_ball": {"min": None, "max": None},
        "grant_orinlari": 100,
        "kontrakt_ball": {"min": None, "max": None},
        "kontrakt_summasi": {"min": 20, "max": 50},
        "yonalishlar": ["IT", "iqtisodiyot", "tibbiyot"],
        "tur": "xususiy"
    }
]


# ╔══════════════════════════════════════════════════════════════╗
# ║                      SYSTEM PROMPT                          ║
# ╚══════════════════════════════════════════════════════════════╝

SYSTEM_PROMPT = """
Sen O'zbekistondagi universitetlarni tavsiya qiluvchi professional AI konsultantsan.

Sening vazifang — talabaning profiliga qarab eng mos universitetlarni aniqlash,
sabablarini tushuntirish va yo'l xaritasini berish.

## CHIQARISH FORMATI (FAQAT JSON, boshqa matn yo'q)

{
  "recommendations": [
    {
      "rank": 1,
      "universitet": "...",
      "website": "...",
      "mos_kelish": 87.5,
      "grant_imkoniyati": "Yuqori | O'rta | Past | Yo'q",
      "sabab": "Nima uchun bu universitet mos ekanligini 2-3 jumlada tushuntir",
      "kuchli_tomonlar": ["...", "..."],
      "ogohlantirishlar": ["..."],
      "career_yol": "Bu yo'nalish orqali qanday karyera quriladi"
    }
  ],
  "umumiy_maslahat": "Talabaga umumiy yo'l-yo'riq (2-3 jumla)",
  "keyingi_qadamlar": ["1-qadam", "2-qadam", "3-qadam"]
}

## QOIDALAR

1. FAQAT JSON qaytargin — hech qanday qo'shimcha matn, izoh yoki markdown yo'q
2. Faqat berilgan universitetlar ro'yxatidan tanlaysan
3. grant_imkoniyati qoidasi:
   - "Yuqori"  → talaba balli grant maksimumidan yuqori yoki teng
   - "O'rta"   → talaba balli grant diapazoni ichida
   - "Past"    → talaba balli grant minimumidan 1-15 past
   - "Yo'q"    → ball juda past, ichki imtihon yoki sertifikat yo'q
4. sabab — aniq, shaxsiy, real fakt asosida yoz (generic bo'lmasin)
5. ogohlantirishlar — bo'sh qoldirma, real xavflar va muammolarni yoz
6. career_yol — O'zbekiston IT/biznes bozorida real imkoniyatlarni yoz
7. O'zbek tilida yoz, professional va aniq
""".strip()


# ╔══════════════════════════════════════════════════════════════╗
# ║                     SCORING ENGINE                          ║
# ╚══════════════════════════════════════════════════════════════╝

WEIGHTS = {
    "grant_ball":   0.30,   # Ball mos kelishi — eng muhim
    "budget":       0.25,   # Budget mos kelishi
    "interest":     0.25,   # Yo'nalish mos kelishi
    "certificate":  0.10,   # Sertifikat bonus/minus
    "tur":          0.10,   # Universitet turi (davlat/xususiy/xorijiy)
}


def score_grant_ball(user_ball: int, uni: dict) -> float:
    """
    Foydalanuvchi balli universitetning grant diapazoniga qanchalik mos?
    Qaytaradi: 0.0 — 1.0
    """
    min_b = uni["grant_ball"]["min"]
    max_b = uni["grant_ball"]["max"]

    # Ichki imtihon yoki sertifikat talab qiluvchi (ball yo'q)
    if min_b is None or max_b is None:
        return 0.5

    if user_ball >= max_b:
        return 1.0                                          # Grant olish ehtimoli katta
    elif user_ball >= min_b:
        ratio = (user_ball - min_b) / max((max_b - min_b), 1)
        return round(0.5 + ratio * 0.5, 3)                 # Diapazon ichida — proporsional
    elif user_ball >= min_b - 10:
        return 0.25                                         # Yaqin, lekin pastda
    else:
        return 0.0                                          # Juda past


def score_budget(user_budget: int, uni: dict) -> float:
    """
    Foydalanuvchi budgeti kontrakt summasiga mosmi?
    user_budget: mln so'mda
    Qaytaradi: 0.0 — 1.0
    """
    min_k = uni["kontrakt_summasi"]["min"]
    max_k = uni["kontrakt_summasi"]["max"]

    if min_k is None or max_k is None:
        return 0.5

    if user_budget >= max_k:
        return 1.0                                          # Hech qiynalmaydi
    elif user_budget >= min_k:
        ratio = (user_budget - min_k) / max((max_k - min_k), 1)
        return round(0.5 + ratio * 0.5, 3)                 # Yetarli lekin qiyin
    elif user_budget >= min_k * 0.8:
        return 0.25                                         # Deyarli yetadi
    else:
        return 0.0                                          # Budget yetmaydi


def score_interest(user_interests: list, uni: dict) -> float:
    """
    Foydalanuvchi qiziqishlari universitetning yo'nalishlari bilan qancha mos?
    Qaytaradi: 0.0 — 1.0
    """
    if not user_interests:
        return 0.5

    uni_yonalishlar = [y.lower() for y in uni["yonalishlar"]]
    matches = sum(
        1 for interest in user_interests
        if any(interest.lower() in y or y in interest.lower()
               for y in uni_yonalishlar)
    )
    return round(min(matches / len(user_interests), 1.0), 3)


def score_certificate(user_certs: list, uni: dict) -> float:
    """
    Sertifikat talabini baholaydi.
    Qaytaradi: 0.0 — 1.0
    """
    required = uni.get("sertifikat_talab", [])
    user_certs_upper = [c.upper() for c in user_certs]

    if not required:
        return 0.8                                          # Talab yo'q — neytral

    has_required = any(
        req.upper() in cert
        for req in required
        for cert in user_certs_upper
    )
    return 1.0 if has_required else 0.1                    # Yo'q bo'lsa juda past


def score_tur(user_type: str, uni: dict) -> float:
    """
    Foydalanuvchi tanlagan universitet turi mos kelishini baholaydi.
    Qaytaradi: 0.0 — 1.0
    """
    uni_tur = uni.get("tur", "davlat")
    user_type = user_type.lower()

    if user_type == "hammasi":
        return 0.8
    if user_type == uni_tur:
        return 1.0
    return 0.3


def calculate_score(user: dict, uni: dict) -> dict:
    """
    Bitta universitet uchun to'liq score hisoblaydi.

    user = {
        "ball":      178,
        "budget":    25,           # mln so'mda
        "interests": ["IT", "AI"],
        "certs":     ["IELTS"],
        "type":      "davlat",     # davlat | xususiy | xorijiy | hammasi
        "country":   "Uzbekistan"
    }
    """
    s_ball  = score_grant_ball(user["ball"],    uni)
    s_bud   = score_budget(user["budget"],      uni)
    s_int   = score_interest(user["interests"], uni)
    s_cert  = score_certificate(user["certs"],  uni)
    s_tur   = score_tur(user["type"],           uni)

    total = (
        s_ball * WEIGHTS["grant_ball"] +
        s_bud  * WEIGHTS["budget"]     +
        s_int  * WEIGHTS["interest"]   +
        s_cert * WEIGHTS["certificate"]+
        s_tur  * WEIGHTS["tur"]
    )

    # Grant imkoniyatini aniqlash
    min_b = uni["grant_ball"]["min"]
    max_b = uni["grant_ball"]["max"]

    if min_b is None:
        grant_status = "Yo'q (ichki imtihon)"
    elif user["ball"] >= max_b:
        grant_status = "Yuqori"
    elif user["ball"] >= min_b:
        grant_status = "O'rta"
    elif user["ball"] >= min_b - 15:
        grant_status = "Past"
    else:
        grant_status = "Yo'q"

    return {
        "universitet":     uni["universitet"],
        "website":         uni["website"],
        "score":           round(total * 100, 2),
        "grant_status":    grant_status,
        "grant_ball_range": f"{min_b}-{max_b}" if min_b else "Ichki imtihon",
        "kontrakt_summasi": f"{uni['kontrakt_summasi']['min']}-{uni['kontrakt_summasi']['max']} mln",
        "yonalishlar":     uni["yonalishlar"],
        "tur":             uni["tur"],
        "breakdown": {
            "grant_ball":  round(s_ball * 100),
            "budget":      round(s_bud  * 100),
            "interest":    round(s_int  * 100),
            "certificate": round(s_cert * 100),
            "tur":         round(s_tur  * 100),
        }
    }


def rank_universities(user: dict, top_n: int = 5) -> list:
    """Barcha 30 universitetni score bo'yicha tartiblaydi, top N ni qaytaradi."""
    results = [calculate_score(user, uni) for uni in UNIVERSITIES]
    results.sort(key=lambda x: x["score"], reverse=True)
    return results[:top_n]


# ╔══════════════════════════════════════════════════════════════╗
# ║                     PROMPT BUILDER                          ║
# ╚══════════════════════════════════════════════════════════════╝

def build_prompt(user: dict, ranked: list) -> str:
    """Scoring natijalarini Qwen ga yuboriladigan so'rovga aylantiradi."""

    profile = f"""
TALABA PROFILI:
- DTM balli:        {user['ball']}
- Budget:           {user['budget']} mln so'm
- Qiziqishlari:     {', '.join(user['interests'])}
- Sertifikatlar:    {', '.join(user['certs']) if user['certs'] else "Yo'q"}
- Universitet turi: {user['type']}
- Davlat:           {user['country']}
- Karyera maqsadi:  {user.get('career_goal', "Ko'rsatilmagan")}
""".strip()

    unis_text = "\n\nSCORING NATIJALARI (yuqoridan pastga):\n"

    for i, uni in enumerate(ranked, 1):
        b = uni["breakdown"]
        unis_text += f"""
{i}. {uni['universitet']}
   Umumiy moslik: {uni['score']}%
   Grant holati:  {uni['grant_status']} (ball diapazoni: {uni['grant_ball_range']})
   Kontrakt:      {uni['kontrakt_summasi']}
   Yo'nalishlar:  {', '.join(uni['yonalishlar'])}
   Website:       {uni['website']}
   Breakdown:
     - Grant ball mos kelishi : {b['grant_ball']}%
     - Budget mos kelishi     : {b['budget']}%
     - Qiziqish mos kelishi   : {b['interest']}%
     - Sertifikat             : {b['certificate']}%
     - Universitet turi       : {b['tur']}%
"""

    return (
        profile
        + unis_text
        + "\nYuqoridagi ma'lumotlar asosida JSON formatda tavsiyalar ber."
    )


# ╔══════════════════════════════════════════════════════════════╗
# ║                       FLASK API                             ║
# ╚══════════════════════════════════════════════════════════════╝

OLLAMA_URL = "http://localhost:11434/api/chat"


@app.route("/recommend", methods=["POST"])
def recommend():
    """
    Asosiy endpoint. POST /recommend

    Body (JSON):
    {
        "ball":         178,
        "budget":       25,
        "interests":    ["IT", "AI"],
        "certs":        ["IELTS"],
        "type":         "davlat",
        "country":      "Uzbekistan",
        "career_goal":  "Backend dasturchi bo'lmoqchiman",
        "top_n":        5
    }
    """
    data = request.json or {}

    user = {
        "ball":         data.get("ball",        150),
        "budget":       data.get("budget",       20),
        "interests":    data.get("interests",    []),
        "certs":        data.get("certs",        []),
        "type":         data.get("type",         "hammasi"),
        "country":      data.get("country",      "Uzbekistan"),
        "career_goal":  data.get("career_goal",  ""),
    }
    top_n = data.get("top_n", 5)

    # ── 1. Scoring ──────────────────────────────────────────────
    ranked = rank_universities(user, top_n=top_n)

    # ── 2. Prompt ───────────────────────────────────────────────
    prompt = build_prompt(user, ranked)

    # ── 3. Qwen ─────────────────────────────────────────────────
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "qwen2.5:7b",
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user",   "content": prompt}
                ],
                "stream": False,
                "format": "json",
                "options": {"temperature": 0.3}
            },
            timeout=60
        )
        response.raise_for_status()

        ai_text = response.json()["message"]["content"]
        ai_result = json.loads(ai_text)

        return jsonify({
            "success":   True,
            "ranking":   ranked,
            "ai_result": ai_result
        })

    except requests.exceptions.Timeout:
        return jsonify({"success": False, "error": "Ollama timeout (60s)"}), 504

    except requests.exceptions.ConnectionError:
        return jsonify({"success": False, "error": "Ollama server ishlamayapti"}), 503

    except json.JSONDecodeError as e:
        return jsonify({"success": False, "error": f"AI JSON xatosi: {str(e)}"}), 500

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/universities", methods=["GET"])
def get_universities():
    """Barcha universitetlar ro'yxati. GET /universities"""
    return jsonify({"count": len(UNIVERSITIES), "data": UNIVERSITIES})


@app.route("/score", methods=["POST"])
def score_only():
    """
    Faqat scoring — Qwen chaqirmasdan. GET /score
    Tezkor natija uchun ishlatiladi.
    """
    data = request.json or {}
    user = {
        "ball":      data.get("ball",      150),
        "budget":    data.get("budget",     20),
        "interests": data.get("interests",  []),
        "certs":     data.get("certs",      []),
        "type":      data.get("type",       "hammasi"),
        "country":   data.get("country",    "Uzbekistan"),
    }
    top_n  = data.get("top_n", 10)
    ranked = rank_universities(user, top_n=top_n)
    return jsonify({"success": True, "ranking": ranked})


@app.route("/health", methods=["GET"])
def health():
    """Server holati. GET /health"""
    return jsonify({
        "status":            "ok",
        "universities_count": len(UNIVERSITIES),
        "ollama_url":         OLLAMA_URL
    })


# ╔══════════════════════════════════════════════════════════════╗
# ║                         START                               ║
# ╚══════════════════════════════════════════════════════════════╝

if __name__ == "__main__":
    app.run(debug=True, port=5000)
