"""مولّد تلقائياً — مكتبة tap_py لـ APL.

مكتبة tap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TAP_PY_FUNCS = {
    "تاب_ادابتير_ادابتير": "tap.adapter.Adapter",
    "تاب_ادابتير_ادابتير_أضف_فيلور": "tap.adapter.Adapter.addFailure",
    "تاب_ادابتير_ادابتير_شورت_ديسكريبتيون": "tap.adapter.Adapter.shortDescription",
    "تاب_بارسير_بارسير": "tap.parser.Parser",
    "تاب_بارسير_بارسير_بارس": "tap.parser.Parser.parse",
    "تاب_بارسير_بارسير_بارس_ستدين": "tap.parser.Parser.parse_stdin",
    "تاب_بارسير_بارسير_بارس_سطر": "tap.parser.Parser.parse_line",
    "تاب_بارسير_بارسير_بارس_ملف": "tap.parser.Parser.parse_file",
    "تاب_بارسير_بارسير_بارس_نص": "tap.parser.Parser.parse_text",
    "تاب_تراكير_تراكير": "tap.tracker.Tracker",
    "تاب_تراكير_تراكير_أضف_سكيب": "tap.tracker.Tracker.add_skip",
    "تاب_تراكير_تراكير_أضف_نوت_وك": "tap.tracker.Tracker.add_not_ok",
    "تاب_تراكير_تراكير_أضف_وك": "tap.tracker.Tracker.add_ok",
    "تاب_تراكير_تراكير_جينيرات_تاب_ريبورت": "tap.tracker.Tracker.generate_tap_report",
    "تاب_تراكير_تراكير_جينيرات_تاب_ريبورتس": "tap.tracker.Tracker.generate_tap_reports",
    "تاب_تراكير_تراكير_ضبط_بلان": "tap.tracker.Tracker.set_plan",
    "تاب_ديريكتيف_ديريكتيف": "tap.directive.Directive",
    "تاب_روليس_روليس": "tap.rules.Rules",
    "تاب_روليس_روليس_تشيك": "tap.rules.Rules.check",
    "تاب_روليس_روليس_ساو_بلان": "tap.rules.Rules.saw_plan",
    "تاب_روليس_روليس_ساو_تيست": "tap.rules.Rules.saw_test",
    "تاب_روليس_روليس_ساو_فيرسيون_عند": "tap.rules.Rules.saw_version_at",
    "تاب_روليس_روليس_هاندل_بيل": "tap.rules.Rules.handle_bail",
    "تاب_روليس_روليس_هاندل_سكيبينج_بلان": "tap.rules.Rules.handle_skipping_plan",
    "تاب_روليس_روليس_هاندل_ملف_دويس_نوت_يكسيست": "tap.rules.Rules.handle_file_does_not_exist",
    "تاب_رونير_TAP_تيست_رونير": "tap.runner.TAPTestRunner",
    "تاب_رونير_TAP_تيست_رونير_ضبط_اوتدير": "tap.runner.TAPTestRunner.set_outdir",
    "تاب_رونير_TAP_تيست_رونير_ضبط_تدفق": "tap.runner.TAPTestRunner.set_stream",
    "تاب_رونير_TAP_تيست_رونير_ضبط_فورمات": "tap.runner.TAPTestRunner.set_format",
    "تاب_رونير_TAP_تيست_رونير_ضبط_كومبينيد": "tap.runner.TAPTestRunner.set_combined",
    "تاب_رونير_TAP_تيست_رونير_ضبط_هيدير": "tap.runner.TAPTestRunner.set_header",
    "تاب_رونير_TAP_تيست_نتيجة": "tap.runner.TAPTestResult",
    "تاب_رونير_TAP_تيست_نتيجة_أضف_خطأ": "tap.runner.TAPTestResult.addError",
    "تاب_رونير_TAP_تيست_نتيجة_أضف_سكيب": "tap.runner.TAPTestResult.addSkip",
    "تاب_رونير_TAP_تيست_نتيجة_أضف_سوب_تيست": "tap.runner.TAPTestResult.addSubTest",
    "تاب_رونير_TAP_تيست_نتيجة_أضف_سوكسيس": "tap.runner.TAPTestResult.addSuccess",
    "تاب_رونير_TAP_تيست_نتيجة_أضف_فيلور": "tap.runner.TAPTestResult.addFailure",
    "تاب_رونير_TAP_تيست_نتيجة_أضف_ونيكسبيكتيد_سوكسيس": "tap.runner.TAPTestResult.addUnexpectedSuccess",
    "تاب_رونير_TAP_تيست_نتيجة_أضف_يكسبيكتيد_فيلور": "tap.runner.TAPTestResult.addExpectedFailure",
    "تاب_رونير_TAP_تيست_نتيجة_إيقاف_تيست_شغّل": "tap.runner.TAPTestResult.stopTestRun",
    "تاب_سطر_بلان": "tap.line.Plan",
    "تاب_سطر_بيل": "tap.line.Bail",
    "تاب_سطر_دياجنوستيك": "tap.line.Diagnostic",
    "تاب_سطر_سطر": "tap.line.Line",
    "تاب_سطر_فيرسيون": "tap.line.Version",
    "تاب_سطر_نتيجة": "tap.line.Result",
    "تاب_سطر_ونكنون": "tap.line.Unknown",
    "تاب_فورماتير_فورمات_اس_دياجنوستيكس": "tap.formatter.format_as_diagnostics",
    "تاب_فورماتير_فورمات_استثناء": "tap.formatter.format_exception",
    "تاب_لودير_لودير": "tap.loader.Loader",
    "تاب_لودير_لودير_حمّل": "tap.loader.Loader.load",
    "تاب_لودير_لودير_حمّل_سويت_فروم_ستدين": "tap.loader.Loader.load_suite_from_stdin",
    "تاب_لودير_لودير_حمّل_سويت_فروم_ملف": "tap.loader.Loader.load_suite_from_file",
    "تاب_مين_بارس_ارجس": "tap.main.parse_args",
    "تاب_مين_بويلد_سويت": "tap.main.build_suite",
    "تاب_مين_جلب_ستاتوس": "tap.main.get_status",
    "تاب_مين_مين": "tap.main.main",
    "تاب_مين_مين_مودول": "tap.main.main_module",
}

TAP_PY_CONSTS = {
    "تاب_بارسير_بارسير_TAP_مينيموم_ديكلاريد_فيرسيون": "tap.parser.Parser.TAP_MINIMUM_DECLARED_VERSION",
    "تاب_بارسير_ينابل_فيرسيون_13": "tap.parser.ENABLE_VERSION_13",
    "تاب_تراكير_ينابل_فيرسيون_13": "tap.tracker.ENABLE_VERSION_13",
    "تاب_سطر_LOAD_YAML": "tap.line.LOAD_YAML",
}

IMPORT_MODULES = ['tap', 'tap.adapter', 'tap.directive', 'tap.formatter', 'tap.line', 'tap.loader', 'tap.main', 'tap.parser', 'tap.rules', 'tap.runner', 'tap.tracker']
IMPORT_CHECK = r"(?<![\w.])(?:tap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TAP_PY_HELP = [
    "# tap_py - مكتبة tap للغة APL",
]

_TAP_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tap_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TAP_PY_CONSTS:
        return TAP_PY_CONSTS[word]
    if word in TAP_PY_FUNCS:
        return TAP_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TAP_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TAP_PY_TOKEN.sub(_tap_py_replace, text)
