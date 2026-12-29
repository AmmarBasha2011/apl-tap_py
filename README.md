Last updated: 2026-12-06

# مكتبة tap_py للغة APL

مكتبة tap للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tap`.

## التثبيت

```
عمار مكتبة تحميل tap_py
```

أو من داخل مشروعك:

```apl
استورد tap
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tap`، فلازم تكون متسطبة:

```
pip install tap.py
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 58، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تاب_ادابتير_ادابتير` | `tap.adapter.Adapter` | دالة |
| `تاب_ادابتير_ادابتير_أضف_فيلور` | `tap.adapter.Adapter.addFailure` | دالة |
| `تاب_ادابتير_ادابتير_شورت_ديسكريبتيون` | `tap.adapter.Adapter.shortDescription` | دالة |
| `تاب_بارسير_بارسير` | `tap.parser.Parser` | دالة |
| `تاب_بارسير_بارسير_بارس` | `tap.parser.Parser.parse` | دالة |
| `تاب_بارسير_بارسير_بارس_ستدين` | `tap.parser.Parser.parse_stdin` | دالة |
| `تاب_بارسير_بارسير_بارس_سطر` | `tap.parser.Parser.parse_line` | دالة |
| `تاب_بارسير_بارسير_بارس_ملف` | `tap.parser.Parser.parse_file` | دالة |
| `تاب_بارسير_بارسير_بارس_نص` | `tap.parser.Parser.parse_text` | دالة |
| `تاب_تراكير_تراكير` | `tap.tracker.Tracker` | دالة |
| `تاب_تراكير_تراكير_أضف_سكيب` | `tap.tracker.Tracker.add_skip` | دالة |
| `تاب_تراكير_تراكير_أضف_نوت_وك` | `tap.tracker.Tracker.add_not_ok` | دالة |
| `تاب_تراكير_تراكير_أضف_وك` | `tap.tracker.Tracker.add_ok` | دالة |
| `تاب_تراكير_تراكير_جينيرات_تاب_ريبورت` | `tap.tracker.Tracker.generate_tap_report` | دالة |
| `تاب_تراكير_تراكير_جينيرات_تاب_ريبورتس` | `tap.tracker.Tracker.generate_tap_reports` | دالة |
| `تاب_تراكير_تراكير_ضبط_بلان` | `tap.tracker.Tracker.set_plan` | دالة |
| `تاب_ديريكتيف_ديريكتيف` | `tap.directive.Directive` | دالة |
| `تاب_روليس_روليس` | `tap.rules.Rules` | دالة |
| `تاب_روليس_روليس_تشيك` | `tap.rules.Rules.check` | دالة |
| `تاب_روليس_روليس_ساو_بلان` | `tap.rules.Rules.saw_plan` | دالة |
| `تاب_روليس_روليس_ساو_تيست` | `tap.rules.Rules.saw_test` | دالة |
| `تاب_روليس_روليس_ساو_فيرسيون_عند` | `tap.rules.Rules.saw_version_at` | دالة |
| `تاب_روليس_روليس_هاندل_بيل` | `tap.rules.Rules.handle_bail` | دالة |
| `تاب_روليس_روليس_هاندل_سكيبينج_بلان` | `tap.rules.Rules.handle_skipping_plan` | دالة |
| `تاب_روليس_روليس_هاندل_ملف_دويس_نوت_يكسيست` | `tap.rules.Rules.handle_file_does_not_exist` | دالة |
| `تاب_رونير_TAP_تيست_رونير` | `tap.runner.TAPTestRunner` | دالة |
| `تاب_رونير_TAP_تيست_رونير_ضبط_اوتدير` | `tap.runner.TAPTestRunner.set_outdir` | دالة |
| `تاب_رونير_TAP_تيست_رونير_ضبط_تدفق` | `tap.runner.TAPTestRunner.set_stream` | دالة |
| `تاب_رونير_TAP_تيست_رونير_ضبط_فورمات` | `tap.runner.TAPTestRunner.set_format` | دالة |
| `تاب_رونير_TAP_تيست_رونير_ضبط_كومبينيد` | `tap.runner.TAPTestRunner.set_combined` | دالة |
| `تاب_رونير_TAP_تيست_رونير_ضبط_هيدير` | `tap.runner.TAPTestRunner.set_header` | دالة |
| `تاب_رونير_TAP_تيست_نتيجة` | `tap.runner.TAPTestResult` | دالة |
| `تاب_رونير_TAP_تيست_نتيجة_أضف_خطأ` | `tap.runner.TAPTestResult.addError` | دالة |
| `تاب_رونير_TAP_تيست_نتيجة_أضف_سكيب` | `tap.runner.TAPTestResult.addSkip` | دالة |
| `تاب_رونير_TAP_تيست_نتيجة_أضف_سوب_تيست` | `tap.runner.TAPTestResult.addSubTest` | دالة |
| `تاب_رونير_TAP_تيست_نتيجة_أضف_سوكسيس` | `tap.runner.TAPTestResult.addSuccess` | دالة |
| `تاب_رونير_TAP_تيست_نتيجة_أضف_فيلور` | `tap.runner.TAPTestResult.addFailure` | دالة |
| `تاب_رونير_TAP_تيست_نتيجة_أضف_ونيكسبيكتيد_سوكسيس` | `tap.runner.TAPTestResult.addUnexpectedSuccess` | دالة |
| `تاب_رونير_TAP_تيست_نتيجة_أضف_يكسبيكتيد_فيلور` | `tap.runner.TAPTestResult.addExpectedFailure` | دالة |
| `تاب_رونير_TAP_تيست_نتيجة_إيقاف_تيست_شغّل` | `tap.runner.TAPTestResult.stopTestRun` | دالة |
| `تاب_سطر_بلان` | `tap.line.Plan` | دالة |
| `تاب_سطر_بيل` | `tap.line.Bail` | دالة |
| `تاب_سطر_دياجنوستيك` | `tap.line.Diagnostic` | دالة |
| `تاب_سطر_سطر` | `tap.line.Line` | دالة |
| `تاب_سطر_فيرسيون` | `tap.line.Version` | دالة |
| `تاب_سطر_نتيجة` | `tap.line.Result` | دالة |
| `تاب_سطر_ونكنون` | `tap.line.Unknown` | دالة |
| `تاب_فورماتير_فورمات_اس_دياجنوستيكس` | `tap.formatter.format_as_diagnostics` | دالة |
| `تاب_فورماتير_فورمات_استثناء` | `tap.formatter.format_exception` | دالة |
| `تاب_لودير_لودير` | `tap.loader.Loader` | دالة |
| `تاب_لودير_لودير_حمّل` | `tap.loader.Loader.load` | دالة |
| `تاب_لودير_لودير_حمّل_سويت_فروم_ستدين` | `tap.loader.Loader.load_suite_from_stdin` | دالة |
| `تاب_لودير_لودير_حمّل_سويت_فروم_ملف` | `tap.loader.Loader.load_suite_from_file` | دالة |
| `تاب_مين_بارس_ارجس` | `tap.main.parse_args` | دالة |
| `تاب_مين_بويلد_سويت` | `tap.main.build_suite` | دالة |
| `تاب_مين_جلب_ستاتوس` | `tap.main.get_status` | دالة |
| `تاب_مين_مين` | `tap.main.main` | دالة |
| `تاب_مين_مين_مودول` | `tap.main.main_module` | دالة |
| `تاب_بارسير_بارسير_TAP_مينيموم_ديكلاريد_فيرسيون` | `tap.parser.Parser.TAP_MINIMUM_DECLARED_VERSION` | ثابت |
| `تاب_بارسير_ينابل_فيرسيون_13` | `tap.parser.ENABLE_VERSION_13` | ثابت |
| `تاب_تراكير_ينابل_فيرسيون_13` | `tap.tracker.ENABLE_VERSION_13` | ثابت |
| `تاب_سطر_LOAD_YAML` | `tap.line.LOAD_YAML` | ثابت |
