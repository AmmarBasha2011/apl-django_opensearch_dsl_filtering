"""مولّد تلقائياً — مكتبة django_opensearch_dsl_filtering لـ APL.

مكتبة django_opensearch_dsl_filtering للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_opensearch_dsl_filtering، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_OPENSEARCH_DSL_FILTERING_FUNCS = {
    "مكتبة_فيلتيرس_أساس_صفّي": "django_opensearch_dsl_filtering.filters.BaseFilter",
    "مكتبة_فيلتيرس_أساس_صفّي_جلب_فورم_فيلد": "django_opensearch_dsl_filtering.filters.BaseFilter.get_form_field",
    "مكتبة_فيلتيرس_أساس_صفّي_صفّي": "django_opensearch_dsl_filtering.filters.BaseFilter.filter",
    "مكتبة_فيلتيرس_بولين_صفّي": "django_opensearch_dsl_filtering.filters.BooleanFilter",
    "مكتبة_فيلتيرس_بولين_صفّي_جلب_فورم_فيلد": "django_opensearch_dsl_filtering.filters.BooleanFilter.get_form_field",
    "مكتبة_فيلتيرس_بولين_صفّي_صفّي": "django_opensearch_dsl_filtering.filters.BooleanFilter.filter",
    "مكتبة_فيلتيرس_تاريخ_صفّي": "django_opensearch_dsl_filtering.filters.DateFilter",
    "مكتبة_فيلتيرس_تاريخ_صفّي_جلب_فورم_فيلد": "django_opensearch_dsl_filtering.filters.DateFilter.get_form_field",
    "مكتبة_فيلتيرس_تاريخ_صفّي_صفّي": "django_opensearch_dsl_filtering.filters.DateFilter.filter",
    "مكتبة_فيلتيرس_حرف_صفّي": "django_opensearch_dsl_filtering.filters.CharFilter",
    "مكتبة_فيلتيرس_حرف_صفّي_جلب_فورم_فيلد": "django_opensearch_dsl_filtering.filters.CharFilter.get_form_field",
    "مكتبة_فيلتيرس_حرف_صفّي_صفّي": "django_opensearch_dsl_filtering.filters.CharFilter.filter",
    "مكتبة_فيلتيرس_دوكومينت_صفّي_ضبط": "django_opensearch_dsl_filtering.filters.DocumentFilterSet",
    "مكتبة_فيلتيرس_دوكومينت_صفّي_ضبط_جلب_فورم": "django_opensearch_dsl_filtering.filters.DocumentFilterSet.get_form",
    "مكتبة_فيلتيرس_دوكومينت_صفّي_ضبط_جلب_فورم_كلاس": "django_opensearch_dsl_filtering.filters.DocumentFilterSet.get_form_class",
    "مكتبة_فيلتيرس_دوكومينت_صفّي_ضبط_سيرتش": "django_opensearch_dsl_filtering.filters.DocumentFilterSet.search",
    "مكتبة_فيلتيرس_صفّي_ضبط": "django_opensearch_dsl_filtering.filters.FilterSet",
    "مكتبة_فيلتيرس_صفّي_ضبط_جلب_فيلتيرس": "django_opensearch_dsl_filtering.filters.FilterSet.get_filters",
    "مكتبة_فيلتيرس_صفّي_ضبط_صفّي": "django_opensearch_dsl_filtering.filters.FilterSet.filter",
    "مكتبة_فيلتيرس_مدى_صفّي": "django_opensearch_dsl_filtering.filters.RangeFilter",
    "مكتبة_فيلتيرس_مدى_صفّي_جلب_فورم_فيلد": "django_opensearch_dsl_filtering.filters.RangeFilter.get_form_field",
    "مكتبة_فيلتيرس_مدى_صفّي_صفّي": "django_opensearch_dsl_filtering.filters.RangeFilter.filter",
    "مكتبة_فيلتيرس_نوميريك_صفّي": "django_opensearch_dsl_filtering.filters.NumericFilter",
    "مكتبة_فيلتيرس_نوميريك_صفّي_جلب_فورم_فيلد": "django_opensearch_dsl_filtering.filters.NumericFilter.get_form_field",
    "مكتبة_فيلتيرس_نوميريك_صفّي_صفّي": "django_opensearch_dsl_filtering.filters.NumericFilter.filter",
}

DJANGO_OPENSEARCH_DSL_FILTERING_CONSTS = {
    "مكتبة_فيلتيرس_دوكومينت_صفّي_ضبط_MAX_PAGE_SIZE": "django_opensearch_dsl_filtering.filters.DocumentFilterSet.MAX_PAGE_SIZE",
    "مكتبة_فيلتيرس_دوكومينت_صفّي_ضبط_SORT_تشويسيس": "django_opensearch_dsl_filtering.filters.DocumentFilterSet.SORT_CHOICES",
    "مكتبة_فيلتيرس_دوكومينت_صفّي_ضبط_افتراضي_PAGE_SIZE": "django_opensearch_dsl_filtering.filters.DocumentFilterSet.DEFAULT_PAGE_SIZE",
}

IMPORT_MODULES = ['django_opensearch_dsl_filtering', 'django_opensearch_dsl_filtering.filters']
IMPORT_CHECK = r"(?<![\w.])(?:django_opensearch_dsl_filtering)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_OPENSEARCH_DSL_FILTERING_HELP = [
    "# django_opensearch_dsl_filtering - مكتبة django_opensearch_dsl_filtering للغة APL",
]

_DJANGO_OPENSEARCH_DSL_FILTERING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_opensearch_dsl_filtering_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_OPENSEARCH_DSL_FILTERING_CONSTS:
        return DJANGO_OPENSEARCH_DSL_FILTERING_CONSTS[word]
    if word in DJANGO_OPENSEARCH_DSL_FILTERING_FUNCS:
        return DJANGO_OPENSEARCH_DSL_FILTERING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_OPENSEARCH_DSL_FILTERING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_OPENSEARCH_DSL_FILTERING_TOKEN.sub(_django_opensearch_dsl_filtering_replace, text)
