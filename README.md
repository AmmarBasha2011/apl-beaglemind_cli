Last updated: 2026-12-08

# مكتبة beaglemind_cli للغة APL

مكتبة src للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `src`.

## التثبيت

```
عمار مكتبة تحميل beaglemind_cli
```

أو من داخل مشروعك:

```apl
استورد src
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `src`، فلازم تكون متسطبة:

```
pip install beaglemind-cli
```

## الكلمات اللي بتضيفها

**53 عنصراً عربياً** (الدوال: 44، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سرك_إعداد_إعداد_ماناجير` | `src.config.ConfigManager` | دالة |
| `سرك_إعداد_إعداد_ماناجير_أضف_موديل` | `src.config.ConfigManager.add_model` | دالة |
| `سرك_إعداد_إعداد_ماناجير_احذف_موديل` | `src.config.ConfigManager.remove_model` | دالة |
| `سرك_إعداد_إعداد_ماناجير_جلب` | `src.config.ConfigManager.get` | دالة |
| `سرك_إعداد_إعداد_ماناجير_جلب_باكيندس` | `src.config.ConfigManager.get_backends` | دالة |
| `سرك_إعداد_إعداد_ماناجير_جلب_موديلس` | `src.config.ConfigManager.get_models` | دالة |
| `سرك_إعداد_إعداد_ماناجير_حمّل` | `src.config.ConfigManager.load` | دالة |
| `سرك_إعداد_إعداد_ماناجير_ساف` | `src.config.ConfigManager.save` | دالة |
| `سرك_إعداد_إعداد_ماناجير_ضبط` | `src.config.ConfigManager.set` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري` | `src.tools_registry.OptimizedToolRegistry` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_اقرأ_ملف` | `src.tools_registry.OptimizedToolRegistry.read_file` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_اكتب_ملف` | `src.tools_registry.OptimizedToolRegistry.write_file` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_اناليز_كود` | `src.tools_registry.OptimizedToolRegistry.analyze_code` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_بارس_تول_كالس` | `src.tools_registry.OptimizedToolRegistry.parse_tool_calls` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_جلب_كل_تول_ديفينيتيونس` | `src.tools_registry.OptimizedToolRegistry.get_all_tool_definitions` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_جلب_ماتشين_معلومات` | `src.tools_registry.OptimizedToolRegistry.get_machine_info` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_سيرتش_ين_فيليس` | `src.tools_registry.OptimizedToolRegistry.search_in_files` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_شغّل_كوماند` | `src.tools_registry.OptimizedToolRegistry.run_command` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_شو_ديريكتوري_تري` | `src.tools_registry.OptimizedToolRegistry.show_directory_tree` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_قائمة_ديريكتوري` | `src.tools_registry.OptimizedToolRegistry.list_directory` | دالة |
| `سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_يديت_ملف_أسطر` | `src.tools_registry.OptimizedToolRegistry.edit_file_lines` | دالة |
| `سرك_جراديو_اب_جراديو_RAG_اب` | `src.gradio_app.GradioRAGApp` | دالة |
| `سرك_جراديو_اب_جراديو_RAG_اب_إنشاء_ينتيرفاك` | `src.gradio_app.GradioRAGApp.create_interface` | دالة |
| `سرك_جراديو_اب_جراديو_RAG_اب_امسح_تشات` | `src.gradio_app.GradioRAGApp.clear_chat` | دالة |
| `سرك_جراديو_اب_جراديو_RAG_اب_تشات_ويث_بوت` | `src.gradio_app.GradioRAGApp.chat_with_bot` | دالة |
| `سرك_جراديو_اب_جراديو_RAG_اب_جلب_ديناميك_سوجيستيونس` | `src.gradio_app.GradioRAGApp.get_dynamic_suggestions` | دالة |
| `سرك_جراديو_اب_جراديو_RAG_اب_جينيرات_كود_ملف` | `src.gradio_app.GradioRAGApp.generate_code_file` | دالة |
| `سرك_جراديو_اب_جراديو_RAG_اب_سيتوب_سيستيم` | `src.gradio_app.GradioRAGApp.setup_system` | دالة |
| `سرك_جراديو_اب_جراديو_RAG_اب_فورمات_ساورسيس` | `src.gradio_app.GradioRAGApp.format_sources` | دالة |
| `سرك_جراديو_اب_جراديو_RAG_اب_فورمات_سيرتش_معلومات` | `src.gradio_app.GradioRAGApp.format_search_info` | دالة |
| `سرك_جراديو_اب_جراديو_RAG_اب_كلين_لم_ريسبونس` | `src.gradio_app.GradioRAGApp.clean_llm_response` | دالة |
| `سرك_جراديو_اب_جراديو_RAG_اب_لاونتش` | `src.gradio_app.GradioRAGApp.launch` | دالة |
| `سرك_جراديو_اب_مين` | `src.gradio_app.main` | دالة |
| `سرك_قا_سيستيم_QA_سيستيم` | `src.qa_system.QASystem` | دالة |
| `سرك_قا_سيستيم_QA_سيستيم_اسك_كويستيون` | `src.qa_system.QASystem.ask_question` | دالة |
| `سرك_قا_سيستيم_QA_سيستيم_بدء_كونفيرساتيون` | `src.qa_system.QASystem.start_conversation` | دالة |
| `سرك_قا_سيستيم_QA_سيستيم_تشات_ويث_تولس` | `src.qa_system.QASystem.chat_with_tools` | دالة |
| `سرك_قا_سيستيم_QA_سيستيم_جلب_افيلابل_تولس` | `src.qa_system.QASystem.get_available_tools` | دالة |
| `سرك_قا_سيستيم_QA_سيستيم_جينيرات_كونتيكست_اوار_برومبت` | `src.qa_system.QASystem.generate_context_aware_prompt` | دالة |
| `سرك_قا_سيستيم_QA_سيستيم_ريسيت_كونفيرساتيون` | `src.qa_system.QASystem.reset_conversation` | دالة |
| `سرك_قا_سيستيم_QA_سيستيم_سيرتش` | `src.qa_system.QASystem.search` | دالة |
| `سرك_قا_سيستيم_QA_سيستيم_يكسيكوت_تول` | `src.qa_system.QASystem.execute_tool` | دالة |
| `سرك_مين_جينيرات_انسوير` | `src.main.generate_answer` | دالة |
| `سرك_مين_سيتوب_سيستيم` | `src.main.setup_system` | دالة |
| `سرك_إعداد_GROQ_MODEL_NAME` | `src.config.GROQ_MODEL_NAME` | ثابت |
| `سرك_إعداد_RAG_باكيند_URL` | `src.config.RAG_BACKEND_URL` | ثابت |
| `سرك_إعداد_ريرانك_MODEL` | `src.config.RERANK_MODEL` | ثابت |
| `سرك_إعداد_ريرانك_TOP_K` | `src.config.RERANK_TOP_K` | ثابت |
| `سرك_إعداد_فيكتور_STORE_PATH` | `src.config.VECTOR_STORE_PATH` | ثابت |
| `سرك_إعداد_كوليكتيون_NAME` | `src.config.COLLECTION_NAME` | ثابت |
| `سرك_إعداد_يمبيدينجس_MODEL` | `src.config.EMBEDDINGS_MODEL` | ثابت |
| `سرك_قا_سيستيم_RAG_باكيند_URL` | `src.qa_system.RAG_BACKEND_URL` | ثابت |
| `سرك_قا_سيستيم_كوليكتيون_NAME` | `src.qa_system.COLLECTION_NAME` | ثابت |
