"""مولّد تلقائياً — مكتبة dj_llm لـ APL.

مكتبة django_llm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_llm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJ_LLM_FUNCS = {
    "دجانجو_لم_إعادة_محاولة_إعادة_محاولة_إعداد": "django_llm.retry.RetryConfig",
    "دجانجو_لم_إعادة_محاولة_شاولد_إعادة_محاولة": "django_llm.retry.should_retry",
    "دجانجو_لم_إعادة_محاولة_كالكولات_باكوف": "django_llm.retry.calculate_backoff",
    "دجانجو_لم_إعادة_محاولة_ويث_إعادة_محاولة": "django_llm.retry.with_retry",
    "دجانجو_لم_إعادة_محاولة_ويث_اسينك_إعادة_محاولة": "django_llm.retry.with_async_retry",
    "دجانجو_لم_ابس_دجانجو_LLM_إعداد": "django_llm.apps.DjangoLLMConfig",
    "دجانجو_لم_بروفيديرس_أساس_بروفيدير": "django_llm.providers.base.Provider",
    "دجانجو_لم_بروفيديرس_أساس_بروفيدير_استريم": "django_llm.providers.base.Provider.astream",
    "دجانجو_لم_بروفيديرس_أساس_بروفيدير_اكومبليت": "django_llm.providers.base.Provider.acomplete",
    "دجانجو_لم_بروفيديرس_أساس_بروفيدير_تدفق": "django_llm.providers.base.Provider.stream",
    "دجانجو_لم_بروفيديرس_أساس_بروفيدير_فورمات_تولس": "django_llm.providers.base.Provider.format_tools",
    "دجانجو_لم_بروفيديرس_أساس_بروفيدير_كومبليت": "django_llm.providers.base.Provider.complete",
    "دجانجو_لم_بروفيديرس_ازور_وبيني_ازور_افتح_AI_بروفيدير": "django_llm.providers.azure_openai.AzureOpenAIProvider",
    "دجانجو_لم_بروفيديرس_ازور_وبيني_ازور_افتح_AI_بروفيدير_استريم": "django_llm.providers.azure_openai.AzureOpenAIProvider.astream",
    "دجانجو_لم_بروفيديرس_ازور_وبيني_ازور_افتح_AI_بروفيدير_اكومبليت": "django_llm.providers.azure_openai.AzureOpenAIProvider.acomplete",
    "دجانجو_لم_بروفيديرس_ازور_وبيني_ازور_افتح_AI_بروفيدير_تدفق": "django_llm.providers.azure_openai.AzureOpenAIProvider.stream",
    "دجانجو_لم_بروفيديرس_ازور_وبيني_ازور_افتح_AI_بروفيدير_فورمات_تولس": "django_llm.providers.azure_openai.AzureOpenAIProvider.format_tools",
    "دجانجو_لم_بروفيديرس_ازور_وبيني_ازور_افتح_AI_بروفيدير_كومبليت": "django_llm.providers.azure_openai.AzureOpenAIProvider.complete",
    "دجانجو_لم_بروفيديرس_انثروبيك_انثروبيك_بروفيدير": "django_llm.providers.anthropic.AnthropicProvider",
    "دجانجو_لم_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_استريم": "django_llm.providers.anthropic.AnthropicProvider.astream",
    "دجانجو_لم_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_اكومبليت": "django_llm.providers.anthropic.AnthropicProvider.acomplete",
    "دجانجو_لم_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_تدفق": "django_llm.providers.anthropic.AnthropicProvider.stream",
    "دجانجو_لم_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_فورمات_تولس": "django_llm.providers.anthropic.AnthropicProvider.format_tools",
    "دجانجو_لم_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_كومبليت": "django_llm.providers.anthropic.AnthropicProvider.complete",
    "دجانجو_لم_بروفيديرس_جوجل_جوجل_بروفيدير": "django_llm.providers.google.GoogleProvider",
    "دجانجو_لم_بروفيديرس_جوجل_جوجل_بروفيدير_استريم": "django_llm.providers.google.GoogleProvider.astream",
    "دجانجو_لم_بروفيديرس_جوجل_جوجل_بروفيدير_اكومبليت": "django_llm.providers.google.GoogleProvider.acomplete",
    "دجانجو_لم_بروفيديرس_جوجل_جوجل_بروفيدير_تدفق": "django_llm.providers.google.GoogleProvider.stream",
    "دجانجو_لم_بروفيديرس_جوجل_جوجل_بروفيدير_فورمات_تولس": "django_llm.providers.google.GoogleProvider.format_tools",
    "دجانجو_لم_بروفيديرس_جوجل_جوجل_بروفيدير_كومبليت": "django_llm.providers.google.GoogleProvider.complete",
    "دجانجو_لم_بروفيديرس_ريجيستري_جلب_بروفيدير": "django_llm.providers.registry.get_provider",
    "دجانجو_لم_بروفيديرس_ريجيستري_جلب_بروفيدير_اسم_فور_موديل": "django_llm.providers.registry.get_provider_name_for_model",
    "دجانجو_لم_بروفيديرس_ريجيستري_جلب_بروفيدير_فور_موديل": "django_llm.providers.registry.get_provider_for_model",
    "دجانجو_لم_بروفيديرس_وبيني_افتح_AI_بروفيدير": "django_llm.providers.openai.OpenAIProvider",
    "دجانجو_لم_بروفيديرس_وبيني_افتح_AI_بروفيدير_استريم": "django_llm.providers.openai.OpenAIProvider.astream",
    "دجانجو_لم_بروفيديرس_وبيني_افتح_AI_بروفيدير_اكومبليت": "django_llm.providers.openai.OpenAIProvider.acomplete",
    "دجانجو_لم_بروفيديرس_وبيني_افتح_AI_بروفيدير_تدفق": "django_llm.providers.openai.OpenAIProvider.stream",
    "دجانجو_لم_بروفيديرس_وبيني_افتح_AI_بروفيدير_فورمات_تولس": "django_llm.providers.openai.OpenAIProvider.format_tools",
    "دجانجو_لم_بروفيديرس_وبيني_افتح_AI_بروفيدير_كومبليت": "django_llm.providers.openai.OpenAIProvider.complete",
    "دجانجو_لم_بروفيديرس_ولاما_ولاما_بروفيدير": "django_llm.providers.ollama.OllamaProvider",
    "دجانجو_لم_بروفيديرس_ولاما_ولاما_بروفيدير_استريم": "django_llm.providers.ollama.OllamaProvider.astream",
    "دجانجو_لم_بروفيديرس_ولاما_ولاما_بروفيدير_اكومبليت": "django_llm.providers.ollama.OllamaProvider.acomplete",
    "دجانجو_لم_بروفيديرس_ولاما_ولاما_بروفيدير_تدفق": "django_llm.providers.ollama.OllamaProvider.stream",
    "دجانجو_لم_بروفيديرس_ولاما_ولاما_بروفيدير_فورمات_تولس": "django_llm.providers.ollama.OllamaProvider.format_tools",
    "دجانجو_لم_بروفيديرس_ولاما_ولاما_بروفيدير_كومبليت": "django_llm.providers.ollama.OllamaProvider.complete",
    "دجانجو_لم_بريسينج_جلب_موديل_بريسينج": "django_llm.pricing.get_model_pricing",
    "دجانجو_لم_بريسينج_كالكولات_كوست": "django_llm.pricing.calculate_cost",
    "دجانجو_لم_بريسينج_موديل_بريسينج": "django_llm.pricing.ModelPricing",
    "دجانجو_لم_تسجيل_أضف_خطأ_هوك": "django_llm.logging.add_error_hook",
    "دجانجو_لم_تسجيل_أضف_ريسبونس_هوك": "django_llm.logging.add_response_hook",
    "دجانجو_لم_تسجيل_أضف_ريكويست_هوك": "django_llm.logging.add_request_hook",
    "دجانجو_لم_تسجيل_احذف_خطأ_هوك": "django_llm.logging.remove_error_hook",
    "دجانجو_لم_تسجيل_احذف_ريسبونس_هوك": "django_llm.logging.remove_response_hook",
    "دجانجو_لم_تسجيل_احذف_ريكويست_هوك": "django_llm.logging.remove_request_hook",
    "دجانجو_لم_تسجيل_اسينك_تيميد_ريكويست": "django_llm.logging.async_timed_request",
    "دجانجو_لم_تسجيل_امسح_هوكس": "django_llm.logging.clear_hooks",
    "دجانجو_لم_تسجيل_تيميد_ريكويست": "django_llm.logging.timed_request",
    "دجانجو_لم_تسجيل_سجل_خطأ": "django_llm.logging.log_error",
    "دجانجو_لم_تسجيل_سجل_ريسبونس": "django_llm.logging.log_response",
    "دجانجو_لم_تسجيل_سجل_ريكويست": "django_llm.logging.log_request",
    "دجانجو_لم_تشات": "django_llm.chat",
    "دجانجو_لم_تول_تول": "django_llm.tool.Tool",
    "دجانجو_لم_تول_تول_2": "django_llm.tool.tool",
    "دجانجو_لم_تول_تول_إلى_ستشيما": "django_llm.tool.Tool.to_schema",
    "دجانجو_لم_تول_تول_جلب_باراميتيرس": "django_llm.tool.Tool.get_parameters",
    "دجانجو_لم_تول_تول_يكسيكوت": "django_llm.tool.Tool.execute",
    "دجانجو_لم_تول_فونكتيون_تول": "django_llm.tool.FunctionTool",
    "دجانجو_لم_تول_فونكتيون_تول_جلب_باراميتيرس": "django_llm.tool.FunctionTool.get_parameters",
    "دجانجو_لم_تول_فونكتيون_تول_يكسيكوت": "django_llm.tool.FunctionTool.execute",
    "دجانجو_لم_ستشيما_بارس_جسون_ريسبونس": "django_llm.schema.parse_json_response",
    "دجانجو_لم_ستشيما_ستشيما_إلى_جسون_ستشيما": "django_llm.schema.schema_to_json_schema",
    "دجانجو_لم_كونفيجوراتيون_إعداد": "django_llm.configuration.Config",
    "دجانجو_لم_كونفيجوراتيون_إعداد_جلب_افتراضي_موديل": "django_llm.configuration.Config.get_default_model",
    "دجانجو_لم_كونفيجوراتيون_جلب_إعداد": "django_llm.configuration.get_config",
    "دجانجو_لم_كونفيجوراتيون_كونفيجور": "django_llm.configuration.configure",
    "دجانجو_لم_ميجراتيونس_0001_ينيتيال_ميجراتيون": "django_llm.migrations.0001_initial.Migration",
    "دجانجو_لم_ميساج_توكين_وساج": "django_llm.message.TokenUsage",
    "دجانجو_لم_ميساج_توكين_وساج_كوست": "django_llm.message.TokenUsage.cost",
    "دجانجو_لم_ميساج_تول_استدعاء": "django_llm.message.ToolCall",
    "دجانجو_لم_ميساج_تول_استدعاء_إلى_قاموس": "django_llm.message.ToolCall.to_dict",
    "دجانجو_لم_ميساج_تول_استدعاء_فروم_قاموس": "django_llm.message.ToolCall.from_dict",
    "دجانجو_لم_ميساج_رول": "django_llm.message.Role",
    "دجانجو_لم_ميساج_ميساج": "django_llm.message.Message",
    "دجانجو_لم_ميساج_ميساج_إلى_قاموس": "django_llm.message.Message.to_dict",
    "دجانجو_لم_ميساج_ميساج_اسيستانت": "django_llm.message.Message.assistant",
    "دجانجو_لم_ميساج_ميساج_تول_نتيجة": "django_llm.message.Message.tool_result",
    "دجانجو_لم_ميساج_ميساج_سيستيم": "django_llm.message.Message.system",
    "دجانجو_لم_ميساج_ميساج_فروم_قاموس": "django_llm.message.Message.from_dict",
    "دجانجو_لم_ميساج_ميساج_وسير": "django_llm.message.Message.user",
    "دجانجو_لم_يكسيبتيونس_اوثينتيكاتيون_خطأ": "django_llm.exceptions.AuthenticationError",
    "دجانجو_لم_يكسيبتيونس_بروفيدير_خطأ": "django_llm.exceptions.ProviderError",
    "دجانجو_لم_يكسيبتيونس_تول_خطأ": "django_llm.exceptions.ToolError",
    "دجانجو_لم_يكسيبتيونس_دجانجو_LLM_خطأ": "django_llm.exceptions.DjangoLLMError",
    "دجانجو_لم_يكسيبتيونس_معدل_حد_خطأ": "django_llm.exceptions.RateLimitError",
    "دجانجو_لم_يكسيبتيونس_موديل_نوت_فاوند_خطأ": "django_llm.exceptions.ModelNotFoundError",
    "دجانجو_لم_يكسيبتيونس_ينفاليد_ريكويست_خطأ": "django_llm.exceptions.InvalidRequestError",
}

DJ_LLM_CONSTS = {
    "دجانجو_لم_ميساج_رول_TOOL": "django_llm.message.Role.TOOL",
    "دجانجو_لم_ميساج_رول_USER": "django_llm.message.Role.USER",
    "دجانجو_لم_ميساج_رول_اسيستانت": "django_llm.message.Role.ASSISTANT",
    "دجانجو_لم_ميساج_رول_سيستيم": "django_llm.message.Role.SYSTEM",
}

IMPORT_MODULES = ['django_llm', 'django_llm.apps', 'django_llm.chat', 'django_llm.configuration', 'django_llm.exceptions', 'django_llm.logging', 'django_llm.message', 'django_llm.migrations.0001_initial', 'django_llm.pricing', 'django_llm.providers.anthropic', 'django_llm.providers.azure_openai', 'django_llm.providers.base', 'django_llm.providers.google', 'django_llm.providers.ollama', 'django_llm.providers.openai', 'django_llm.providers.registry', 'django_llm.retry', 'django_llm.schema', 'django_llm.tool']
IMPORT_CHECK = r"(?<![\w.])(?:django_llm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJ_LLM_HELP = [
    "# dj_llm - مكتبة django_llm للغة APL",
]

_DJ_LLM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dj_llm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJ_LLM_CONSTS:
        return DJ_LLM_CONSTS[word]
    if word in DJ_LLM_FUNCS:
        return DJ_LLM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJ_LLM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJ_LLM_TOKEN.sub(_dj_llm_replace, text)
