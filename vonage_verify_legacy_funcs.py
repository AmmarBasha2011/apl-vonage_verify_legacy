"""مولّد تلقائياً — مكتبة vonage_verify_legacy لـ APL.

مكتبة vonage_verify_legacy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vonage_verify_legacy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VONAGE_VERIFY_LEGACY_FUNCS = {
    "فوناج_فيريفي_ليجاسي_ريسبونسيس_بدء_فيريفيكاتيون_ريسبونس": "vonage_verify_legacy.responses.StartVerificationResponse",
    "فوناج_فيريفي_ليجاسي_ريسبونسيس_تشيك": "vonage_verify_legacy.responses.Check",
    "فوناج_فيريفي_ليجاسي_ريسبونسيس_تشيك_كود_ريسبونس": "vonage_verify_legacy.responses.CheckCodeResponse",
    "فوناج_فيريفي_ليجاسي_ريسبونسيس_فيريفي_ستاتوس": "vonage_verify_legacy.responses.VerifyStatus",
    "فوناج_فيريفي_ليجاسي_ريسبونسيس_فيريفي_كونترول_ستاتوس": "vonage_verify_legacy.responses.VerifyControlStatus",
    "فوناج_فيريفي_ليجاسي_ريسبونسيس_نيتورك_ونبلوك_ستاتوس": "vonage_verify_legacy.responses.NetworkUnblockStatus",
    "فوناج_فيريفي_ليجاسي_ريسبونسيس_يفينت": "vonage_verify_legacy.responses.Event",
    "فوناج_فيريفي_ليجاسي_ريكويستس_أساس_فيريفي_ريكويست": "vonage_verify_legacy.requests.BaseVerifyRequest",
    "فوناج_فيريفي_ليجاسي_ريكويستس_أساس_فيريفي_ريكويست_تشيك_يكسبيري_اند_التالي_يفينت_تيمينج": "vonage_verify_legacy.requests.BaseVerifyRequest.check_expiry_and_next_event_timing",
    "فوناج_فيريفي_ليجاسي_ريكويستس_بسد_2_ريكويست": "vonage_verify_legacy.requests.Psd2Request",
    "فوناج_فيريفي_ليجاسي_ريكويستس_فيريفي_ريكويست": "vonage_verify_legacy.requests.VerifyRequest",
    "فوناج_فيريفي_ليجاسي_فيريفي_ليجاسي_فيريفي_ليجاسي": "vonage_verify_legacy.verify_legacy.VerifyLegacy",
    "فوناج_فيريفي_ليجاسي_فيريفي_ليجاسي_فيريفي_ليجاسي_بدء_بسد_2_فيريفيكاتيون": "vonage_verify_legacy.verify_legacy.VerifyLegacy.start_psd2_verification",
    "فوناج_فيريفي_ليجاسي_فيريفي_ليجاسي_فيريفي_ليجاسي_بدء_فيريفيكاتيون": "vonage_verify_legacy.verify_legacy.VerifyLegacy.start_verification",
    "فوناج_فيريفي_ليجاسي_فيريفي_ليجاسي_فيريفي_ليجاسي_تريجير_التالي_يفينت": "vonage_verify_legacy.verify_legacy.VerifyLegacy.trigger_next_event",
    "فوناج_فيريفي_ليجاسي_فيريفي_ليجاسي_فيريفي_ليجاسي_تشيك_كود": "vonage_verify_legacy.verify_legacy.VerifyLegacy.check_code",
    "فوناج_فيريفي_ليجاسي_فيريفي_ليجاسي_فيريفي_ليجاسي_ريكويست_نيتورك_ونبلوك": "vonage_verify_legacy.verify_legacy.VerifyLegacy.request_network_unblock",
    "فوناج_فيريفي_ليجاسي_فيريفي_ليجاسي_فيريفي_ليجاسي_سيرتش": "vonage_verify_legacy.verify_legacy.VerifyLegacy.search",
    "فوناج_فيريفي_ليجاسي_فيريفي_ليجاسي_فيريفي_ليجاسي_كانسيل_فيريفيكاتيون": "vonage_verify_legacy.verify_legacy.VerifyLegacy.cancel_verification",
    "فوناج_فيريفي_ليجاسي_لانجواج_كوديس_بسد_2_لانجواج_كود": "vonage_verify_legacy.language_codes.Psd2LanguageCode",
    "فوناج_فيريفي_ليجاسي_لانجواج_كوديس_لانجواج_كود": "vonage_verify_legacy.language_codes.LanguageCode",
    "فوناج_فيريفي_ليجاسي_يرورس_فيريفي_خطأ": "vonage_verify_legacy.errors.VerifyError",
}

VONAGE_VERIFY_LEGACY_CONSTS = {
}

IMPORT_MODULES = ['vonage_verify_legacy', 'vonage_verify_legacy.errors', 'vonage_verify_legacy.language_codes', 'vonage_verify_legacy.requests', 'vonage_verify_legacy.responses', 'vonage_verify_legacy.verify_legacy']
IMPORT_CHECK = r"(?<![\w.])(?:vonage_verify_legacy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VONAGE_VERIFY_LEGACY_HELP = [
    "# vonage_verify_legacy - مكتبة vonage_verify_legacy للغة APL",
]

_VONAGE_VERIFY_LEGACY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vonage_verify_legacy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VONAGE_VERIFY_LEGACY_CONSTS:
        return VONAGE_VERIFY_LEGACY_CONSTS[word]
    if word in VONAGE_VERIFY_LEGACY_FUNCS:
        return VONAGE_VERIFY_LEGACY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VONAGE_VERIFY_LEGACY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VONAGE_VERIFY_LEGACY_TOKEN.sub(_vonage_verify_legacy_replace, text)
