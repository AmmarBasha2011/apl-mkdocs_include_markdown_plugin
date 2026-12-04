"""مولّد تلقائياً — مكتبة mkdocs_include_markdown_plugin لـ APL.

مكتبة mkdocs_include_markdown_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_include_markdown_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_INCLUDE_MARKDOWN_PLUGIN_FUNCS = {
    "مكدوكس_تضمين_ماركدون_بلوجين_إعداد_بلوجين_إعداد": "mkdocs_include_markdown_plugin.config.PluginConfig",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_احذف_يامل_فرونت_ماتير": "mkdocs_include_markdown_plugin.process.remove_yaml_front_matter",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_اقرأ_ملف": "mkdocs_include_markdown_plugin.process.read_file",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_اقرأ_ورل": "mkdocs_include_markdown_plugin.process.read_url",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_ترانسفورم_ب_حسب_ب_سكيبينج_كوديبلوكس": "mkdocs_include_markdown_plugin.process.transform_p_by_p_skipping_codeblocks",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_ترانسفورم_سطر_حسب_سطر_سكيبينج_كوديبلوكس": "mkdocs_include_markdown_plugin.process.transform_line_by_line_skipping_codeblocks",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_رتّب_باثس": "mkdocs_include_markdown_plugin.process.sort_paths",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_رستريب_تريلينج_نيولينيس": "mkdocs_include_markdown_plugin.process.rstrip_trailing_newlines",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_ريوريت_ريلاتيف_ورلس": "mkdocs_include_markdown_plugin.process.rewrite_relative_urls",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_ساف_وس_مسار_ريلباث": "mkdocs_include_markdown_plugin.process.safe_os_path_relpath",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_صفّي_باثس": "mkdocs_include_markdown_plugin.process.filter_paths",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_صفّي_ينكلوسيونس": "mkdocs_include_markdown_plugin.process.filter_inclusions",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_طبيعي_رتّب_مفتاح": "mkdocs_include_markdown_plugin.process.natural_sort_key",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_لينينو_فروم_كونتينت_بدء": "mkdocs_include_markdown_plugin.process.lineno_from_content_start",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_ملف_لينينو_ميساج": "mkdocs_include_markdown_plugin.process.file_lineno_message",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_هل_ابسولوت_مسار": "mkdocs_include_markdown_plugin.process.is_absolute_path",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_هل_انتشور": "mkdocs_include_markdown_plugin.process.is_anchor",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_هل_ريلاتيف_مسار": "mkdocs_include_markdown_plugin.process.is_relative_path",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_هل_ورل": "mkdocs_include_markdown_plugin.process.is_url",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_ينتيربريت_يسكابيس": "mkdocs_include_markdown_plugin.process.interpret_escapes",
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_ينكريس_هيدينجس_وفسيت": "mkdocs_include_markdown_plugin.process.increase_headings_offset",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلاسيهولديرس_بويلد_بلاسيهولدير": "mkdocs_include_markdown_plugin.placeholders.build_placeholder",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلاسيهولديرس_ساف_بلاسيهولدير": "mkdocs_include_markdown_plugin.placeholders.save_placeholder",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلاسيهولديرس_ونيسكاب_بلاسيهولديرس": "mkdocs_include_markdown_plugin.placeholders.unescape_placeholders",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلاسيهولديرس_يسكاب_بلاسيهولديرس": "mkdocs_include_markdown_plugin.placeholders.escape_placeholders",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلوجين_تضمين_ماركدون_بلوجين": "mkdocs_include_markdown_plugin.plugin.IncludeMarkdownPlugin",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلوجين_تضمين_ماركدون_بلوجين_عند_إعداد": "mkdocs_include_markdown_plugin.plugin.IncludeMarkdownPlugin.on_config",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلوجين_تضمين_ماركدون_بلوجين_عند_باج_كونتينت": "mkdocs_include_markdown_plugin.plugin.IncludeMarkdownPlugin.on_page_content",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلوجين_تضمين_ماركدون_بلوجين_عند_باج_ماركدون": "mkdocs_include_markdown_plugin.plugin.IncludeMarkdownPlugin.on_page_markdown",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلوجين_تضمين_ماركدون_بلوجين_عند_سيرف": "mkdocs_include_markdown_plugin.plugin.IncludeMarkdownPlugin.on_serve",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_إنشاء_تضمين_تاج": "mkdocs_include_markdown_plugin.directive.create_include_tag",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_بارس_فيلينام_ارجومينت": "mkdocs_include_markdown_plugin.directive.parse_filename_argument",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_بارس_منطقي_خيارات": "mkdocs_include_markdown_plugin.directive.parse_bool_options",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_بارس_نص_ارجومينت": "mkdocs_include_markdown_plugin.directive.parse_string_argument",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_بارس_وردير_خيار": "mkdocs_include_markdown_plugin.directive.parse_order_option",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_ديريكتيف_منطقي_ارجومينت": "mkdocs_include_markdown_plugin.directive.DirectiveBoolArgument",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_ريسولف_ملف_باثس_إلى_استثناء": "mkdocs_include_markdown_plugin.directive.resolve_file_paths_to_exclude",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_ريسولف_ملف_باثس_إلى_تضمين": "mkdocs_include_markdown_plugin.directive.resolve_file_paths_to_include",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_فاليدات_وردير_خيار": "mkdocs_include_markdown_plugin.directive.validate_order_option",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_وارن_ينفاليد_ديريكتيف_ارجومينتس": "mkdocs_include_markdown_plugin.directive.warn_invalid_directive_arguments",
    "مكدوكس_تضمين_ماركدون_بلوجين_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_ديريكتوري": "mkdocs_include_markdown_plugin.cache.get_cache_directory",
    "مكدوكس_تضمين_ماركدون_بلوجين_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "mkdocs_include_markdown_plugin.cache.Cache",
    "مكدوكس_تضمين_ماركدون_بلوجين_ذاكرة_مؤقتة_ذاكرة_مؤقتة_اقرأ_ملف": "mkdocs_include_markdown_plugin.cache.Cache.read_file",
    "مكدوكس_تضمين_ماركدون_بلوجين_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب": "mkdocs_include_markdown_plugin.cache.Cache.get_",
    "مكدوكس_تضمين_ماركدون_بلوجين_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب_كريتيون_وقت_فروم_فباث": "mkdocs_include_markdown_plugin.cache.Cache.get_creation_time_from_fpath",
    "مكدوكس_تضمين_ماركدون_بلوجين_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جينيرات_فريد_مفتاح_فروم_ورل": "mkdocs_include_markdown_plugin.cache.Cache.generate_unique_key_from_url",
    "مكدوكس_تضمين_ماركدون_بلوجين_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط": "mkdocs_include_markdown_plugin.cache.Cache.set_",
    "مكدوكس_تضمين_ماركدون_بلوجين_ذاكرة_مؤقتة_ذاكرة_مؤقتة_كلين": "mkdocs_include_markdown_plugin.cache.Cache.clean",
    "مكدوكس_تضمين_ماركدون_بلوجين_ذاكرة_مؤقتة_هل_بلاتفورمديرس_ينستاليد": "mkdocs_include_markdown_plugin.cache.is_platformdirs_installed",
    "مكدوكس_تضمين_ماركدون_بلوجين_ذاكرة_مؤقتة_ينيتياليز_ذاكرة_مؤقتة": "mkdocs_include_markdown_plugin.cache.initialize_cache",
    "مكدوكس_تضمين_ماركدون_بلوجين_فيليس_واتشير_فيليس_واتشير": "mkdocs_include_markdown_plugin.files_watcher.FilesWatcher",
    "مكدوكس_تضمين_ماركدون_بلوجين_يفينت_جلب_ملف_كونتينت": "mkdocs_include_markdown_plugin.event.get_file_content",
    "مكدوكس_تضمين_ماركدون_بلوجين_يفينت_سيتينجس": "mkdocs_include_markdown_plugin.event.Settings",
    "مكدوكس_تضمين_ماركدون_بلوجين_يفينت_عند_باج_ماركدون": "mkdocs_include_markdown_plugin.event.on_page_markdown",
}

MKDOCS_INCLUDE_MARKDOWN_PLUGIN_CONSTS = {
    "مكدوكس_تضمين_ماركدون_بلوجين_بروسيس_TYPE_تشيكينج": "mkdocs_include_markdown_plugin.process.TYPE_CHECKING",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلاسيهولديرس_ETX": "mkdocs_include_markdown_plugin.placeholders.ETX",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلاسيهولديرس_STX": "mkdocs_include_markdown_plugin.placeholders.STX",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلاسيهولديرس_ينلين_بلاسيهولدير_بريفيكس": "mkdocs_include_markdown_plugin.placeholders.INLINE_PLACEHOLDER_PREFIX",
    "مكدوكس_تضمين_ماركدون_بلوجين_بلوجين_TYPE_تشيكينج": "mkdocs_include_markdown_plugin.plugin.TYPE_CHECKING",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_GLOB_FLAGS": "mkdocs_include_markdown_plugin.directive.GLOB_FLAGS",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_RE_يسكابيد_بونكتواتيون": "mkdocs_include_markdown_plugin.directive.RE_ESCAPED_PUNCTUATION",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_TYPE_تشيكينج": "mkdocs_include_markdown_plugin.directive.TYPE_CHECKING",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_تضمين_TAG_RE": "mkdocs_include_markdown_plugin.directive.INCLUDE_TAG_RE",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_داوبل_كوتيد_STR_RE": "mkdocs_include_markdown_plugin.directive.DOUBLE_QUOTED_STR_RE",
    "مكدوكس_تضمين_ماركدون_بلوجين_ديريكتيف_سينجل_كوتيد_STR_RE": "mkdocs_include_markdown_plugin.directive.SINGLE_QUOTED_STR_RE",
    "مكدوكس_تضمين_ماركدون_بلوجين_يفينت_GLOB_FLAGS": "mkdocs_include_markdown_plugin.event.GLOB_FLAGS",
    "مكدوكس_تضمين_ماركدون_بلوجين_يفينت_TYPE_تشيكينج": "mkdocs_include_markdown_plugin.event.TYPE_CHECKING",
}

IMPORT_MODULES = ['mkdocs_include_markdown_plugin', 'mkdocs_include_markdown_plugin.cache', 'mkdocs_include_markdown_plugin.config', 'mkdocs_include_markdown_plugin.directive', 'mkdocs_include_markdown_plugin.event', 'mkdocs_include_markdown_plugin.files_watcher', 'mkdocs_include_markdown_plugin.placeholders', 'mkdocs_include_markdown_plugin.plugin', 'mkdocs_include_markdown_plugin.process']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_include_markdown_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_INCLUDE_MARKDOWN_PLUGIN_HELP = [
    "# mkdocs_include_markdown_plugin - مكتبة mkdocs_include_markdown_plugin للغة APL",
]

_MKDOCS_INCLUDE_MARKDOWN_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_include_markdown_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_INCLUDE_MARKDOWN_PLUGIN_CONSTS:
        return MKDOCS_INCLUDE_MARKDOWN_PLUGIN_CONSTS[word]
    if word in MKDOCS_INCLUDE_MARKDOWN_PLUGIN_FUNCS:
        return MKDOCS_INCLUDE_MARKDOWN_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_INCLUDE_MARKDOWN_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_INCLUDE_MARKDOWN_PLUGIN_TOKEN.sub(_mkdocs_include_markdown_plugin_replace, text)
