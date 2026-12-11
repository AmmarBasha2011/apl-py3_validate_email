"""مولّد تلقائياً — مكتبة py3_validate_email لـ APL.

مكتبة validate_email للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية validate_email، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY3_VALIDATE_EMAIL_FUNCS = {
    "فاليدات_يميل_دنس_تشيك_دنس_تشيك": "validate_email.dns_check.dns_check",
    "فاليدات_يميل_دومينليست_تشيك_دومين_قائمة_فاليداتور": "validate_email.domainlist_check.DomainListValidator",
    "فاليدات_يميل_دومينليست_تشيك_دومين_قائمة_فاليداتور_ريلود_بويلتين_بلاكليست": "validate_email.domainlist_check.DomainListValidator.reload_builtin_blacklist",
    "فاليدات_يميل_ريجيكس_تشيك_ريجيكس_تشيك": "validate_email.regex_check.regex_check",
    "فاليدات_يميل_سمتب_تشيك_سمتب_تشيك": "validate_email.smtp_check.smtp_check",
    "فاليدات_يميل_وبداتير_بلاكليست_وبداتير": "validate_email.updater.BlacklistUpdater",
    "فاليدات_يميل_وبداتير_بلاكليست_وبداتير_بروسيس": "validate_email.updater.BlacklistUpdater.process",
    "فاليدات_يميل_وبداتير_حدّث_بويلتين_بلاكليست": "validate_email.updater.update_builtin_blacklist",
    "فاليدات_يميل_يكسيبتيونس_DNS_خطأ": "validate_email.exceptions.DNSError",
    "فاليدات_يميل_يكسيبتيونس_DNS_كونفيجوراتيون_خطأ": "validate_email.exceptions.DNSConfigurationError",
    "فاليدات_يميل_يكسيبتيونس_DNS_مهلة_خطأ": "validate_email.exceptions.DNSTimeoutError",
    "فاليدات_يميل_يكسيبتيونس_SMTP_تيمبوراري_خطأ": "validate_email.exceptions.SMTPTemporaryError",
    "فاليدات_يميل_يكسيبتيونس_SMTP_خطأ": "validate_email.exceptions.SMTPError",
    "فاليدات_يميل_يكسيبتيونس_SMTP_كومونيكاتيون_خطأ": "validate_email.exceptions.SMTPCommunicationError",
    "فاليدات_يميل_يكسيبتيونس_TLS_نيجوتياتيون_خطأ": "validate_email.exceptions.TLSNegotiationError",
    "فاليدات_يميل_يكسيبتيونس_ادريس_فورمات_خطأ": "validate_email.exceptions.AddressFormatError",
    "فاليدات_يميل_يكسيبتيونس_ادريس_نوت_ديليفيرابل_خطأ": "validate_email.exceptions.AddressNotDeliverableError",
    "فاليدات_يميل_يكسيبتيونس_باراميتير_خطأ": "validate_email.exceptions.ParameterError",
    "فاليدات_يميل_يكسيبتيونس_خطأ": "validate_email.exceptions.Error",
    "فاليدات_يميل_يكسيبتيونس_دومين_بلاكليستيد_خطأ": "validate_email.exceptions.DomainBlacklistedError",
    "فاليدات_يميل_يكسيبتيونس_دومين_نوت_فاوند_خطأ": "validate_email.exceptions.DomainNotFoundError",
    "فاليدات_يميل_يكسيبتيونس_فروم_ادريس_فورمات_خطأ": "validate_email.exceptions.FromAddressFormatError",
    "فاليدات_يميل_يكسيبتيونس_نو_MX_خطأ": "validate_email.exceptions.NoMXError",
    "فاليدات_يميل_يكسيبتيونس_نو_فاليد_MX_خطأ": "validate_email.exceptions.NoValidMXError",
    "فاليدات_يميل_يكسيبتيونس_نو_ناميسيرفير_خطأ": "validate_email.exceptions.NoNameserverError",
    "فاليدات_يميل_يكسيبتيونس_يميل_فاليداتيون_خطأ": "validate_email.exceptions.EmailValidationError",
    "فاليدات_يميل_يميل_ادريس_يميل_ادريس": "validate_email.email_address.EmailAddress",
}

PY3_VALIDATE_EMAIL_CONSTS = {
    "فاليدات_يميل_كونستانتس_يجنوريكاس": "validate_email.constants.IGNORECASE",
    "فاليدات_يميل_وبداتير_بلاكليست_URL": "validate_email.updater.BLACKLIST_URL",
}

IMPORT_MODULES = ['validate_email', 'validate_email.constants', 'validate_email.dns_check', 'validate_email.domainlist_check', 'validate_email.email_address', 'validate_email.exceptions', 'validate_email.regex_check', 'validate_email.smtp_check', 'validate_email.updater', 'validate_email.validate_email']
IMPORT_CHECK = r"(?<![\w.])(?:validate_email)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY3_VALIDATE_EMAIL_HELP = [
    "# py3_validate_email - مكتبة validate_email للغة APL",
]

_PY3_VALIDATE_EMAIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py3_validate_email_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY3_VALIDATE_EMAIL_CONSTS:
        return PY3_VALIDATE_EMAIL_CONSTS[word]
    if word in PY3_VALIDATE_EMAIL_FUNCS:
        return PY3_VALIDATE_EMAIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY3_VALIDATE_EMAIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY3_VALIDATE_EMAIL_TOKEN.sub(_py3_validate_email_replace, text)
