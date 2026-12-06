"""مولّد تلقائياً — مكتبة textual_plotext لـ APL.

مكتبة textual_plotext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textual_plotext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTUAL_PLOTEXT_FUNCS = {
    "تيكستوال_بلوتيكست_بلوت_بلوت": "textual_plotext.plot.Plot",
    "تيكستوال_بلوتيكست_بلوت_بلوت_بدّل": "textual_plotext.plot.Plot.transpose",
    "تيكستوال_بلوتيكست_بلوت_بلوت_ساف_فيج": "textual_plotext.plot.Plot.save_fig",
    "تيكستوال_بلوتيكست_بلوت_بلوت_سكوار": "textual_plotext.plot.Plot.square",
    "تيكستوال_بلوتيكست_بلوت_بلوت_سين": "textual_plotext.plot.Plot.sin",
    "تيكستوال_بلوتيكست_بلوت_بلوت_شو": "textual_plotext.plot.Plot.show",
    "تيكستوال_بلوتيكست_بلوت_بلوت_كولوريز": "textual_plotext.plot.Plot.colorize",
    "تيكستوال_بلوتيكست_بلوت_بلوت_ونكولوريز": "textual_plotext.plot.Plot.uncolorize",
    "تيكستوال_بلوتيكست_بلوت_ثيميس": "textual_plotext.plot.themes",
    "تيكستوال_بلوتيكست_بلوتيكست_بلوت_بلوتيكست_بلوت": "textual_plotext.plotext_plot.PlotextPlot",
    "تيكستوال_بلوتيكست_بلوتيكست_بلوت_بلوتيكست_بلوت_ريندير": "textual_plotext.plotext_plot.PlotextPlot.render",
    "تيكستوال_بلوتيكست_بلوتيكست_بلوت_بلوتيكست_بلوت_عند_ماونت": "textual_plotext.plotext_plot.PlotextPlot.on_mount",
}

TEXTUAL_PLOTEXT_CONSTS = {
    "تيكستوال_بلوتيكست_بلوتيكست_بلوت_بلوتيكست_بلوت_افتراضي_CSS": "textual_plotext.plotext_plot.PlotextPlot.DEFAULT_CSS",
}

IMPORT_MODULES = ['textual_plotext', 'textual_plotext.plot', 'textual_plotext.plotext_plot']
IMPORT_CHECK = r"(?<![\w.])(?:textual_plotext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTUAL_PLOTEXT_HELP = [
    "# textual_plotext - مكتبة textual_plotext للغة APL",
]

_TEXTUAL_PLOTEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textual_plotext_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTUAL_PLOTEXT_CONSTS:
        return TEXTUAL_PLOTEXT_CONSTS[word]
    if word in TEXTUAL_PLOTEXT_FUNCS:
        return TEXTUAL_PLOTEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTUAL_PLOTEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTUAL_PLOTEXT_TOKEN.sub(_textual_plotext_replace, text)
