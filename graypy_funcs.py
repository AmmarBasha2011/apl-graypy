"""مولّد تلقائياً — مكتبة graypy لـ APL.

مكتبة graypy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية graypy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAYPY_FUNCS = {
    "جريبي_هاندلير_GELF_ترونكاتينج_تشونكير": "graypy.handler.GELFTruncatingChunker",
    "جريبي_هاندلير_GELF_ترونكاتينج_تشونكير_جين_مقطع_وفيرفلو_جيلف_سجل": "graypy.handler.GELFTruncatingChunker.gen_chunk_overflow_gelf_log",
    "جريبي_هاندلير_GELF_ترونكاتينج_تشونكير_مقطع_ميساج": "graypy.handler.GELFTruncatingChunker.chunk_message",
    "جريبي_هاندلير_GELF_ترونكاتيون_فيلور_وارنينج": "graypy.handler.GELFTruncationFailureWarning",
    "جريبي_هاندلير_GELF_مقطع_وفيرفلو_وارنينج": "graypy.handler.GELFChunkOverflowWarning",
    "جريبي_هاندلير_GELF_وارنينج_تشونكير": "graypy.handler.GELFWarningChunker",
    "جريبي_هاندلير_GELF_وارنينج_تشونكير_مقطع_ميساج": "graypy.handler.GELFWarningChunker.chunk_message",
    "جريبي_هاندلير_أساس_GELF_تشونكير": "graypy.handler.BaseGELFChunker",
    "جريبي_هاندلير_أساس_GELF_تشونكير_مقطع_ميساج": "graypy.handler.BaseGELFChunker.chunk_message",
    "جريبي_هاندلير_أساس_GELF_هاندلير": "graypy.handler.BaseGELFHandler",
    "جريبي_هاندلير_أساس_GELF_هاندلير_ماك_بيكل": "graypy.handler.BaseGELFHandler.makePickle",
    "جريبي_هاندلير_جيلفتكب_هاندلير": "graypy.handler.GELFTCPHandler",
    "جريبي_هاندلير_جيلفتكب_هاندلير_ماك_بيكل": "graypy.handler.GELFTCPHandler.makePickle",
    "جريبي_هاندلير_جيلفتلس_هاندلير": "graypy.handler.GELFTLSHandler",
    "جريبي_هاندلير_جيلفتلس_هاندلير_ماك_سوكيت": "graypy.handler.GELFTLSHandler.makeSocket",
    "جريبي_هاندلير_جيلفهتب_هاندلير": "graypy.handler.GELFHTTPHandler",
    "جريبي_هاندلير_جيلفهتب_هاندلير_يميت": "graypy.handler.GELFHTTPHandler.emit",
    "جريبي_هاندلير_جيلفودب_هاندلير": "graypy.handler.GELFUDPHandler",
    "جريبي_هاندلير_جيلفودب_هاندلير_سيند": "graypy.handler.GELFUDPHandler.send",
}

GRAYPY_CONSTS = {
    "جريبي_LAN_CHUNK": "graypy.LAN_CHUNK",
    "جريبي_WAN_CHUNK": "graypy.WAN_CHUNK",
    "جريبي_هاندلير_GELF_MAX_CHUNK_رقم": "graypy.handler.GELF_MAX_CHUNK_NUMBER",
    "جريبي_هاندلير_LAN_CHUNK": "graypy.handler.LAN_CHUNK",
    "جريبي_هاندلير_WAN_CHUNK": "graypy.handler.WAN_CHUNK",
}

IMPORT_MODULES = ['graypy', 'graypy.handler']
IMPORT_CHECK = r"(?<![\w.])(?:graypy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAYPY_HELP = [
    "# graypy - مكتبة graypy للغة APL",
]

_GRAYPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _graypy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAYPY_CONSTS:
        return GRAYPY_CONSTS[word]
    if word in GRAYPY_FUNCS:
        return GRAYPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAYPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAYPY_TOKEN.sub(_graypy_replace, text)
