"""مولّد تلقائياً — مكتبة nagisa لـ APL.

مكتبة nagisa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nagisa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NAGISA_FUNCS = {
    "ناجيسا_بريبرو_إنشاء_فوكابس_فروم_ترينسيت": "nagisa.prepro.create_vocabs_from_trainset",
    "ناجيسا_بريبرو_حدّث_قاموس": "nagisa.prepro.update_dict",
    "ناجيسا_بريبرو_فروم_ملف": "nagisa.prepro.from_file",
    "ناجيسا_بريبرو_كوت_حسب_ثريشولد": "nagisa.prepro.cut_by_threshold",
    "ناجيسا_بريبرو_يمبيدينج_لودير": "nagisa.prepro.embedding_loader",
    "ناجيسا_ترين_فيت": "nagisa.train.fit",
    "ناجيسا_دينيت_لودير_حمّل_دينيت_نص_موديل": "nagisa.dynet_loader.load_dynet_text_model",
    "ناجيسا_دينيت_لودير_طبّق_ناجيسا_بارامس": "nagisa.dynet_loader.map_nagisa_params",
    "ناجيسا_موديل_موديل": "nagisa.model.Model",
    "ناجيسا_موديل_موديل_PO_ستاجينج": "nagisa.model.Model.POStagging",
    "ناجيسا_موديل_موديل_جلب_PO_ستاجينج_لوس": "nagisa.model.Model.get_POStagging_loss",
    "ناجيسا_موديل_موديل_سكور_سينتينك": "nagisa.model.Model.score_sentence",
    "ناجيسا_موديل_موديل_فوروارد": "nagisa.model.Model.forward",
    "ناجيسا_موديل_موديل_ينكود_بت": "nagisa.model.Model.encode_pt",
    "ناجيسا_موديل_موديل_ينكود_وس": "nagisa.model.Model.encode_ws",
    "ناجيسا_ميكاب_سيستيم_يفال_اقرأ_ملف": "nagisa.mecab_system_eval.readFile",
    "ناجيسا_ميكاب_سيستيم_يفال_برينت_يفال": "nagisa.mecab_system_eval.print_eval",
    "ناجيسا_ميكاب_سيستيم_يفال_كالكولات_فالويس": "nagisa.mecab_system_eval.calculate_fvalues",
    "ناجيسا_ميكاب_سيستيم_يفال_ميكاب_يفال": "nagisa.mecab_system_eval.mecab_eval",
    "ناجيسا_نب_موديل_موديل": "nagisa.np_model.Model",
    "ناجيسا_نب_موديل_موديل_PO_ستاجينج": "nagisa.np_model.Model.POStagging",
    "ناجيسا_نب_موديل_موديل_ينكود_بت": "nagisa.np_model.Model.encode_pt",
    "ناجيسا_نب_موديل_موديل_ينكود_وس": "nagisa.np_model.Model.encode_ws",
}

NAGISA_CONSTS = {
    "ناجيسا_بريبرو_OOV": "nagisa.prepro.OOV",
    "ناجيسا_بريبرو_PAD": "nagisa.prepro.PAD",
    "ناجيسا_ميكاب_سيستيم_يفال_PY_3": "nagisa.mecab_system_eval.PY_3",
}

IMPORT_MODULES = ['nagisa', 'nagisa.dynet_loader', 'nagisa.mecab_system_eval', 'nagisa.model', 'nagisa.np_model', 'nagisa.prepro', 'nagisa.tagger', 'nagisa.train']
IMPORT_CHECK = r"(?<![\w.])(?:nagisa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NAGISA_HELP = [
    "# nagisa - مكتبة nagisa للغة APL",
]

_NAGISA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nagisa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NAGISA_CONSTS:
        return NAGISA_CONSTS[word]
    if word in NAGISA_FUNCS:
        return NAGISA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NAGISA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NAGISA_TOKEN.sub(_nagisa_replace, text)
