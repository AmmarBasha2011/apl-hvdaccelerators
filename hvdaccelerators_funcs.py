"""مولّد تلقائياً — مكتبة hvdaccelerators لـ APL.

مكتبة hvdaccelerators للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hvdaccelerators، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HVDACCELERATORS_FUNCS = {
    "هفداكسيليراتورس_فبدق_بدق_هاش_256": "hvdaccelerators.vpdq.PdqHash256",
    "هفداكسيليراتورس_فبدق_بدق_هاش_256_إلى_هيكس_نص": "hvdaccelerators.vpdq.PdqHash256.toHexString",
    "هفداكسيليراتورس_فبدق_بدق_هاش_256_فروم_هيكس_نص": "hvdaccelerators.vpdq.PdqHash256.fromHexString",
    "هفداكسيليراتورس_فبدق_بدق_هاش_256_هامينج_ديستانك_LE": "hvdaccelerators.vpdq.PdqHash256.hammingDistanceLE",
    "هفداكسيليراتورس_فبدق_فبدق_فيتور": "hvdaccelerators.vpdq.vpdqFeature",
    "هفداكسيليراتورس_فبدق_فبدق_فيتور_إلى_نص": "hvdaccelerators.vpdq.vpdqFeature.to_string",
    "هفداكسيليراتورس_فبدق_فبدق_فيتور_جلب_هاش": "hvdaccelerators.vpdq.vpdqFeature.get_hash",
    "هفداكسيليراتورس_فبدق_فبدق_فيتور_فروم_نص": "hvdaccelerators.vpdq.vpdqFeature.from_str",
    "هفداكسيليراتورس_فبدق_فبدق_هاش": "hvdaccelerators.vpdq.VpdqHash",
    "هفداكسيليراتورس_فبدق_فبدق_هاش_فروم_بايتات": "hvdaccelerators.vpdq.VpdqHash.from_bytes",
    "هفداكسيليراتورس_فبدق_فبدق_هاش_فروم_نص": "hvdaccelerators.vpdq.VpdqHash.from_string",
    "هفداكسيليراتورس_فبدق_فبدق_هاش_يمبتي": "hvdaccelerators.vpdq.VpdqHash.empty",
    "هفداكسيليراتورس_فبدق_فيديو_هاشير": "hvdaccelerators.vpdq.VideoHasher",
    "هفداكسيليراتورس_فبدق_فيديو_هاشير_فينيش": "hvdaccelerators.vpdq.VideoHasher.finish",
    "هفداكسيليراتورس_فبدق_فيديو_هاشير_هاش_فرام": "hvdaccelerators.vpdq.VideoHasher.hash_frame",
}

HVDACCELERATORS_CONSTS = {
}

IMPORT_MODULES = ['hvdaccelerators', 'hvdaccelerators.vpdq']
IMPORT_CHECK = r"(?<![\w.])(?:hvdaccelerators)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HVDACCELERATORS_HELP = [
    "# hvdaccelerators - مكتبة hvdaccelerators للغة APL",
]

_HVDACCELERATORS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hvdaccelerators_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HVDACCELERATORS_CONSTS:
        return HVDACCELERATORS_CONSTS[word]
    if word in HVDACCELERATORS_FUNCS:
        return HVDACCELERATORS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HVDACCELERATORS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HVDACCELERATORS_TOKEN.sub(_hvdaccelerators_replace, text)
