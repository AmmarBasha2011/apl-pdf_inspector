"""مولّد تلقائياً — مكتبة pdf_inspector لـ APL.

مكتبة pdf_inspector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdf_inspector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDF_INSPECTOR_FUNCS = {
    "بدف_ينسبيكتور_بدف_ينسبيكتور_بروسيس_بدف": "pdf_inspector.pdf_inspector.process_pdf",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_بروسيس_بدف_بايتات": "pdf_inspector.pdf_inspector.process_pdf_bytes",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_بروسيس_بدف_ويث_وكر": "pdf_inspector.pdf_inspector.process_pdf_with_ocr",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_بروسيس_بدف_ويث_وكر_بايتات": "pdf_inspector.pdf_inspector.process_pdf_with_ocr_bytes",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_ديتيكت_بدف": "pdf_inspector.pdf_inspector.detect_pdf",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_ديتيكت_بدف_بايتات": "pdf_inspector.pdf_inspector.detect_pdf_bytes",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_كلاسيفي_بدف": "pdf_inspector.pdf_inspector.classify_pdf",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_كلاسيفي_بدف_بايتات": "pdf_inspector.pdf_inspector.classify_pdf_bytes",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_يكستراكت_باجيس_ماركدون": "pdf_inspector.pdf_inspector.extract_pages_markdown",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_يكستراكت_باجيس_ماركدون_بايتات": "pdf_inspector.pdf_inspector.extract_pages_markdown_bytes",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_يكستراكت_ستروكتور_يليمينتس": "pdf_inspector.pdf_inspector.extract_structure_elements",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_يكستراكت_ستروكتور_يليمينتس_بايتات": "pdf_inspector.pdf_inspector.extract_structure_elements_bytes",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_يكستراكت_نص": "pdf_inspector.pdf_inspector.extract_text",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_يكستراكت_نص_بايتات": "pdf_inspector.pdf_inspector.extract_text_bytes",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_يكستراكت_نص_ويث_بوسيتيونس": "pdf_inspector.pdf_inspector.extract_text_with_positions",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_يكستراكت_نص_ويث_بوسيتيونس_اند_روتاتيونس": "pdf_inspector.pdf_inspector.extract_text_with_positions_and_rotations",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_يكستراكت_نص_ويث_بوسيتيونس_اند_روتاتيونس_بايتات": "pdf_inspector.pdf_inspector.extract_text_with_positions_and_rotations_bytes",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_يكستراكت_نص_ويث_بوسيتيونس_بايتات": "pdf_inspector.pdf_inspector.extract_text_with_positions_bytes",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_يكستراكت_نص_ين_ريجيونس": "pdf_inspector.pdf_inspector.extract_text_in_regions",
    "بدف_ينسبيكتور_بدف_ينسبيكتور_يكستراكت_نص_ين_ريجيونس_بايتات": "pdf_inspector.pdf_inspector.extract_text_in_regions_bytes",
}

PDF_INSPECTOR_CONSTS = {
}

IMPORT_MODULES = ['pdf_inspector', 'pdf_inspector.pdf_inspector']
IMPORT_CHECK = r"(?<![\w.])(?:pdf_inspector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDF_INSPECTOR_HELP = [
    "# pdf_inspector - مكتبة pdf_inspector للغة APL",
]

_PDF_INSPECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdf_inspector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDF_INSPECTOR_CONSTS:
        return PDF_INSPECTOR_CONSTS[word]
    if word in PDF_INSPECTOR_FUNCS:
        return PDF_INSPECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDF_INSPECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDF_INSPECTOR_TOKEN.sub(_pdf_inspector_replace, text)
