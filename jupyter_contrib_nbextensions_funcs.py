"""مولّد تلقائياً — مكتبة jupyter_contrib_nbextensions لـ APL.

مكتبة jupyter_contrib_nbextensions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_contrib_nbextensions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_CONTRIB_NBEXTENSIONS_FUNCS = {
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_ب_هيغليغتير_هيغليغتير_بريبروسيسور": "jupyter_contrib_nbextensions.nbconvert_support.pp_highlighter.HighlighterPreprocessor",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_ب_هيغليغتير_هيغليغتير_بريبروسيسور_بريبروسيس_سيل": "jupyter_contrib_nbextensions.nbconvert_support.pp_highlighter.HighlighterPreprocessor.preprocess_cell",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_ب_هيغليغتير_هيغليغتير_بريبروسيسور_ريبلاك_هيغليغتس_ويث_لاتيكس": "jupyter_contrib_nbextensions.nbconvert_support.pp_highlighter.HighlighterPreprocessor.replace_highlights_with_latex",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_ب_هيغليغتير_هيغليغتير_بريبروسيسور_ريبلاك_هيغليغتس_ين_هتمل": "jupyter_contrib_nbextensions.nbconvert_support.pp_highlighter.HighlighterPreprocessor.replace_highlights_in_html",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_ب_هيغليغتير_هيغليغتير_بريبروسيسور_لاتيكس_ستشيم": "jupyter_contrib_nbextensions.nbconvert_support.pp_highlighter.HighlighterPreprocessor.latex_scheme",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_ب_هيغليغتير_هيغليغتير_بريبروسيسور_لاتيكس_ستشيم_سيل": "jupyter_contrib_nbextensions.nbconvert_support.pp_highlighter.HighlighterPreprocessor.latex_scheme_cell",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_ب_هيغليغتير_هيغليغتير_بريبروسيسور_هتمل_ريبلاسيمينتس": "jupyter_contrib_nbextensions.nbconvert_support.pp_highlighter.HighlighterPreprocessor.html_replacements",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_ب_هيغليغتير_هيغليغتير_بوست_بروسيسور": "jupyter_contrib_nbextensions.nbconvert_support.pp_highlighter.HighlighterPostProcessor",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_ب_هيغليغتير_هيغليغتير_بوست_بروسيسور_بوستبروسيس": "jupyter_contrib_nbextensions.nbconvert_support.pp_highlighter.HighlighterPostProcessor.postprocess",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_بيماركدون_بي_ماركدون_بريبروسيسور": "jupyter_contrib_nbextensions.nbconvert_support.pre_pymarkdown.PyMarkdownPreprocessor",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_بيماركدون_بي_ماركدون_بريبروسيسور_بريبروسيس_سيل": "jupyter_contrib_nbextensions.nbconvert_support.pre_pymarkdown.PyMarkdownPreprocessor.preprocess_cell",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_بيماركدون_بي_ماركدون_بريبروسيسور_ريبلاك_فاريابليس": "jupyter_contrib_nbextensions.nbconvert_support.pre_pymarkdown.PyMarkdownPreprocessor.replace_variables",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_سفج_2_بدف_SVG_2_PDF_بريبروسيسور": "jupyter_contrib_nbextensions.nbconvert_support.pre_svg2pdf.SVG2PDFPreprocessor",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_سفج_2_بدف_SVG_2_PDF_بريبروسيسور_بريبروسيس_سيل": "jupyter_contrib_nbextensions.nbconvert_support.pre_svg2pdf.SVG2PDFPreprocessor.preprocess_cell",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_سفج_2_بدف_SVG_2_PDF_بريبروسيسور_ريبلفونك": "jupyter_contrib_nbextensions.nbconvert_support.pre_svg2pdf.SVG2PDFPreprocessor.replfunc",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_سفج_2_بدف_SVG_2_PDF_بريبروسيسور_كونفيرت_فيجور": "jupyter_contrib_nbextensions.nbconvert_support.pre_svg2pdf.SVG2PDFPreprocessor.convert_figure",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_سفج_2_بدف_جلب_ينكسكاب_يكسيكوتابل_مسار": "jupyter_contrib_nbextensions.nbconvert_support.pre_svg2pdf.get_inkscape_executable_path",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_كوديفولدينج_كود_فولدينج_بريبروسيسور": "jupyter_contrib_nbextensions.nbconvert_support.pre_codefolding.CodeFoldingPreprocessor",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_كوديفولدينج_كود_فولدينج_بريبروسيسور_بريبروسيس_سيل": "jupyter_contrib_nbextensions.nbconvert_support.pre_codefolding.CodeFoldingPreprocessor.preprocess_cell",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_كوديفولدينج_كود_فولدينج_بريبروسيسور_فولد_سيل": "jupyter_contrib_nbextensions.nbconvert_support.pre_codefolding.CodeFoldingPreprocessor.fold_cell",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_كولابسيبل_هيدينجس_كولابسيبل_هيدينجس_بريبروسيسور": "jupyter_contrib_nbextensions.nbconvert_support.pre_collapsible_headings.CollapsibleHeadingsPreprocessor",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_كولابسيبل_هيدينجس_كولابسيبل_هيدينجس_بريبروسيسور_بريبروسيس": "jupyter_contrib_nbextensions.nbconvert_support.pre_collapsible_headings.CollapsibleHeadingsPreprocessor.preprocess",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_بر_كولابسيبل_هيدينجس_كولابسيبل_هيدينجس_بريبروسيسور_بريبروسيس_سيل": "jupyter_contrib_nbextensions.nbconvert_support.pre_collapsible_headings.CollapsibleHeadingsPreprocessor.preprocess_cell",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_توك_2_توك_يكسبورتير": "jupyter_contrib_nbextensions.nbconvert_support.toc2.TocExporter",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_تيمبلاتيس_ديريكتوري": "jupyter_contrib_nbextensions.nbconvert_support.templates_directory",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_ستريب_اوتبوت_برومبت_ستريب_اوتبوت_برومبت": "jupyter_contrib_nbextensions.nbconvert_support.strip_output_prompt.strip_output_prompt",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_فيجكابتيون": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.figcaption",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_HTML_بريبروسيسور": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsHTMLPreprocessor",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_HTML_بريبروسيسور_بريبروسيس_سيل": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsHTMLPreprocessor.preprocess_cell",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_HTML_بريبروسيسور_ريبلاسيمينت": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsHTMLPreprocessor.replacement",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_HTML_يكسبورتير": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsHTMLExporter",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_HTML_يكسبورتير_فروم_نوتيبوك_نود": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsHTMLExporter.from_notebook_node",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_توك_HTML_يكسبورتير": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsTocHTMLExporter",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_لاتيكس_بريبروسيسور": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsLatexPreprocessor",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_لاتيكس_بريبروسيسور_بريبروسيس": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsLatexPreprocessor.preprocess",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_لاتيكس_بريبروسيسور_بريبروسيس_سيل": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsLatexPreprocessor.preprocess_cell",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_لاتيكس_بريبروسيسور_ريبلاسيمينت": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsLatexPreprocessor.replacement",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_لاتيكس_يكسبورتير": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsLatexExporter",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_لاتيكس_يكسبورتير_بوستبروسيس": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsLatexExporter.postprocess",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_لاتيكس_يكسبورتير_توكريفرم": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsLatexExporter.tocrefrm",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_لاتيكس_يكسبورتير_فروم_نوتيبوك_نود": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsLatexExporter.from_notebook_node",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_لاتيكس_ينفس_لينفس_لاتيكس_يكسبورتير_فيجكابتيون": "jupyter_contrib_nbextensions.nbconvert_support.latex_envs.LenvsLatexExporter.figcaption",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_يمبيدهتمل_يمبيد_HTML_يكسبورتير": "jupyter_contrib_nbextensions.nbconvert_support.embedhtml.EmbedHTMLExporter",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_يمبيدهتمل_يمبيد_HTML_يكسبورتير_ريبلفونك": "jupyter_contrib_nbextensions.nbconvert_support.embedhtml.EmbedHTMLExporter.replfunc",
    "جوبيتير_كونتريب_نبيكستينسيونس_نبكونفيرت_سوبورت_يمبيدهتمل_يمبيد_HTML_يكسبورتير_فروم_نوتيبوك_نود": "jupyter_contrib_nbextensions.nbconvert_support.embedhtml.EmbedHTMLExporter.from_notebook_node",
}

JUPYTER_CONTRIB_NBEXTENSIONS_CONSTS = {
}

IMPORT_MODULES = ['jupyter_contrib_nbextensions', 'jupyter_contrib_nbextensions.nbconvert_support', 'jupyter_contrib_nbextensions.nbconvert_support.embedhtml', 'jupyter_contrib_nbextensions.nbconvert_support.latex_envs', 'jupyter_contrib_nbextensions.nbconvert_support.pp_highlighter', 'jupyter_contrib_nbextensions.nbconvert_support.pre_codefolding', 'jupyter_contrib_nbextensions.nbconvert_support.pre_collapsible_headings', 'jupyter_contrib_nbextensions.nbconvert_support.pre_pymarkdown', 'jupyter_contrib_nbextensions.nbconvert_support.pre_svg2pdf', 'jupyter_contrib_nbextensions.nbconvert_support.strip_output_prompt', 'jupyter_contrib_nbextensions.nbconvert_support.toc2']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_contrib_nbextensions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_CONTRIB_NBEXTENSIONS_HELP = [
    "# jupyter_contrib_nbextensions - مكتبة jupyter_contrib_nbextensions للغة APL",
]

_JUPYTER_CONTRIB_NBEXTENSIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_contrib_nbextensions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_CONTRIB_NBEXTENSIONS_CONSTS:
        return JUPYTER_CONTRIB_NBEXTENSIONS_CONSTS[word]
    if word in JUPYTER_CONTRIB_NBEXTENSIONS_FUNCS:
        return JUPYTER_CONTRIB_NBEXTENSIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_CONTRIB_NBEXTENSIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_CONTRIB_NBEXTENSIONS_TOKEN.sub(_jupyter_contrib_nbextensions_replace, text)
