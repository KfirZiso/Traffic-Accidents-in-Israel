### CODE BY CLAUDE ###
"""שמות באנגלית לגרפים (החלטת הצוות, 27.12.2026: כותרות, צירים, מקרא ותוויות בגרפים באנגלית).

הטבלאות וההסברים במחברת נשארים בעברית. כאן רק התרגום של מה שמופיע בתוך גרף:
שם העמודה, שם החומרה, ושמות הקודים ממילון הלמ"ס (לפי מספר הטבלה במילון, כמו CODE_TABLE ב־data.py).
"""
from .data import CODE_TABLE

SEV_EN = {"קלה": "Light", "קשה": "Serious", "קטלנית": "Fatal"}

COLUMN_NAMES_EN = {
    "YEHIDA": "Police unit", "SUG_DEREH": "Road type", "HUMRAT_TEUNA": "Accident severity",
    "SUG_TEUNA": "Accident type", "HAD_MASLUL": "Single-carriageway road", "RAV_MASLUL": "Dual-carriageway road",
    "MEHIRUT_MUTERET": "Speed limit", "TKINUT": "Road condition", "ROHAV": "Road width",
    "SIMUN_TIMRUR": "Markings / signs", "TEURA": "Lighting", "MEZEG_AVIR": "Weather",
    "PNE_KVISH": "Road surface", "YOM_LAYLA": "Day / night", "YOM_BASHAVUA": "Day of week",
    "MAHOZ": "District", "NAFA": "Sub-district", "EZOR_TIVI": "Natural area", "SEMEL_YISHUV": "Settlement",
    "HOUR": "Hour", "HAS_ROAD_NUMBER": "Has road number", "URBAN": "Urban / non-urban",
    "JUNCTION": "Junction / not junction", "KVISH": "Road", "MASLUL": "Road layout (single / dual carriageway)",
    "THUM_GEOGRAFI": "Geographic scope", "HODESH_TEUNA": "Month", "SUG_YOM": "Type of day",
    "SUG_EZEM": "Object type", "MERHAK_EZEM": "Object distance", "LO_HAZA": "Pedestrian: not crossing",
    "OFEN_HAZIYA": "Pedestrian: crossing manner", "MEKOM_HAZIYA": "Pedestrian: crossing place",
    "KIVUN_HAZIYA": "Pedestrian: crossing direction", "ZURAT_ISHUV": "Settlement form",
    "STATUS_IGUN": "Location accuracy", "HAS_STREET": "Has street",
}

FLAG_EN = {
    "URBAN": {1: "Urban", 0: "Non-urban"},
    "JUNCTION": {1: "At junction", 0: "Not at junction"},
    "HAS_ROAD_NUMBER": {1: "Yes", 0: "No"},
}

# לפי מספר הטבלה במילון הקודים
CODES_EN = {
    5: {1: "Pedestrian hit", 2: "Front-to-side collision", 3: "Front-to-rear collision", 4: "Side-to-side collision",
        5: "Head-on collision", 6: "Hit a stopped vehicle", 7: "Hit a parked vehicle", 8: "Hit a fixed object",
        9: "Ran off road / onto sidewalk", 10: "Rollover", 11: "Skid", 12: "Passenger injured inside vehicle",
        13: "Fell from moving vehicle", 14: "Fire", 15: "Other", 17: "Rear-to-front collision",
        18: "Rear-to-side collision", 19: "Hit an animal", 20: "Hit by vehicle cargo"},
    # קוד 0 בעמודות המסלולים: לא רלוונטי (הדרך מהסוג השני)
    10: {0: "Not relevant (code 0)", 1: "One-way", 2: "Two-way, solid divider line", 3: "Two-way, no solid divider", 4: "Other",
         9: "Unknown no. of lanes"},
    11: {0: "Not relevant (code 0)", 1: "Painted median", 2: "Median with guardrail", 3: "Built median, no guardrail",
         4: "Unbuilt median", 5: "Other"},
    12: {0: "Unknown", 1: "Up to 50 km/h", 2: "60 km/h", 3: "70 km/h", 4: "80 km/h", 5: "90 km/h",
         6: "100 km/h", 7: "110 km/h", 8: "120 km/h"},
    16: {1: "Normal daylight", 2: "Limited visibility (weather)", 3: "Night, lights on",
         4: "Lighting faulty / off", 5: "Night, no lighting", 6: "Night, unknown",
         7: "Night, lights ok, limited visibility", 8: "Night, lights faulty, limited visibility",
         9: "Night, no lights, limited visibility", 10: "Twilight", 11: "Day, unknown"},
    18: {1: "Clear", 2: "Rainy", 3: "Hot / dry", 4: "Foggy", 5: "Other", 6: "Snow", 7: "Hail", 8: "Haze",
         9: "Unknown", 10: "Cloudy"},
    19: {1: "Dry", 2: "Wet (water)", 3: "Slippery substance", 4: "Mud", 5: "Sand or gravel", 6: "Other",
         7: "Covered with slippery material", 9: "Unknown"},
    38: {1: "Day", 5: "Night"},
    39: {1: "Sunday", 2: "Monday", 3: "Tuesday", 4: "Wednesday", 5: "Thursday", 6: "Friday", 7: "Saturday"},
    77: {1: "Jerusalem", 2: "North", 3: "Haifa", 4: "Center", 5: "Tel Aviv", 6: "South",
         7: "Judea and Samaria", 8: "Gaza", 9: "Unknown"},
    80: {111: "Judean Mountains", 112: "Judean Lowland", 211: "Hula Valley", 212: "Eastern Upper Galilee",
         213: "Hatzor area", 221: "Kinarot", 222: "Eastern Lower Galilee", 231: "Beit She'an Valley",
         232: "Harod Valley", 233: "Ramat Kochav", 234: "Jezreel Valley", 235: "Yokneam area",
         236: "Ramat Menashe", 237: "Nazareth-Tir'an Mountains", 241: "Shefa-'Amr area", 242: "Karmiel area",
         243: "Yehiam area", 244: "Eilon area", 245: "Nahariya area", 246: "Akko area", 291: "Hermon area",
         292: "Northern Golan", 293: "Central Golan", 294: "Southern Golan", 311: "Haifa area",
         321: "Carmel Coast", 322: "Zikhron Ya'akov area", 323: "Mount Alexander", 324: "Hadera area",
         411: "Western Sharon", 412: "Eastern Sharon", 421: "Southern Sharon", 422: "Petah Tikva area",
         431: "Modi'in area", 432: "Ramla area", 441: "Rehovot area", 442: "Rishon LeZion area",
         511: "Tel Aviv area", 512: "Ramat Gan area", 513: "Holon area", 611: "Malakhi area",
         612: "Lachish area", 613: "Ashdod area", 614: "Ashkelon area", 621: "Gerar area", 622: "Besor area",
         623: "Be'er Sheva area", 624: "Dead Sea area", 625: "Arava area", 626: "Northern Negev Mountain",
         627: "Southern Negev Mountain", 710: "Jenin sub-district", 720: "Nablus sub-district",
         730: "Tulkarm sub-district", 740: "Ramallah sub-district", 750: "Jordan (Jericho) sub-district",
         760: "Bethlehem sub-district", 770: "Hebron sub-district", 800: "Rafah sub-district",
         810: "Gaza sub-district", 820: "Khan Yunis sub-district", 860: "Jabalia sub-district",
         870: "Deir al-Balah sub-district"},
}

# רק היישובים שמופיעים בגרפים (הערים הגדולות). יישוב אחר יופיע כ־"Settlement <קוד>".
SETTLEMENTS_EN = {0: "Not in a settlement", 3000: "Jerusalem", 5000: "Tel Aviv-Yafo", 4000: "Haifa",
                  7900: "Petah Tikva", 7400: "Netanya", 70: "Ashdod", 9000: "Be'er Sheva", 6600: "Holon"}


def label_en(col: str, code) -> str:
    """השם באנגלית של קוד אחד (לגרפים)."""
    if col in FLAG_EN:
        return FLAG_EN[col].get(code, f"code {code}")
    if col == "SEMEL_YISHUV":
        return SETTLEMENTS_EN.get(code, f"Settlement {code}")
    if col == "KVISH":
        return "No road (inside a settlement)" if code == 0 else f"Road {code}"
    if col == "HOUR":
        return f"{int(code):02d}:00"
    if col == "MASLUL":
        if code == 10:
            return "Unknown"
        if code > 10:
            return "Dual: " + CODES_EN[11].get(code - 10, f"code {code - 10}")
        return "Single: " + CODES_EN[10].get(code, f"code {code}")
    if col == "HODESH_TEUNA":
        return ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][int(code) - 1]
    if col == "THUM_GEOGRAFI":
        return {1: "Israel (without Judea and Samaria)", 2: "Judea and Samaria"}.get(code, f"code {code}")
    return CODES_EN.get(CODE_TABLE.get(col), {}).get(code, f"code {code}")


def col_en(col: str) -> str:
    return COLUMN_NAMES_EN.get(col, col)


# שמות שנוצרים במחברת בעברית ומופיעים בגרפים (שיטות איזון, Baseline, קבוצות)
TEXT_EN = {
    "בלי טיפול": "No balancing",
    "Baseline: ניחוש לפי השכיחות": "Baseline: guess by frequency",
    "Baseline: תמיד 'קלה'": "Baseline: always 'Light'",
    "מאוחד: קטן (פחות מ־30)": "Small (<30), grouped",
    "אין כביש (בתוך יישוב)": "No road (inside a settlement)",
    "לא ביישוב (קוד 0)": "Not in a settlement",
    "שאר היישובים": "Other settlements",
    "כל הארץ": "All of Israel",
    "כל התאונות": "All accidents",
}


def en(text: str) -> str:
    """תרגום של שם קבוצה/שיטה לגרף. מה שלא במילון נשאר כמו שהוא (למשל שמות מודלים באנגלית)."""
    return TEXT_EN.get(text, text)
####
