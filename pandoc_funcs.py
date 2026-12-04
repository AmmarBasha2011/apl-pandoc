"""مولّد تلقائياً — مكتبة pandoc لـ APL.

مكتبة pandoc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pandoc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PANDOC_FUNCS = {
    "باندوك_أنواع_اتر": "pandoc.types.Attr",
    "باندوك_أنواع_افتراضي_ديليم": "pandoc.types.DefaultDelim",
    "باندوك_أنواع_افتراضي_ستيل": "pandoc.types.DefaultStyle",
    "باندوك_أنواع_اليجن_افتراضي": "pandoc.types.AlignDefault",
    "باندوك_أنواع_اليجن_سينتير": "pandoc.types.AlignCenter",
    "باندوك_أنواع_اليجن_يسار": "pandoc.types.AlignLeft",
    "باندوك_أنواع_اليجن_يمين": "pandoc.types.AlignRight",
    "باندوك_أنواع_اليجنمينت": "pandoc.types.Alignment",
    "باندوك_أنواع_امسح_أنواع": "pandoc.types.clear_types",
    "باندوك_أنواع_اوثور_ين_نص": "pandoc.types.AuthorInText",
    "باندوك_أنواع_بارا": "pandoc.types.Para",
    "باندوك_أنواع_باندوك": "pandoc.types.Pandoc",
    "باندوك_أنواع_بلوك": "pandoc.types.Block",
    "باندوك_أنواع_بلوك_كوت": "pandoc.types.BlockQuote",
    "باندوك_أنواع_بلين": "pandoc.types.Plain",
    "باندوك_أنواع_بوليت_قائمة": "pandoc.types.BulletList",
    "باندوك_أنواع_بيانات": "pandoc.types.Data",
    "باندوك_أنواع_بيريود": "pandoc.types.Period",
    "باندوك_أنواع_تابل": "pandoc.types.Table",
    "باندوك_أنواع_تابل_سيل": "pandoc.types.TableCell",
    "باندوك_أنواع_تارجيت": "pandoc.types.Target",
    "باندوك_أنواع_تو_بارينس": "pandoc.types.TwoParens",
    "باندوك_أنواع_داوبل_كوت": "pandoc.types.DoubleQuote",
    "باندوك_أنواع_ديسبلي_ماث": "pandoc.types.DisplayMath",
    "باندوك_أنواع_ديسيمال": "pandoc.types.Decimal",
    "باندوك_أنواع_ديف": "pandoc.types.Div",
    "باندوك_أنواع_ديفينيتيون_قائمة": "pandoc.types.DefinitionList",
    "باندوك_أنواع_راو_بلوك": "pandoc.types.RawBlock",
    "باندوك_أنواع_راو_ينلين": "pandoc.types.RawInline",
    "باندوك_أنواع_سباك": "pandoc.types.Space",
    "باندوك_أنواع_سبان": "pandoc.types.Span",
    "باندوك_أنواع_سترونج": "pandoc.types.Strong",
    "باندوك_أنواع_ستريكياوت": "pandoc.types.Strikeout",
    "باندوك_أنواع_سطر_بريك": "pandoc.types.LineBreak",
    "باندوك_أنواع_سطر_بلوك": "pandoc.types.LineBlock",
    "باندوك_أنواع_سمال_كابس": "pandoc.types.SmallCaps",
    "باندوك_أنواع_سوبريس_اوثور": "pandoc.types.SuppressAuthor",
    "باندوك_أنواع_سوبسكريبت": "pandoc.types.Subscript",
    "باندوك_أنواع_سوبيرسكريبت": "pandoc.types.Superscript",
    "باندوك_أنواع_سوفت_بريك": "pandoc.types.SoftBreak",
    "باندوك_أنواع_سيت": "pandoc.types.Cite",
    "باندوك_أنواع_سيتاتيون": "pandoc.types.Citation",
    "باندوك_أنواع_سيتاتيون_نمط": "pandoc.types.CitationMode",
    "باندوك_أنواع_سينجل_كوت": "pandoc.types.SingleQuote",
    "باندوك_أنواع_فورمات": "pandoc.types.Format",
    "باندوك_أنواع_قائمة_اتريبوتيس": "pandoc.types.ListAttributes",
    "باندوك_أنواع_قائمة_رقم_ديليم": "pandoc.types.ListNumberDelim",
    "باندوك_أنواع_قائمة_رقم_ستيل": "pandoc.types.ListNumberStyle",
    "باندوك_أنواع_كوت_نوع": "pandoc.types.QuoteType",
    "باندوك_أنواع_كوتيد": "pandoc.types.Quoted",
    "باندوك_أنواع_كود": "pandoc.types.Code",
    "باندوك_أنواع_كود_بلوك": "pandoc.types.CodeBlock",
    "باندوك_أنواع_كونستروكتور": "pandoc.types.Constructor",
    "باندوك_أنواع_لوير_الفا": "pandoc.types.LowerAlpha",
    "باندوك_أنواع_لوير_رومان": "pandoc.types.LowerRoman",
    "باندوك_أنواع_لينك": "pandoc.types.Link",
    "باندوك_أنواع_ماث": "pandoc.types.Math",
    "باندوك_أنواع_ماث_نوع": "pandoc.types.MathType",
    "باندوك_أنواع_ماك_أنواع": "pandoc.types.make_types",
    "باندوك_أنواع_ميتا": "pandoc.types.Meta",
    "باندوك_أنواع_ميتا_بلوكس": "pandoc.types.MetaBlocks",
    "باندوك_أنواع_ميتا_طبّق": "pandoc.types.MetaMap",
    "باندوك_أنواع_ميتا_قائمة": "pandoc.types.MetaList",
    "باندوك_أنواع_ميتا_قيمة": "pandoc.types.MetaValue",
    "باندوك_أنواع_ميتا_منطقي": "pandoc.types.MetaBool",
    "باندوك_أنواع_ميتا_نص": "pandoc.types.MetaString",
    "باندوك_أنواع_ميتا_نوع": "pandoc.types.MetaType",
    "باندوك_أنواع_ميتا_ينلينيس": "pandoc.types.MetaInlines",
    "باندوك_أنواع_نص": "pandoc.types.Str",
    "باندوك_أنواع_نوت": "pandoc.types.Note",
    "باندوك_أنواع_نورمال_سيتاتيون": "pandoc.types.NormalCitation",
    "باندوك_أنواع_نوع": "pandoc.types.Type",
    "باندوك_أنواع_نوع_ديف": "pandoc.types.TypeDef",
    "باندوك_أنواع_نول": "pandoc.types.Null",
    "باندوك_أنواع_هوريزونتال_رول": "pandoc.types.HorizontalRule",
    "باندوك_أنواع_هيدير": "pandoc.types.Header",
    "باندوك_أنواع_واحد_بارين": "pandoc.types.OneParen",
    "باندوك_أنواع_وبير_الفا": "pandoc.types.UpperAlpha",
    "باندوك_أنواع_وبير_رومان": "pandoc.types.UpperRoman",
    "باندوك_أنواع_ورديريد_قائمة": "pandoc.types.OrderedList",
    "باندوك_أنواع_يكسامبل": "pandoc.types.Example",
    "باندوك_أنواع_يماج": "pandoc.types.Image",
    "باندوك_أنواع_يمف": "pandoc.types.Emph",
    "باندوك_أنواع_ينابل_باتيرن_ماتشينج": "pandoc.types.enable_pattern_matching",
    "باندوك_أنواع_ينلين": "pandoc.types.Inline",
    "باندوك_أنواع_ينلين_ماث": "pandoc.types.InlineMath",
    "باندوك_ابلي": "pandoc.apply",
    "باندوك_اقرأ": "pandoc.read",
    "باندوك_اقرأ_جسون_ف_1": "pandoc.read_json_v1",
    "باندوك_اقرأ_جسون_ف_2": "pandoc.read_json_v2",
    "باندوك_اكتب": "pandoc.write",
    "باندوك_اكتب_جسون_ف_1": "pandoc.write_json_v1",
    "باندوك_اكتب_جسون_ف_2": "pandoc.write_json_v2",
    "باندوك_تكرار": "pandoc.iter",
    "باندوك_رمتري": "pandoc.rmtree",
    "باندوك_فورمات_فروم_فيلينام": "pandoc.format_from_filename",
    "باندوك_كونفيجور": "pandoc.configure",
    "باندوك_لابس_إلى_فونكتيون": "pandoc.labs.to_function",
    "باندوك_لابس_كويري": "pandoc.labs.Query",
    "باندوك_لابس_كويري_2": "pandoc.labs.query",
    "باندوك_لابس_كويري_جد": "pandoc.labs.Query.find",
    "باندوك_لابس_كويري_جلب_التالي": "pandoc.labs.Query.get_next",
    "باندوك_لابس_كويري_جلب_التالي_سيبلينج": "pandoc.labs.Query.get_next_sibling",
    "باندوك_لابس_كويري_جلب_بارينت": "pandoc.labs.Query.get_parent",
    "باندوك_لابس_كويري_جلب_بريفياوس": "pandoc.labs.Query.get_previous",
    "باندوك_لابس_كويري_جلب_بريفياوس_سيبلينج": "pandoc.labs.Query.get_previous_sibling",
    "باندوك_لابس_كويري_جلب_تشيلد": "pandoc.labs.Query.get_child",
    "باندوك_لابس_كويري_جلب_تشيلدرين": "pandoc.labs.Query.get_children",
    "باندوك_لابس_كويري_صفّي": "pandoc.labs.Query.filter",
    "باندوك_لابس_نوت": "pandoc.labs.not_",
    "باندوك_مين": "pandoc.main",
    "باندوك_وتيلس_ب_أنواع": "pandoc.utils.p_types",
    "باندوك_وتيلس_ب_اسيجنمينت": "pandoc.utils.p_assignment",
    "باندوك_وتيلس_ب_اسيجنمينتس": "pandoc.utils.p_assignments",
    "باندوك_وتيلس_ب_تيبيتيبيديكل": "pandoc.utils.p_typetypedecl",
    "باندوك_وتيلس_ب_تيبيديكل": "pandoc.utils.p_typedecl",
    "باندوك_وتيلس_ب_خطأ": "pandoc.utils.p_error",
    "باندوك_وتيلس_ب_داتاتيبيديكل": "pandoc.utils.p_datatypedecl",
    "باندوك_وتيلس_ب_ريكورد": "pandoc.utils.p_record",
    "باندوك_وتيلس_ب_فاصلة_سيباراتيد_أنواع_2": "pandoc.utils.p_comma_separated_types_2",
    "باندوك_وتيلس_ب_فاصلة_سيباراتيد_أنواع_مور": "pandoc.utils.p_comma_separated_types_more",
    "باندوك_وتيلس_ب_كونستروكتور": "pandoc.utils.p_constructor",
    "باندوك_وتيلس_ب_كونستروكتورس": "pandoc.utils.p_constructors",
    "باندوك_وتيلس_ب_نوع_بارين": "pandoc.utils.p_type_paren",
    "باندوك_وتيلس_ب_نوع_صف": "pandoc.utils.p_type_tuple",
    "باندوك_وتيلس_ب_نوع_طبّق": "pandoc.utils.p_type_map",
    "باندوك_وتيلس_ب_نوع_قائمة": "pandoc.utils.p_type_list",
    "باندوك_وتيلس_ب_نوع_كونيد": "pandoc.utils.p_type_conid",
    "باندوك_وتيلس_ب_نوع_ميب": "pandoc.utils.p_type_maybe",
    "باندوك_وتيلس_ب_نوع_يكسكلاماتيون": "pandoc.utils.p_type_exclamation",
    "باندوك_وتيلس_ب_نيوتيبيديكل": "pandoc.utils.p_newtypedecl",
    "باندوك_وتيلس_بارس": "pandoc.utils.parse",
    "باندوك_وتيلس_ت_CONID": "pandoc.utils.t_CONID",
    "باندوك_وتيلس_ت_VARID": "pandoc.utils.t_VARID",
    "باندوك_وتيلس_ت_خطأ": "pandoc.utils.t_error",
    "باندوك_وتيلس_دوكسترينج": "pandoc.utils.docstring",
    "باندوك_وتيلس_ريسولف": "pandoc.utils.resolve",
    "باندوك_وتيلس_طابق": "pandoc.utils.match",
    "باندوك_وتيلس_فيرسيون_مفتاح": "pandoc.utils.version_key",
    "باندوك_وتيلس_قسّم": "pandoc.utils.split",
    "باندوك_يمبورت_أنواع": "pandoc.import_types",
}

PANDOC_CONSTS = {
}

IMPORT_MODULES = ['pandoc', 'pandoc.labs', 'pandoc.types', 'pandoc.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pandoc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PANDOC_HELP = [
    "# pandoc - مكتبة pandoc للغة APL",
]

_PANDOC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pandoc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PANDOC_CONSTS:
        return PANDOC_CONSTS[word]
    if word in PANDOC_FUNCS:
        return PANDOC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PANDOC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PANDOC_TOKEN.sub(_pandoc_replace, text)
