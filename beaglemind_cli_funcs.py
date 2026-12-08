"""مولّد تلقائياً — مكتبة beaglemind_cli لـ APL.

مكتبة src للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية src، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BEAGLEMIND_CLI_FUNCS = {
    "سرك_إعداد_إعداد_ماناجير": "src.config.ConfigManager",
    "سرك_إعداد_إعداد_ماناجير_أضف_موديل": "src.config.ConfigManager.add_model",
    "سرك_إعداد_إعداد_ماناجير_احذف_موديل": "src.config.ConfigManager.remove_model",
    "سرك_إعداد_إعداد_ماناجير_جلب": "src.config.ConfigManager.get",
    "سرك_إعداد_إعداد_ماناجير_جلب_باكيندس": "src.config.ConfigManager.get_backends",
    "سرك_إعداد_إعداد_ماناجير_جلب_موديلس": "src.config.ConfigManager.get_models",
    "سرك_إعداد_إعداد_ماناجير_حمّل": "src.config.ConfigManager.load",
    "سرك_إعداد_إعداد_ماناجير_ساف": "src.config.ConfigManager.save",
    "سرك_إعداد_إعداد_ماناجير_ضبط": "src.config.ConfigManager.set",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري": "src.tools_registry.OptimizedToolRegistry",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_اقرأ_ملف": "src.tools_registry.OptimizedToolRegistry.read_file",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_اكتب_ملف": "src.tools_registry.OptimizedToolRegistry.write_file",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_اناليز_كود": "src.tools_registry.OptimizedToolRegistry.analyze_code",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_بارس_تول_كالس": "src.tools_registry.OptimizedToolRegistry.parse_tool_calls",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_جلب_كل_تول_ديفينيتيونس": "src.tools_registry.OptimizedToolRegistry.get_all_tool_definitions",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_جلب_ماتشين_معلومات": "src.tools_registry.OptimizedToolRegistry.get_machine_info",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_سيرتش_ين_فيليس": "src.tools_registry.OptimizedToolRegistry.search_in_files",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_شغّل_كوماند": "src.tools_registry.OptimizedToolRegistry.run_command",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_شو_ديريكتوري_تري": "src.tools_registry.OptimizedToolRegistry.show_directory_tree",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_قائمة_ديريكتوري": "src.tools_registry.OptimizedToolRegistry.list_directory",
    "سرك_تولس_ريجيستري_وبتيميزيد_تول_ريجيستري_يديت_ملف_أسطر": "src.tools_registry.OptimizedToolRegistry.edit_file_lines",
    "سرك_جراديو_اب_جراديو_RAG_اب": "src.gradio_app.GradioRAGApp",
    "سرك_جراديو_اب_جراديو_RAG_اب_إنشاء_ينتيرفاك": "src.gradio_app.GradioRAGApp.create_interface",
    "سرك_جراديو_اب_جراديو_RAG_اب_امسح_تشات": "src.gradio_app.GradioRAGApp.clear_chat",
    "سرك_جراديو_اب_جراديو_RAG_اب_تشات_ويث_بوت": "src.gradio_app.GradioRAGApp.chat_with_bot",
    "سرك_جراديو_اب_جراديو_RAG_اب_جلب_ديناميك_سوجيستيونس": "src.gradio_app.GradioRAGApp.get_dynamic_suggestions",
    "سرك_جراديو_اب_جراديو_RAG_اب_جينيرات_كود_ملف": "src.gradio_app.GradioRAGApp.generate_code_file",
    "سرك_جراديو_اب_جراديو_RAG_اب_سيتوب_سيستيم": "src.gradio_app.GradioRAGApp.setup_system",
    "سرك_جراديو_اب_جراديو_RAG_اب_فورمات_ساورسيس": "src.gradio_app.GradioRAGApp.format_sources",
    "سرك_جراديو_اب_جراديو_RAG_اب_فورمات_سيرتش_معلومات": "src.gradio_app.GradioRAGApp.format_search_info",
    "سرك_جراديو_اب_جراديو_RAG_اب_كلين_لم_ريسبونس": "src.gradio_app.GradioRAGApp.clean_llm_response",
    "سرك_جراديو_اب_جراديو_RAG_اب_لاونتش": "src.gradio_app.GradioRAGApp.launch",
    "سرك_جراديو_اب_مين": "src.gradio_app.main",
    "سرك_قا_سيستيم_QA_سيستيم": "src.qa_system.QASystem",
    "سرك_قا_سيستيم_QA_سيستيم_اسك_كويستيون": "src.qa_system.QASystem.ask_question",
    "سرك_قا_سيستيم_QA_سيستيم_بدء_كونفيرساتيون": "src.qa_system.QASystem.start_conversation",
    "سرك_قا_سيستيم_QA_سيستيم_تشات_ويث_تولس": "src.qa_system.QASystem.chat_with_tools",
    "سرك_قا_سيستيم_QA_سيستيم_جلب_افيلابل_تولس": "src.qa_system.QASystem.get_available_tools",
    "سرك_قا_سيستيم_QA_سيستيم_جينيرات_كونتيكست_اوار_برومبت": "src.qa_system.QASystem.generate_context_aware_prompt",
    "سرك_قا_سيستيم_QA_سيستيم_ريسيت_كونفيرساتيون": "src.qa_system.QASystem.reset_conversation",
    "سرك_قا_سيستيم_QA_سيستيم_سيرتش": "src.qa_system.QASystem.search",
    "سرك_قا_سيستيم_QA_سيستيم_يكسيكوت_تول": "src.qa_system.QASystem.execute_tool",
    "سرك_مين_جينيرات_انسوير": "src.main.generate_answer",
    "سرك_مين_سيتوب_سيستيم": "src.main.setup_system",
}

BEAGLEMIND_CLI_CONSTS = {
    "سرك_إعداد_GROQ_MODEL_NAME": "src.config.GROQ_MODEL_NAME",
    "سرك_إعداد_RAG_باكيند_URL": "src.config.RAG_BACKEND_URL",
    "سرك_إعداد_ريرانك_MODEL": "src.config.RERANK_MODEL",
    "سرك_إعداد_ريرانك_TOP_K": "src.config.RERANK_TOP_K",
    "سرك_إعداد_فيكتور_STORE_PATH": "src.config.VECTOR_STORE_PATH",
    "سرك_إعداد_كوليكتيون_NAME": "src.config.COLLECTION_NAME",
    "سرك_إعداد_يمبيدينجس_MODEL": "src.config.EMBEDDINGS_MODEL",
    "سرك_قا_سيستيم_RAG_باكيند_URL": "src.qa_system.RAG_BACKEND_URL",
    "سرك_قا_سيستيم_كوليكتيون_NAME": "src.qa_system.COLLECTION_NAME",
}

IMPORT_MODULES = ['src', 'src.config', 'src.gradio_app', 'src.main', 'src.qa_system', 'src.tools_registry']
IMPORT_CHECK = r"(?<![\w.])(?:src)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BEAGLEMIND_CLI_HELP = [
    "# beaglemind_cli - مكتبة src للغة APL",
]

_BEAGLEMIND_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _beaglemind_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BEAGLEMIND_CLI_CONSTS:
        return BEAGLEMIND_CLI_CONSTS[word]
    if word in BEAGLEMIND_CLI_FUNCS:
        return BEAGLEMIND_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BEAGLEMIND_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BEAGLEMIND_CLI_TOKEN.sub(_beaglemind_cli_replace, text)
