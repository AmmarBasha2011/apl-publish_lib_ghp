"""مولّد تلقائياً — مكتبة publish_lib_ghp لـ APL.

مكتبة publish_lib_ghp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية publish_lib_ghp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PUBLISH_LIB_GHP_FUNCS = {
    "بوبليش_ليب_غب_جريتينج_جريتينج": "publish_lib_ghp.greeting.Greeting",
    "بوبليش_ليب_غب_جريتينج_جريتينج_جلب_جريتينج_ويث_وقت": "publish_lib_ghp.greeting.Greeting.get_greeting_with_time",
    "بوبليش_ليب_غب_جريتينج_جريتينج_سي_جودبي": "publish_lib_ghp.greeting.Greeting.say_goodbye",
    "بوبليش_ليب_غب_جريتينج_جريتينج_سي_هيلو": "publish_lib_ghp.greeting.Greeting.say_hello",
    "بوبليش_ليب_غب_وبيراتيونس_وبيراتيونس": "publish_lib_ghp.operations.Operations",
    "بوبليش_ليب_غب_وبيراتيونس_وبيراتيونس_أضف": "publish_lib_ghp.operations.Operations.add",
}

PUBLISH_LIB_GHP_CONSTS = {
}

IMPORT_MODULES = ['publish_lib_ghp', 'publish_lib_ghp.greeting', 'publish_lib_ghp.operations']
IMPORT_CHECK = r"(?<![\w.])(?:publish_lib_ghp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PUBLISH_LIB_GHP_HELP = [
    "# publish_lib_ghp - مكتبة publish_lib_ghp للغة APL",
]

_PUBLISH_LIB_GHP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _publish_lib_ghp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PUBLISH_LIB_GHP_CONSTS:
        return PUBLISH_LIB_GHP_CONSTS[word]
    if word in PUBLISH_LIB_GHP_FUNCS:
        return PUBLISH_LIB_GHP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PUBLISH_LIB_GHP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PUBLISH_LIB_GHP_TOKEN.sub(_publish_lib_ghp_replace, text)
