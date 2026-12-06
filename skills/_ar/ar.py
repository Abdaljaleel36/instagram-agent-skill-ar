"""
ar.py - shared Arabic helpers for the Arabic edition of instagram-agent-skill.

Added by the Arabic edition (not in the original). Everything here is plain
string handling, local, no network.

  normalize(text)   Arabic-Indic digits -> 0-9 (and with punct=True Arabic
                    punctuation -> ASCII twins), harakat and tatweel removed. Letters are untouched,
                    so what the user sees is still their own spelling.
  fold(text)        a matching key: alef/yaa/taa-marbuta variants collapsed.
                    Use it for lexicon lookups, never for display.
  is_arabic(text)   True when most letters are Arabic script.
  hit(token, vocab) token (or token minus one common clitic) is in vocab.
  WORD_RE           a word: Unicode letters/digits plus $ % ' - (so 80,000 and
                    "hookscore" and "الأداة" are each one word).
"""
import re

_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
_PUNCT = str.maketrans({"،": ",", "؛": ";", "؟": "?", "٫": ".", "٬": ","})
_MARKS = re.compile("[\u064B-\u065F\u0670\u0640]")
_FOLD = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ة": "ه",
                       "ؤ": "و", "ئ": "ي", "گ": "ك", "پ": "ب", "چ": "ج", "ڤ": "ف"})
AR_LETTER = re.compile("[\u0621-\u064A\u066E-\u06D3\u06FA-\u06FF]")
WORD_RE = re.compile(r"[\w$%'’-]+", re.UNICODE)
PREFIXES = ("وال", "بال", "فال", "لل", "ال", "و", "ف", "ب", "ل", "ك")


def normalize(text, punct=False):
    """Digits and marks only by default, so output keeps the user's own text."""
    text = _MARKS.sub("", text.translate(_DIGITS))
    return text.translate(_PUNCT) if punct else text


def fold(text):
    return normalize(text).translate(_FOLD).lower()


def is_arabic(text):
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return False
    return sum(1 for c in letters if AR_LETTER.match(c)) / len(letters) > 0.3


def vocab(words):
    return {fold(w) for w in words}


def hit(token, vocabulary):
    t = fold(token)
    if t in vocabulary:
        return True
    for p in PREFIXES:
        if t.startswith(p) and len(t) - len(p) >= 2 and t[len(p):] in vocabulary:
            return True
    return False


# --- lexicons (hand-written; see ARABIC.md for what is and is not validated) ---
SPOKEN_NUMBERS = vocab("""صفر اثنين اتنين ثنتين ثلاث ثلاثة تلات تلاتة اربع اربعة اربعه خمس خمسة
ست ستة سبع سبعة ثمان ثمانية تمانية تسع تسعة عشر عشرة عشرين ثلاثين اربعين خمسين ستين سبعين
ثمانين تسعين مئة مية ميه مائة الف الاف ملايين مليون مليار نص نصف ضعف اضعاف مرتين ثلاثة""".split())
MONEY_WORDS = vocab("""دولار دولارات دينار دنانير ريال درهم يورو فلوس مصاري مال راتب رواتب ربح
ارباح خسارة دخل مبيعات بالمئة بالمية بالميه سعر اسعار""".split())
STAKES = vocab("""وقف توقف لا ما مش لن ابدا غلط خطا اخطاء خسرت خسر خسارة كلفني كلفتني تكلفة فشل
فشلت فشلنا حدا مجاني مجانا مجانية ممنوع اسوا اسوأ اسواء سر سري مخفي كذب كذبة الحقيقة
خطر خطير تحذير ندمت قبل بدون بس لكن الا مشكلة مشاكل خدعة نصب ضاع ضيعت حذف احذف مسح
اترك انتبه احذر ابدلت استبدل يستبدل بدل مقابل ضد مقارنة اخر اول اقوى افضل اسرع اسوا
مو غير ولا خلاص اخيرا فعلا فعلياً حتى فقط بس مجرد لسه""".split())
WEAK_OPENERS = [fold(x) for x in [
    "اهلا", "مرحبا", "السلام عليكم", "هلا", "يا شباب", "يا جماعة", "يا جماعه", "طيب",
    "يعني", "اليوم", "في هذا الفيديو", "في هالفيديو", "في هذا الريل", "بدي احكي", "بدي اوريكم",
    "بدي اشرح", "هل تعرف", "هل", "تعرفوا", "كثير ناس", "في حاجة", "هذا هو", "هاد",
    "بسم الله", "شو رايكم", "حبيت", "حابب", "واحد من", "تخيل"]]
IMPERATIVES = vocab("""وقف قف انسخ احذف جرب جربوا شوف شوفوا اقرا احفظ استخدم ابني اكتب ابعت خذ
ابدا اترك شغل افحص لا انتبه احذر حمل نزل علق سجل راجع تأكد تاكد اسرق""".split())
SECOND_PERSON = vocab("""انت انتم انتو انتي انتا حضرتك عندك لك لكم عليك معك بدك بدكم شغلك حسابك
صفحتك فيديوك ريلك جهازك وقتك فلوسك""".split())
FIRST_PERSON = vocab("""انا نحن احنا عندي بدي معي شغلي حسابي صفحتي جربت اختبرت خسرت عملت سويت
لقيت نزلت بنيت صورت اشتغلت دفعت وفرت""".split())
ASK_WORDS = ["اكتب كلمة", "علق", "علّق", "احفظ", "شارك", "تابع", "الرابط", "ابعت", "راسلني",
             "رسالة خاصة", "خاص"]
# Latin tokens inside Arabic text (tool names, brands, model names) count as
# "names", the way capitalised words do in English. Arabic has no capitals.
LATIN_NAME = re.compile(r"(?<![A-Za-z])[A-Za-z][A-Za-z0-9.+-]{2,}")
