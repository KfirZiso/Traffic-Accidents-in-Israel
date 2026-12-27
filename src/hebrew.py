### CODE BY CLAUDE ###
"""עברית בגרפים בלי "כתב מראה".

matplotlib מגרסה 3.11 יודע לכתוב עברית מימין לשמאל בעצמו. בגרסאות ישנות יותר (למשל ב־Google Colab)
האותיות יוצאות הפוכות, כמו במראה. כאן, רק בגרסה ישנה, כל טקסט בגרף עובר דרך python-bidi לפני הציור:
כותרות, צירים, מקרא ותוויות. כך אותה מחברת נראית נכון בכל מחשב.
"""
import re
import subprocess
import sys

import matplotlib
from matplotlib.text import Text

_HEBREW = re.compile(r"[\u0590-\u05FF]")


def _needs_fix() -> bool:
    major, minor = (int(x) for x in matplotlib.__version__.split(".")[:2])
    return (major, minor) < (3, 11)


def fix_hebrew() -> str:
    """להריץ פעם אחת בתחילת המחברת. מחזיר הודעה קצרה על מה שנעשה."""
    if not _needs_fix():
        return f"matplotlib {matplotlib.__version__}: עברית נתמכת, אין צורך בתיקון"
    if getattr(Text.set_text, "_hebrew_fixed", False):
        return "התיקון כבר פעיל"
    try:
        from bidi.algorithm import get_display
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "python-bidi"], check=True)
        from bidi.algorithm import get_display

    original = Text.set_text

    def set_text(self, s):
        if isinstance(s, str) and _HEBREW.search(s):
            # כל שורה בנפרד, כדי שכותרת של כמה שורות לא תתהפך בין השורות
            s = "\n".join(get_display(line) for line in s.split("\n"))
        return original(self, s)

    set_text._hebrew_fixed = True
    Text.set_text = set_text
    return f"matplotlib {matplotlib.__version__}: הופעל תיקון לעברית (python-bidi)"
####
