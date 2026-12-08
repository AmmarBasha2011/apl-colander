"""مولّد تلقائياً — مكتبة colander لـ APL.

مكتبة colander للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية colander، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLANDER_FUNCS = {
    "كولاندير_أي": "colander.Any",
    "كولاندير_بوسيتيونال": "colander.Positional",
    "كولاندير_بولين": "colander.Boolean",
    "كولاندير_بولين_ديسيرياليز": "colander.Boolean.deserialize",
    "كولاندير_بولين_سيرياليز": "colander.Boolean.serialize",
    "كولاندير_بيانات_URL": "colander.DataURL",
    "كولاندير_تاريخ": "colander.Date",
    "كولاندير_تاريخ_ديسيرياليز": "colander.Date.deserialize",
    "كولاندير_تاريخ_سيرياليز": "colander.Date.serialize",
    "كولاندير_تاريخ_ووقت": "colander.DateTime",
    "كولاندير_تاريخ_ووقت_ديسيرياليز": "colander.DateTime.deserialize",
    "كولاندير_تاريخ_ووقت_سيرياليز": "colander.DateTime.serialize",
    "كولاندير_تسلسل": "colander.Sequence",
    "كولاندير_تسلسل_جلب_قيمة": "colander.Sequence.get_value",
    "كولاندير_تسلسل_ديسيرياليز": "colander.Sequence.deserialize",
    "كولاندير_تسلسل_ستشيما": "colander.SequenceSchema",
    "كولاندير_تسلسل_ستشيما_كلون": "colander.SequenceSchema.clone",
    "كولاندير_تسلسل_سطّح": "colander.Sequence.flatten",
    "كولاندير_تسلسل_سيرياليز": "colander.Sequence.serialize",
    "كولاندير_تسلسل_ضبط_قيمة": "colander.Sequence.set_value",
    "كولاندير_تسلسل_عناصر": "colander.SequenceItems",
    "كولاندير_تسلسل_كستروكت_تشيلدرين": "colander.Sequence.cstruct_children",
    "كولاندير_تسلسل_ونفلاتين": "colander.Sequence.unflatten",
    "كولاندير_جلوبال_وبجيكت": "colander.GlobalObject",
    "كولاندير_جلوبال_وبجيكت_ديسيرياليز": "colander.GlobalObject.deserialize",
    "كولاندير_جلوبال_وبجيكت_سيرياليز": "colander.GlobalObject.serialize",
    "كولاندير_ديسيمال": "colander.Decimal",
    "كولاندير_ديسيمال_نوم": "colander.Decimal.num",
    "كولاندير_ديفيريد": "colander.deferred",
    "كولاندير_رقم": "colander.Number",
    "كولاندير_رقم_ديسيرياليز": "colander.Number.deserialize",
    "كولاندير_رقم_سيرياليز": "colander.Number.serialize",
    "كولاندير_ريجيكس": "colander.Regex",
    "كولاندير_ستشيما": "colander.Schema",
    "كولاندير_ستشيما_نود": "colander.SchemaNode",
    "كولاندير_ستشيما_نوع": "colander.SchemaType",
    "كولاندير_ستشيما_نوع_جلب_قيمة": "colander.SchemaType.get_value",
    "كولاندير_ستشيما_نوع_سطّح": "colander.SchemaType.flatten",
    "كولاندير_ستشيما_نوع_ضبط_قيمة": "colander.SchemaType.set_value",
    "كولاندير_ستشيما_نوع_كستروكت_تشيلدرين": "colander.SchemaType.cstruct_children",
    "كولاندير_ستشيما_نوع_ونفلاتين": "colander.SchemaType.unflatten",
    "كولاندير_صف": "colander.Tuple",
    "كولاندير_صف_جلب_قيمة": "colander.Tuple.get_value",
    "كولاندير_صف_ديسيرياليز": "colander.Tuple.deserialize",
    "كولاندير_صف_ستشيما": "colander.TupleSchema",
    "كولاندير_صف_سطّح": "colander.Tuple.flatten",
    "كولاندير_صف_سيرياليز": "colander.Tuple.serialize",
    "كولاندير_صف_ضبط_قيمة": "colander.Tuple.set_value",
    "كولاندير_صف_كستروكت_تشيلدرين": "colander.Tuple.cstruct_children",
    "كولاندير_صف_ونفلاتين": "colander.Tuple.unflatten",
    "كولاندير_ضبط": "colander.Set",
    "كولاندير_ضبط_ديسيرياليز": "colander.Set.deserialize",
    "كولاندير_ضبط_سيرياليز": "colander.Set.serialize",
    "كولاندير_طول": "colander.Length",
    "كولاندير_عشري": "colander.Float",
    "كولاندير_فونكتيون": "colander.Function",
    "كولاندير_قائمة": "colander.List",
    "كولاندير_قائمة_ديسيرياليز": "colander.List.deserialize",
    "كولاندير_قائمة_سيرياليز": "colander.List.serialize",
    "كولاندير_كل": "colander.All",
    "كولاندير_لاشيء_من": "colander.NoneOf",
    "كولاندير_لوهنوك": "colander.luhnok",
    "كولاندير_مابينج": "colander.Mapping",
    "كولاندير_مابينج_جلب_قيمة": "colander.Mapping.get_value",
    "كولاندير_مابينج_ديسيرياليز": "colander.Mapping.deserialize",
    "كولاندير_مابينج_سطّح": "colander.Mapping.flatten",
    "كولاندير_مابينج_سيرياليز": "colander.Mapping.serialize",
    "كولاندير_مابينج_ضبط_قيمة": "colander.Mapping.set_value",
    "كولاندير_مابينج_كستروكت_تشيلدرين": "colander.Mapping.cstruct_children",
    "كولاندير_مابينج_ونفلاتين": "colander.Mapping.unflatten",
    "كولاندير_مدى": "colander.Range",
    "كولاندير_موني": "colander.Money",
    "كولاندير_نص": "colander.String",
    "كولاندير_نص_ديسيرياليز": "colander.String.deserialize",
    "كولاندير_نص_سيرياليز": "colander.String.serialize",
    "كولاندير_هل_نونستر_تكرار": "colander.is_nonstr_iter",
    "كولاندير_واحد_من": "colander.OneOf",
    "كولاندير_وقت": "colander.Time",
    "كولاندير_وقت_ديسيرياليز": "colander.Time.deserialize",
    "كولاندير_وقت_سيرياليز": "colander.Time.serialize",
    "كولاندير_ونباوند_ديفيريد_خطأ": "colander.UnboundDeferredError",
    "كولاندير_ونسوبورتيد_فيلدس": "colander.UnsupportedFields",
    "كولاندير_يحتوي_فقط": "colander.ContainsOnly",
    "كولاندير_يميل": "colander.Email",
    "كولاندير_ينتيجير": "colander.Integer",
    "كولاندير_ينتيربولات": "colander.interpolate",
    "كولاندير_ينتيرفاسيس_بريبارير": "colander.interfaces.Preparer",
    "كولاندير_ينتيرفاسيس_فاليداتور": "colander.interfaces.Validator",
    "كولاندير_ينتيرفاسيس_نوع": "colander.interfaces.Type",
    "كولاندير_ينتيرفاسيس_نوع_ديسيرياليز": "colander.interfaces.Type.deserialize",
    "كولاندير_ينتيرفاسيس_نوع_سيرياليز": "colander.interfaces.Type.serialize",
    "كولاندير_ينستانتيات": "colander.instantiate",
    "كولاندير_ينفاليد": "colander.Invalid",
    "كولاندير_ينفاليد_أضف": "colander.Invalid.add",
    "كولاندير_ينفاليد_اسديكت": "colander.Invalid.asdict",
    "كولاندير_ينفاليد_باثس": "colander.Invalid.paths",
    "كولاندير_ينفاليد_ميساجيس": "colander.Invalid.messages",
    "كولاندير_ينوم": "colander.Enum",
    "كولاندير_ينوم_ديسيرياليز": "colander.Enum.deserialize",
    "كولاندير_ينوم_سيرياليز": "colander.Enum.serialize",
}

COLANDER_CONSTS = {
    "كولاندير_DATA_URL_REGEX": "colander.DATA_URL_REGEX",
    "كولاندير_EMAIL_RE": "colander.EMAIL_RE",
    "كولاندير_URI_REGEX": "colander.URI_REGEX",
    "كولاندير_URL_REGEX": "colander.URL_REGEX",
    "كولاندير_UUID_REGEX": "colander.UUID_REGEX",
}

IMPORT_MODULES = ['colander', 'colander.interfaces']
IMPORT_CHECK = r"(?<![\w.])(?:colander)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLANDER_HELP = [
    "# colander - مكتبة colander للغة APL",
]

_COLANDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _colander_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLANDER_CONSTS:
        return COLANDER_CONSTS[word]
    if word in COLANDER_FUNCS:
        return COLANDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLANDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLANDER_TOKEN.sub(_colander_replace, text)
