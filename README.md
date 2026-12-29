Last updated: 2026-12-11

# مكتبة py3_validate_email للغة APL

مكتبة validate_email للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `validate_email`.

## التثبيت

```
عمار مكتبة تحميل py3_validate_email
```

أو من داخل مشروعك:

```apl
استورد validate_email
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `validate_email`، فلازم تكون متسطبة:

```
pip install py3-validate-email
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 27، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاليدات_يميل_دنس_تشيك_دنس_تشيك` | `validate_email.dns_check.dns_check` | دالة |
| `فاليدات_يميل_دومينليست_تشيك_دومين_قائمة_فاليداتور` | `validate_email.domainlist_check.DomainListValidator` | دالة |
| `فاليدات_يميل_دومينليست_تشيك_دومين_قائمة_فاليداتور_ريلود_بويلتين_بلاكليست` | `validate_email.domainlist_check.DomainListValidator.reload_builtin_blacklist` | دالة |
| `فاليدات_يميل_ريجيكس_تشيك_ريجيكس_تشيك` | `validate_email.regex_check.regex_check` | دالة |
| `فاليدات_يميل_سمتب_تشيك_سمتب_تشيك` | `validate_email.smtp_check.smtp_check` | دالة |
| `فاليدات_يميل_وبداتير_بلاكليست_وبداتير` | `validate_email.updater.BlacklistUpdater` | دالة |
| `فاليدات_يميل_وبداتير_بلاكليست_وبداتير_بروسيس` | `validate_email.updater.BlacklistUpdater.process` | دالة |
| `فاليدات_يميل_وبداتير_حدّث_بويلتين_بلاكليست` | `validate_email.updater.update_builtin_blacklist` | دالة |
| `فاليدات_يميل_يكسيبتيونس_DNS_خطأ` | `validate_email.exceptions.DNSError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_DNS_كونفيجوراتيون_خطأ` | `validate_email.exceptions.DNSConfigurationError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_DNS_مهلة_خطأ` | `validate_email.exceptions.DNSTimeoutError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_SMTP_تيمبوراري_خطأ` | `validate_email.exceptions.SMTPTemporaryError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_SMTP_خطأ` | `validate_email.exceptions.SMTPError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_SMTP_كومونيكاتيون_خطأ` | `validate_email.exceptions.SMTPCommunicationError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_TLS_نيجوتياتيون_خطأ` | `validate_email.exceptions.TLSNegotiationError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_ادريس_فورمات_خطأ` | `validate_email.exceptions.AddressFormatError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_ادريس_نوت_ديليفيرابل_خطأ` | `validate_email.exceptions.AddressNotDeliverableError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_باراميتير_خطأ` | `validate_email.exceptions.ParameterError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_خطأ` | `validate_email.exceptions.Error` | دالة |
| `فاليدات_يميل_يكسيبتيونس_دومين_بلاكليستيد_خطأ` | `validate_email.exceptions.DomainBlacklistedError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_دومين_نوت_فاوند_خطأ` | `validate_email.exceptions.DomainNotFoundError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_فروم_ادريس_فورمات_خطأ` | `validate_email.exceptions.FromAddressFormatError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_نو_MX_خطأ` | `validate_email.exceptions.NoMXError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_نو_فاليد_MX_خطأ` | `validate_email.exceptions.NoValidMXError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_نو_ناميسيرفير_خطأ` | `validate_email.exceptions.NoNameserverError` | دالة |
| `فاليدات_يميل_يكسيبتيونس_يميل_فاليداتيون_خطأ` | `validate_email.exceptions.EmailValidationError` | دالة |
| `فاليدات_يميل_يميل_ادريس_يميل_ادريس` | `validate_email.email_address.EmailAddress` | دالة |
| `فاليدات_يميل_كونستانتس_يجنوريكاس` | `validate_email.constants.IGNORECASE` | ثابت |
| `فاليدات_يميل_وبداتير_بلاكليست_URL` | `validate_email.updater.BLACKLIST_URL` | ثابت |
