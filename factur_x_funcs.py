"""مولّد تلقائياً — مكتبة factur_x لـ APL.

مكتبة facturx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية facturx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FACTUR_X_FUNCS = {
    "فاكتوركس_بارس_كسمل_بارس_وبل_سي_كسمل": "facturx.parse_xml.parse_ubl_cii_xml",
    "فاكتوركس_بارس_كسمل_بيانات_قاموس_إلى_جسون": "facturx.parse_xml.data_dict_to_json",
    "فاكتوركس_سكريبتس_بدفجين_بدفجين": "facturx.scripts.pdfgen.pdfgen",
    "فاكتوركس_سكريبتس_بدفجين_شغّل": "facturx.scripts.pdfgen.run",
    "فاكتوركس_سكريبتس_بدفجين_مين": "facturx.scripts.pdfgen.main",
    "فاكتوركس_سكريبتس_بدفيكستراكتكسمل_بدفيكستراكتكسمل": "facturx.scripts.pdfextractxml.pdfextractxml",
    "فاكتوركس_سكريبتس_بدفيكستراكتكسمل_شغّل": "facturx.scripts.pdfextractxml.run",
    "فاكتوركس_سكريبتس_بدفيكستراكتكسمل_مين": "facturx.scripts.pdfextractxml.main",
    "فاكتوركس_سكريبتس_كسملتشيك_شغّل": "facturx.scripts.xmlcheck.run",
    "فاكتوركس_سكريبتس_كسملتشيك_كسملتشيك": "facturx.scripts.xmlcheck.xmlcheck",
    "فاكتوركس_سكريبتس_كسملتشيك_مين": "facturx.scripts.xmlcheck.main",
    "فاكتوركس_سكريبتس_كونفيرت_شغّل": "facturx.scripts.convert.run",
    "فاكتوركس_سكريبتس_كونفيرت_كونفيرت": "facturx.scripts.convert.convert",
    "فاكتوركس_سكريبتس_كونفيرت_مين": "facturx.scripts.convert.main",
    "فاكتوركس_سكريبتس_ويبسيرفيك_جينيرات_فاكتوركس": "facturx.scripts.webservice.generate_facturx",
    "فاكتوركس_سكريبتس_ويبسيرفيك_شغّل": "facturx.scripts.webservice.run",
    "فاكتوركس_سكريبتس_ويبسيرفيك_مين": "facturx.scripts.webservice.main",
    "فاكتوركس_فاكتوركس_جلب_فاكتوركس_كسمل_فروم_بدف": "facturx.facturx.get_facturx_xml_from_pdf",
    "فاكتوركس_فاكتوركس_جلب_فاكتوركس_ليفيل": "facturx.facturx.get_facturx_level",
    "فاكتوركس_فاكتوركس_جلب_فلافور": "facturx.facturx.get_flavor",
    "فاكتوركس_فاكتوركس_جلب_كسمل_فروم_بدف": "facturx.facturx.get_xml_from_pdf",
    "فاكتوركس_فاكتوركس_جلب_كسمل_ناميسباسيس": "facturx.facturx.get_xml_namespaces",
    "فاكتوركس_فاكتوركس_جلب_ليفيل": "facturx.facturx.get_level",
    "فاكتوركس_فاكتوركس_جلب_ورديركس_كسمل_فروم_بدف": "facturx.facturx.get_orderx_xml_from_pdf",
    "فاكتوركس_فاكتوركس_جلب_ورديركس_نوع": "facturx.facturx.get_orderx_type",
    "فاكتوركس_فاكتوركس_جينيرات_فروم_بيناري": "facturx.facturx.generate_from_binary",
    "فاكتوركس_فاكتوركس_جينيرات_فروم_ملف": "facturx.facturx.generate_from_file",
    "فاكتوركس_فاكتوركس_جينيرات_كسمب_بايتات": "facturx.facturx.generate_xmp_bytes",
    "فاكتوركس_فاكتوركس_جينيرات_كسمب_وبجيكت": "facturx.facturx.generate_xmp_object",
    "فاكتوركس_فاكتوركس_فاكتوركس_ستشيماترون_جلب_كوديدب_كسمل_ملف": "facturx.facturx.facturx_schematron_get_codedb_xml_file",
    "فاكتوركس_فاكتوركس_كسمل_تشيك_ستشيماترون": "facturx.facturx.xml_check_schematron",
    "فاكتوركس_فاكتوركس_كسمل_تشيك_كسد": "facturx.facturx.xml_check_xsd",
    "فاكتوركس_كونفيجور_سكريبت_تسجيل": "facturx.configure_script_logging",
    "فاكتوركس_ونتديد_ونتديد_4461_إلى_نص_كود": "facturx.untdid.untdid4461_to_text_code",
    "فاكتوركس_ونتديد_ونتديد_جلب_لابيل": "facturx.untdid.untdid_get_label",
}

FACTUR_X_CONSTS = {
    "فاكتوركس_بارس_كسمل_UBL_DATE_فورمات": "facturx.parse_xml.UBL_DATE_FORMAT",
    "فاكتوركس_بارس_كسمل_فاكتوركس_DATE_فورمات": "facturx.parse_xml.FACTURX_DATE_FORMAT",
    "فاكتوركس_سكريبتس_ويبسيرفيك_MAX_اتاتشمينتس": "facturx.scripts.webservice.MAX_ATTACHMENTS",
    "فاكتوركس_فاكتوركس_SAXON_سيرفير_افتراضي_URL": "facturx.facturx.SAXON_SERVER_DEFAULT_URL",
    "فاكتوركس_فاكتوركس_SAXON_سيرفير_مهلة": "facturx.facturx.SAXON_SERVER_TIMEOUT",
    "فاكتوركس_فاكتوركس_زوجفيرد_فيلينام": "facturx.facturx.ZUGFERD_FILENAME",
    "فاكتوركس_فاكتوركس_فاكتوركس_فيلينام": "facturx.facturx.FACTURX_FILENAME",
    "فاكتوركس_فاكتوركس_فيرسيون": "facturx.facturx.VERSION",
    "فاكتوركس_فاكتوركس_كريتور": "facturx.facturx.CREATOR",
    "فاكتوركس_فاكتوركس_ورديركس_فيلينام": "facturx.facturx.ORDERX_FILENAME",
}

IMPORT_MODULES = ['facturx', 'facturx.facturx', 'facturx.generate_xml', 'facturx.parse_xml', 'facturx.scripts.convert', 'facturx.scripts.pdfextractxml', 'facturx.scripts.pdfgen', 'facturx.scripts.webservice', 'facturx.scripts.xmlcheck', 'facturx.untdid']
IMPORT_CHECK = r"(?<![\w.])(?:facturx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FACTUR_X_HELP = [
    "# factur_x - مكتبة facturx للغة APL",
]

_FACTUR_X_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _factur_x_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FACTUR_X_CONSTS:
        return FACTUR_X_CONSTS[word]
    if word in FACTUR_X_FUNCS:
        return FACTUR_X_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FACTUR_X_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FACTUR_X_TOKEN.sub(_factur_x_replace, text)
