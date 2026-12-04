"""مولّد تلقائياً — مكتبة pyroscope_otel لـ APL.

مكتبة pyroscope للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyroscope، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYROSCOPE_OTEL_FUNCS = {
    "بيروسكوب_أضف_ثريد_تاج": "pyroscope.add_thread_tag",
    "بيروسكوب_إيقاف": "pyroscope.stop",
    "بيروسكوب_احذف_تاجس": "pyroscope.remove_tags",
    "بيروسكوب_احذف_ثريد_تاج": "pyroscope.remove_thread_tag",
    "بيروسكوب_بويلد_سوماري": "pyroscope.build_summary",
    "بيروسكوب_تاج": "pyroscope.tag",
    "بيروسكوب_تاج_غلاف": "pyroscope.tag_wrapper",
    "بيروسكوب_تشانج_اسم": "pyroscope.change_name",
    "بيروسكوب_تيست_لوجير": "pyroscope.test_logger",
    "بيروسكوب_رونتيم_اسم": "pyroscope.runtime_name",
    "بيروسكوب_رونتيم_فيرسيون": "pyroscope.runtime_version",
    "بيروسكوب_شوتدون": "pyroscope.shutdown",
    "بيروسكوب_كونفيجور": "pyroscope.configure",
    "بيروسكوب_كونفيجور_يكسبيريمينتال_ستاك_بروفيلير": "pyroscope.configure_experimental_stack_profiler",
    "بيروسكوب_وتيل_بيروسكوب_سبان_بروسيسور": "pyroscope.otel.PyroscopeSpanProcessor",
    "بيروسكوب_وتيل_بيروسكوب_سبان_بروسيسور_شوتدون": "pyroscope.otel.PyroscopeSpanProcessor.shutdown",
    "بيروسكوب_وتيل_بيروسكوب_سبان_بروسيسور_عند_بدء": "pyroscope.otel.PyroscopeSpanProcessor.on_start",
    "بيروسكوب_وتيل_بيروسكوب_سبان_بروسيسور_عند_نهاية": "pyroscope.otel.PyroscopeSpanProcessor.on_end",
    "بيروسكوب_وتيل_بيروسكوب_سبان_بروسيسور_فورك_فلوش": "pyroscope.otel.PyroscopeSpanProcessor.force_flush",
}

PYROSCOPE_OTEL_CONSTS = {
    "بيروسكوب_وتيل_SPAN_NAME_بيروسكوب_TAG_KEY": "pyroscope.otel.SPAN_NAME_PYROSCOPE_TAG_KEY",
    "بيروسكوب_وتيل_TRACE_ID_بيروسكوب_TAG_KEY": "pyroscope.otel.TRACE_ID_PYROSCOPE_TAG_KEY",
    "بيروسكوب_وتيل_بروفيل_ID_SPAN_اتريبوت_KEY": "pyroscope.otel.PROFILE_ID_SPAN_ATTRIBUTE_KEY",
    "بيروسكوب_وتيل_بروفيل_ID_بيروسكوب_TAG_KEY": "pyroscope.otel.PROFILE_ID_PYROSCOPE_TAG_KEY",
}

IMPORT_MODULES = ['pyroscope', 'pyroscope.otel']
IMPORT_CHECK = r"(?<![\w.])(?:pyroscope)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYROSCOPE_OTEL_HELP = [
    "# pyroscope_otel - مكتبة pyroscope للغة APL",
]

_PYROSCOPE_OTEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyroscope_otel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYROSCOPE_OTEL_CONSTS:
        return PYROSCOPE_OTEL_CONSTS[word]
    if word in PYROSCOPE_OTEL_FUNCS:
        return PYROSCOPE_OTEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYROSCOPE_OTEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYROSCOPE_OTEL_TOKEN.sub(_pyroscope_otel_replace, text)
