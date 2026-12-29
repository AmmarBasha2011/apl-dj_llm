Last updated: 2026-12-08

# مكتبة dj_llm للغة APL

مكتبة django_llm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `django_llm`.

## التثبيت

```
عمار مكتبة تحميل dj_llm
```

أو من داخل مشروعك:

```apl
استورد django_llm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `django_llm`، فلازم تكون متسطبة:

```
pip install dj-llm
```

## الكلمات اللي بتضيفها

**100 عنصراً عربياً** (الدوال: 96، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دجانجو_لم_إعادة_محاولة_إعادة_محاولة_إعداد` | `django_llm.retry.RetryConfig` | دالة |
| `دجانجو_لم_إعادة_محاولة_شاولد_إعادة_محاولة` | `django_llm.retry.should_retry` | دالة |
| `دجانجو_لم_إعادة_محاولة_كالكولات_باكوف` | `django_llm.retry.calculate_backoff` | دالة |
| `دجانجو_لم_إعادة_محاولة_ويث_إعادة_محاولة` | `django_llm.retry.with_retry` | دالة |
| `دجانجو_لم_إعادة_محاولة_ويث_اسينك_إعادة_محاولة` | `django_llm.retry.with_async_retry` | دالة |
| `دجانجو_لم_ابس_دجانجو_LLM_إعداد` | `django_llm.apps.DjangoLLMConfig` | دالة |
| `دجانجو_لم_بروفيديرس_أساس_بروفيدير` | `django_llm.providers.base.Provider` | دالة |
| `دجانجو_لم_بروفيديرس_أساس_بروفيدير_استريم` | `django_llm.providers.base.Provider.astream` | دالة |
| `دجانجو_لم_بروفيديرس_أساس_بروفيدير_اكومبليت` | `django_llm.providers.base.Provider.acomplete` | دالة |
| `دجانجو_لم_بروفيديرس_أساس_بروفيدير_تدفق` | `django_llm.providers.base.Provider.stream` | دالة |
| `دجانجو_لم_بروفيديرس_أساس_بروفيدير_فورمات_تولس` | `django_llm.providers.base.Provider.format_tools` | دالة |
| `دجانجو_لم_بروفيديرس_أساس_بروفيدير_كومبليت` | `django_llm.providers.base.Provider.complete` | دالة |
| `دجانجو_لم_بروفيديرس_ازور_وبيني_ازور_افتح_AI_بروفيدير` | `django_llm.providers.azure_openai.AzureOpenAIProvider` | دالة |
| `دجانجو_لم_بروفيديرس_ازور_وبيني_ازور_افتح_AI_بروفيدير_استريم` | `django_llm.providers.azure_openai.AzureOpenAIProvider.astream` | دالة |
| `دجانجو_لم_بروفيديرس_ازور_وبيني_ازور_افتح_AI_بروفيدير_اكومبليت` | `django_llm.providers.azure_openai.AzureOpenAIProvider.acomplete` | دالة |
| `دجانجو_لم_بروفيديرس_ازور_وبيني_ازور_افتح_AI_بروفيدير_تدفق` | `django_llm.providers.azure_openai.AzureOpenAIProvider.stream` | دالة |
| `دجانجو_لم_بروفيديرس_ازور_وبيني_ازور_افتح_AI_بروفيدير_فورمات_تولس` | `django_llm.providers.azure_openai.AzureOpenAIProvider.format_tools` | دالة |
| `دجانجو_لم_بروفيديرس_ازور_وبيني_ازور_افتح_AI_بروفيدير_كومبليت` | `django_llm.providers.azure_openai.AzureOpenAIProvider.complete` | دالة |
| `دجانجو_لم_بروفيديرس_انثروبيك_انثروبيك_بروفيدير` | `django_llm.providers.anthropic.AnthropicProvider` | دالة |
| `دجانجو_لم_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_استريم` | `django_llm.providers.anthropic.AnthropicProvider.astream` | دالة |
| `دجانجو_لم_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_اكومبليت` | `django_llm.providers.anthropic.AnthropicProvider.acomplete` | دالة |
| `دجانجو_لم_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_تدفق` | `django_llm.providers.anthropic.AnthropicProvider.stream` | دالة |
| `دجانجو_لم_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_فورمات_تولس` | `django_llm.providers.anthropic.AnthropicProvider.format_tools` | دالة |
| `دجانجو_لم_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_كومبليت` | `django_llm.providers.anthropic.AnthropicProvider.complete` | دالة |
| `دجانجو_لم_بروفيديرس_جوجل_جوجل_بروفيدير` | `django_llm.providers.google.GoogleProvider` | دالة |
| `دجانجو_لم_بروفيديرس_جوجل_جوجل_بروفيدير_استريم` | `django_llm.providers.google.GoogleProvider.astream` | دالة |
| `دجانجو_لم_بروفيديرس_جوجل_جوجل_بروفيدير_اكومبليت` | `django_llm.providers.google.GoogleProvider.acomplete` | دالة |
| `دجانجو_لم_بروفيديرس_جوجل_جوجل_بروفيدير_تدفق` | `django_llm.providers.google.GoogleProvider.stream` | دالة |
| `دجانجو_لم_بروفيديرس_جوجل_جوجل_بروفيدير_فورمات_تولس` | `django_llm.providers.google.GoogleProvider.format_tools` | دالة |
| `دجانجو_لم_بروفيديرس_جوجل_جوجل_بروفيدير_كومبليت` | `django_llm.providers.google.GoogleProvider.complete` | دالة |
| `دجانجو_لم_بروفيديرس_ريجيستري_جلب_بروفيدير` | `django_llm.providers.registry.get_provider` | دالة |
| `دجانجو_لم_بروفيديرس_ريجيستري_جلب_بروفيدير_اسم_فور_موديل` | `django_llm.providers.registry.get_provider_name_for_model` | دالة |
| `دجانجو_لم_بروفيديرس_ريجيستري_جلب_بروفيدير_فور_موديل` | `django_llm.providers.registry.get_provider_for_model` | دالة |
| `دجانجو_لم_بروفيديرس_وبيني_افتح_AI_بروفيدير` | `django_llm.providers.openai.OpenAIProvider` | دالة |
| `دجانجو_لم_بروفيديرس_وبيني_افتح_AI_بروفيدير_استريم` | `django_llm.providers.openai.OpenAIProvider.astream` | دالة |
| `دجانجو_لم_بروفيديرس_وبيني_افتح_AI_بروفيدير_اكومبليت` | `django_llm.providers.openai.OpenAIProvider.acomplete` | دالة |
| `دجانجو_لم_بروفيديرس_وبيني_افتح_AI_بروفيدير_تدفق` | `django_llm.providers.openai.OpenAIProvider.stream` | دالة |
| `دجانجو_لم_بروفيديرس_وبيني_افتح_AI_بروفيدير_فورمات_تولس` | `django_llm.providers.openai.OpenAIProvider.format_tools` | دالة |
| `دجانجو_لم_بروفيديرس_وبيني_افتح_AI_بروفيدير_كومبليت` | `django_llm.providers.openai.OpenAIProvider.complete` | دالة |
| `دجانجو_لم_بروفيديرس_ولاما_ولاما_بروفيدير` | `django_llm.providers.ollama.OllamaProvider` | دالة |
| `دجانجو_لم_بروفيديرس_ولاما_ولاما_بروفيدير_استريم` | `django_llm.providers.ollama.OllamaProvider.astream` | دالة |
| `دجانجو_لم_بروفيديرس_ولاما_ولاما_بروفيدير_اكومبليت` | `django_llm.providers.ollama.OllamaProvider.acomplete` | دالة |
| `دجانجو_لم_بروفيديرس_ولاما_ولاما_بروفيدير_تدفق` | `django_llm.providers.ollama.OllamaProvider.stream` | دالة |
| `دجانجو_لم_بروفيديرس_ولاما_ولاما_بروفيدير_فورمات_تولس` | `django_llm.providers.ollama.OllamaProvider.format_tools` | دالة |
| `دجانجو_لم_بروفيديرس_ولاما_ولاما_بروفيدير_كومبليت` | `django_llm.providers.ollama.OllamaProvider.complete` | دالة |
| `دجانجو_لم_بريسينج_جلب_موديل_بريسينج` | `django_llm.pricing.get_model_pricing` | دالة |
| `دجانجو_لم_بريسينج_كالكولات_كوست` | `django_llm.pricing.calculate_cost` | دالة |
| `دجانجو_لم_بريسينج_موديل_بريسينج` | `django_llm.pricing.ModelPricing` | دالة |
| `دجانجو_لم_تسجيل_أضف_خطأ_هوك` | `django_llm.logging.add_error_hook` | دالة |
| `دجانجو_لم_تسجيل_أضف_ريسبونس_هوك` | `django_llm.logging.add_response_hook` | دالة |
| `دجانجو_لم_تسجيل_أضف_ريكويست_هوك` | `django_llm.logging.add_request_hook` | دالة |
| `دجانجو_لم_تسجيل_احذف_خطأ_هوك` | `django_llm.logging.remove_error_hook` | دالة |
| `دجانجو_لم_تسجيل_احذف_ريسبونس_هوك` | `django_llm.logging.remove_response_hook` | دالة |
| `دجانجو_لم_تسجيل_احذف_ريكويست_هوك` | `django_llm.logging.remove_request_hook` | دالة |
| `دجانجو_لم_تسجيل_اسينك_تيميد_ريكويست` | `django_llm.logging.async_timed_request` | دالة |
| `دجانجو_لم_تسجيل_امسح_هوكس` | `django_llm.logging.clear_hooks` | دالة |
| `دجانجو_لم_تسجيل_تيميد_ريكويست` | `django_llm.logging.timed_request` | دالة |
| `دجانجو_لم_تسجيل_سجل_خطأ` | `django_llm.logging.log_error` | دالة |
| `دجانجو_لم_تسجيل_سجل_ريسبونس` | `django_llm.logging.log_response` | دالة |
| `دجانجو_لم_تسجيل_سجل_ريكويست` | `django_llm.logging.log_request` | دالة |
| `دجانجو_لم_تشات` | `django_llm.chat` | دالة |
| `دجانجو_لم_تول_تول` | `django_llm.tool.Tool` | دالة |
| `دجانجو_لم_تول_تول_2` | `django_llm.tool.tool` | دالة |
| `دجانجو_لم_تول_تول_إلى_ستشيما` | `django_llm.tool.Tool.to_schema` | دالة |
| `دجانجو_لم_تول_تول_جلب_باراميتيرس` | `django_llm.tool.Tool.get_parameters` | دالة |
| `دجانجو_لم_تول_تول_يكسيكوت` | `django_llm.tool.Tool.execute` | دالة |
| `دجانجو_لم_تول_فونكتيون_تول` | `django_llm.tool.FunctionTool` | دالة |
| `دجانجو_لم_تول_فونكتيون_تول_جلب_باراميتيرس` | `django_llm.tool.FunctionTool.get_parameters` | دالة |
| `دجانجو_لم_تول_فونكتيون_تول_يكسيكوت` | `django_llm.tool.FunctionTool.execute` | دالة |
| `دجانجو_لم_ستشيما_بارس_جسون_ريسبونس` | `django_llm.schema.parse_json_response` | دالة |
| `دجانجو_لم_ستشيما_ستشيما_إلى_جسون_ستشيما` | `django_llm.schema.schema_to_json_schema` | دالة |
| `دجانجو_لم_كونفيجوراتيون_إعداد` | `django_llm.configuration.Config` | دالة |
| `دجانجو_لم_كونفيجوراتيون_إعداد_جلب_افتراضي_موديل` | `django_llm.configuration.Config.get_default_model` | دالة |
| `دجانجو_لم_كونفيجوراتيون_جلب_إعداد` | `django_llm.configuration.get_config` | دالة |
| `دجانجو_لم_كونفيجوراتيون_كونفيجور` | `django_llm.configuration.configure` | دالة |
| `دجانجو_لم_ميجراتيونس_0001_ينيتيال_ميجراتيون` | `django_llm.migrations.0001_initial.Migration` | دالة |
| `دجانجو_لم_ميساج_توكين_وساج` | `django_llm.message.TokenUsage` | دالة |
| `دجانجو_لم_ميساج_توكين_وساج_كوست` | `django_llm.message.TokenUsage.cost` | دالة |
| `دجانجو_لم_ميساج_تول_استدعاء` | `django_llm.message.ToolCall` | دالة |
| `دجانجو_لم_ميساج_تول_استدعاء_إلى_قاموس` | `django_llm.message.ToolCall.to_dict` | دالة |
| `دجانجو_لم_ميساج_تول_استدعاء_فروم_قاموس` | `django_llm.message.ToolCall.from_dict` | دالة |
| `دجانجو_لم_ميساج_رول` | `django_llm.message.Role` | دالة |
| `دجانجو_لم_ميساج_ميساج` | `django_llm.message.Message` | دالة |
| `دجانجو_لم_ميساج_ميساج_إلى_قاموس` | `django_llm.message.Message.to_dict` | دالة |
| `دجانجو_لم_ميساج_ميساج_اسيستانت` | `django_llm.message.Message.assistant` | دالة |
| `دجانجو_لم_ميساج_ميساج_تول_نتيجة` | `django_llm.message.Message.tool_result` | دالة |
| `دجانجو_لم_ميساج_ميساج_سيستيم` | `django_llm.message.Message.system` | دالة |
| `دجانجو_لم_ميساج_ميساج_فروم_قاموس` | `django_llm.message.Message.from_dict` | دالة |
| `دجانجو_لم_ميساج_ميساج_وسير` | `django_llm.message.Message.user` | دالة |
| `دجانجو_لم_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `django_llm.exceptions.AuthenticationError` | دالة |
| `دجانجو_لم_يكسيبتيونس_بروفيدير_خطأ` | `django_llm.exceptions.ProviderError` | دالة |
| `دجانجو_لم_يكسيبتيونس_تول_خطأ` | `django_llm.exceptions.ToolError` | دالة |
| `دجانجو_لم_يكسيبتيونس_دجانجو_LLM_خطأ` | `django_llm.exceptions.DjangoLLMError` | دالة |
| `دجانجو_لم_يكسيبتيونس_معدل_حد_خطأ` | `django_llm.exceptions.RateLimitError` | دالة |
| `دجانجو_لم_يكسيبتيونس_موديل_نوت_فاوند_خطأ` | `django_llm.exceptions.ModelNotFoundError` | دالة |
| `دجانجو_لم_يكسيبتيونس_ينفاليد_ريكويست_خطأ` | `django_llm.exceptions.InvalidRequestError` | دالة |
| `دجانجو_لم_ميساج_رول_TOOL` | `django_llm.message.Role.TOOL` | ثابت |
| `دجانجو_لم_ميساج_رول_USER` | `django_llm.message.Role.USER` | ثابت |
| `دجانجو_لم_ميساج_رول_اسيستانت` | `django_llm.message.Role.ASSISTANT` | ثابت |
| `دجانجو_لم_ميساج_رول_سيستيم` | `django_llm.message.Role.SYSTEM` | ثابت |
