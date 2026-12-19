"""مولّد تلقائياً — مكتبة llm_confidence لـ APL.

مكتبة llm_confidence للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llm_confidence، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLM_CONFIDENCE_FUNCS = {
    "إل_إل_إم_ثقة_لوجبروبس_هاندلير_لوجبروبس_هاندلير": "llm_confidence.logprobs_handler.LogprobsHandler",
    "إل_إل_إم_ثقة_لوجبروبس_هاندلير_لوجبروبس_هاندلير_بروب_إلى_لوجبروب": "llm_confidence.logprobs_handler.LogprobsHandler.prob_to_logprob",
    "إل_إل_إم_ثقة_لوجبروبس_هاندلير_لوجبروبس_هاندلير_بروسيس_لوجبروبس": "llm_confidence.logprobs_handler.LogprobsHandler.process_logprobs",
    "إل_إل_إم_ثقة_لوجبروبس_هاندلير_لوجبروبس_هاندلير_فورمات_لوجبروبس": "llm_confidence.logprobs_handler.LogprobsHandler.format_logprobs",
    "إل_إل_إم_ثقة_لوجبروبس_هاندلير_لوجبروبس_هاندلير_كالكولات_كلمات_بروباس": "llm_confidence.logprobs_handler.LogprobsHandler.calculate_words_probas",
    "إل_إل_إم_ثقة_لوجبروبس_هاندلير_لوجبروبس_هاندلير_لوجبروب_إلى_بروب": "llm_confidence.logprobs_handler.LogprobsHandler.logprob_to_prob",
    "إل_إل_إم_ثقة_لوجبروبس_هاندلير_لوجبروبس_هاندلير_يكستراكت_مفتاح_اسم": "llm_confidence.logprobs_handler.LogprobsHandler.extract_key_name",
}

LLM_CONFIDENCE_CONSTS = {
}

IMPORT_MODULES = ['llm_confidence', 'llm_confidence.logprobs_handler']
IMPORT_CHECK = r"(?<![\w.])(?:llm_confidence)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLM_CONFIDENCE_HELP = [
    "# llm_confidence - مكتبة llm_confidence للغة APL",
]

_LLM_CONFIDENCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llm_confidence_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLM_CONFIDENCE_CONSTS:
        return LLM_CONFIDENCE_CONSTS[word]
    if word in LLM_CONFIDENCE_FUNCS:
        return LLM_CONFIDENCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLM_CONFIDENCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLM_CONFIDENCE_TOKEN.sub(_llm_confidence_replace, text)
