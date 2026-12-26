"""مولّد تلقائياً — مكتبة sphinx_markdown_builder لـ APL.

مكتبة sphinx_markdown_builder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_markdown_builder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_MARKDOWN_BUILDER_FUNCS = {
    "مكتبة_بويلدير_جلب_مود_وقت_يف_يكسيستس": "sphinx_markdown_builder.builder.get_mod_time_if_exists",
    "مكتبة_بويلدير_ماركدون_بويلدير": "sphinx_markdown_builder.builder.MarkdownBuilder",
    "مكتبة_بويلدير_ماركدون_بويلدير_اكتب_دوك": "sphinx_markdown_builder.builder.MarkdownBuilder.write_doc",
    "مكتبة_بويلدير_ماركدون_بويلدير_بريبار_وريتينج": "sphinx_markdown_builder.builder.MarkdownBuilder.prepare_writing",
    "مكتبة_بويلدير_ماركدون_بويلدير_جلب_اوتداتيد_دوكس": "sphinx_markdown_builder.builder.MarkdownBuilder.get_outdated_docs",
    "مكتبة_بويلدير_ماركدون_بويلدير_جلب_تارجيت_وري": "sphinx_markdown_builder.builder.MarkdownBuilder.get_target_uri",
    "مكتبة_بويلدير_ماركدون_بويلدير_فينيش": "sphinx_markdown_builder.builder.MarkdownBuilder.finish",
    "مكتبة_بويلدير_ماركدون_بويلدير_ينيت": "sphinx_markdown_builder.builder.MarkdownBuilder.init",
    "مكتبة_بويلدير_يو_هاندلير": "sphinx_markdown_builder.builder.io_handler",
    "مكتبة_ترانسلاتور_بوشينج_ستاتوس": "sphinx_markdown_builder.translator.pushing_status",
    "مكتبة_ترانسلاتور_بوشينج_كونتيكست": "sphinx_markdown_builder.translator.pushing_context",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور": "sphinx_markdown_builder.translator.MarkdownTranslator",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_أضف": "sphinx_markdown_builder.translator.MarkdownTranslator.add",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_استيكست": "sphinx_markdown_builder.translator.MarkdownTranslator.astext",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_بوليت_قائمة": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_bullet_list",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_تبودي": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_tbody",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_ثيد": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_thead",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_دوكتيست_بلوك": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_doctest_block",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_ديسك_باراميتير": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_desc_parameter",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_ديسك_باراميتيرليست": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_desc_parameterlist",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_رو": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_row",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_سطر": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_line",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_فيلد": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_field",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_فيلد_قائمة": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_field_list",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_قائمة_عنصر": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_list_item",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_لابيل": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_label",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_ليتيرال": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_literal",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_ليتيرال_بلوك": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_literal_block",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_ماث": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_math",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_ماث_بلوك": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_math_block",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_ينتري": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_entry",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ديبارت_ينوميراتيد_قائمة": "sphinx_markdown_builder.translator.MarkdownTranslator.depart_enumerated_list",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_اتينتيون": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_attention",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_باراجراف": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_paragraph",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_بروبليماتيك": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_problematic",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_بلوك_كوت": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_block_quote",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_بوليت_قائمة": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_bullet_list",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_تابل": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_table",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_تارجيت": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_target",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_تبودي": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_tbody",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ترانسيتيون": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_transition",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_توبيك": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_topic",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_تيب": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_tip",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_تيتل": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_title",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_تيرم": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_term",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ثيد": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_thead",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_خطأ": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_error",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_دانجير": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_danger",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_دوكتيست_بلوك": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_doctest_block",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_دونلود_ريفيرينك": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_download_reference",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ديسك": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_desc",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ديسك_باراميتير": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_desc_parameter",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ديسك_باراميتيرليست": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_desc_parameterlist",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ديسك_ريتورنس": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_desc_returns",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ديسك_سيجناتور": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_desc_signature",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ديفينيتيون": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_definition",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_رو": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_row",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_روبريك": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_rubric",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ريفيرينك": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_reference",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_سطر": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_line",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_سطر_بلوك": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_line_block",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_سوبتيتل": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_subtitle",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_سيالسو": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_seealso",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_سيكتيون": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_section",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_فوتنوت": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_footnote",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_فوتنوت_ريفيرينك": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_footnote_reference",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_فيرسيونموديفيد": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_versionmodified",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_فيلد": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_field",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_فيلد_بودي": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_field_body",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_فيلد_قائمة": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_field_list",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_قائمة_عنصر": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_list_item",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_كاوتيون": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_caution",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_كومباكت_باراجراف": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_compact_paragraph",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_كومينت": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_comment",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_لابيل": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_label",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ليتيرال": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_literal",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ليتيرال_بلوك": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_literal_block",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ماث": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_math",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ماث_بلوك": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_math_block",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_نص": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_Text",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_نوت": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_note",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_هينت": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_hint",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_وارنينج": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_warning",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_يماج": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_image",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_يمبورتانت": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_important",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ينتري": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_entry",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_فيسيت_ينوميراتيد_قائمة": "sphinx_markdown_builder.translator.MarkdownTranslator.visit_enumerated_list",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ونكنون_فيسيت": "sphinx_markdown_builder.translator.MarkdownTranslator.unknown_visit",
    "مكتبة_ترانسلاتور_ماركدون_ترانسلاتور_ينسور_يول": "sphinx_markdown_builder.translator.MarkdownTranslator.ensure_eol",
    "مكتبة_سيتوب": "sphinx_markdown_builder.setup",
    "مكتبة_كونتيكستس_بوش_كونتيكست": "sphinx_markdown_builder.contexts.PushContext",
    "مكتبة_كونتيكستس_بوش_كونتيكست_إنشاء": "sphinx_markdown_builder.contexts.PushContext.create",
    "مكتبة_كونتيكستس_تابل_كونتيكست": "sphinx_markdown_builder.contexts.TableContext",
    "مكتبة_كونتيكستس_تابل_كونتيكست_ماك": "sphinx_markdown_builder.contexts.TableContext.make",
    "مكتبة_كونتيكستس_تابل_كونتيكست_ماك_رو": "sphinx_markdown_builder.contexts.TableContext.make_row",
    "مكتبة_كونتيكستس_تابل_كونتيكست_يكسيت_بودي": "sphinx_markdown_builder.contexts.TableContext.exit_body",
    "مكتبة_كونتيكستس_تابل_كونتيكست_يكسيت_رأس": "sphinx_markdown_builder.contexts.TableContext.exit_head",
    "مكتبة_كونتيكستس_تابل_كونتيكست_يكسيت_رو": "sphinx_markdown_builder.contexts.TableContext.exit_row",
    "مكتبة_كونتيكستس_تابل_كونتيكست_يكسيت_ينتري": "sphinx_markdown_builder.contexts.TableContext.exit_entry",
    "مكتبة_كونتيكستس_تابل_كونتيكست_ينتير_بودي": "sphinx_markdown_builder.contexts.TableContext.enter_body",
    "مكتبة_كونتيكستس_تابل_كونتيكست_ينتير_رأس": "sphinx_markdown_builder.contexts.TableContext.enter_head",
    "مكتبة_كونتيكستس_تابل_كونتيكست_ينتير_رو": "sphinx_markdown_builder.contexts.TableContext.enter_row",
    "مكتبة_كونتيكستس_تابل_كونتيكست_ينتير_ينتري": "sphinx_markdown_builder.contexts.TableContext.enter_entry",
    "مكتبة_كونتيكستس_تيتل_كونتيكست": "sphinx_markdown_builder.contexts.TitleContext",
    "مكتبة_كونتيكستس_تيتل_كونتيكست_ماك": "sphinx_markdown_builder.contexts.TitleContext.make",
    "مكتبة_كونتيكستس_ريبلاك_مولتي_سطر_بريك": "sphinx_markdown_builder.contexts.replace_multi_line_break",
    "مكتبة_كونتيكستس_سوب_كونتيكست": "sphinx_markdown_builder.contexts.SubContext",
    "مكتبة_كونتيكستس_سوب_كونتيكست_أضف": "sphinx_markdown_builder.contexts.SubContext.add",
    "مكتبة_كونتيكستس_سوب_كونتيكست_بارامس": "sphinx_markdown_builder.contexts.SubContextParams",
    "مكتبة_كونتيكستس_سوب_كونتيكست_فورك_يول": "sphinx_markdown_builder.contexts.SubContext.force_eol",
    "مكتبة_كونتيكستس_سوب_كونتيكست_ماك": "sphinx_markdown_builder.contexts.SubContext.make",
    "مكتبة_كونتيكستس_سوب_كونتيكست_ينسور_يول": "sphinx_markdown_builder.contexts.SubContext.ensure_eol",
    "مكتبة_كونتيكستس_فاصلة_سيباراتيد_كونتيكست": "sphinx_markdown_builder.contexts.CommaSeparatedContext",
    "مكتبة_كونتيكستس_فاصلة_سيباراتيد_كونتيكست_ماك": "sphinx_markdown_builder.contexts.CommaSeparatedContext.make",
    "مكتبة_كونتيكستس_فاصلة_سيباراتيد_كونتيكست_يكسيت_باراميتير": "sphinx_markdown_builder.contexts.CommaSeparatedContext.exit_parameter",
    "مكتبة_كونتيكستس_فاصلة_سيباراتيد_كونتيكست_ينتير_باراميتير": "sphinx_markdown_builder.contexts.CommaSeparatedContext.enter_parameter",
    "مكتبة_كونتيكستس_فريد_نص": "sphinx_markdown_builder.contexts.UniqueString",
    "مكتبة_كونتيكستس_فوت_نوت_كونتيكست": "sphinx_markdown_builder.contexts.FootNoteContext",
    "مكتبة_كونتيكستس_فوت_نوت_كونتيكست_ديبارت_لابيل": "sphinx_markdown_builder.contexts.FootNoteContext.depart_label",
    "مكتبة_كونتيكستس_فوت_نوت_كونتيكست_فيسيت_لابيل": "sphinx_markdown_builder.contexts.FootNoteContext.visit_label",
    "مكتبة_كونتيكستس_فوت_نوت_كونتيكست_ماك": "sphinx_markdown_builder.contexts.FootNoteContext.make",
    "مكتبة_كونتيكستس_قائمة_ماركير": "sphinx_markdown_builder.contexts.ListMarker",
    "مكتبة_كونتيكستس_قائمة_ماركير_ينك": "sphinx_markdown_builder.contexts.ListMarker.inc",
    "مكتبة_كونتيكستس_كونتيكست_ستاتوس": "sphinx_markdown_builder.contexts.ContextStatus",
    "مكتبة_كونتيكستس_ميتا_كونتيكست": "sphinx_markdown_builder.contexts.MetaContext",
    "مكتبة_كونتيكستس_ميتا_كونتيكست_ماك": "sphinx_markdown_builder.contexts.MetaContext.make",
    "مكتبة_كونتيكستس_نو_سطر_بريك_كونتيكست": "sphinx_markdown_builder.contexts.NoLineBreakContext",
    "مكتبة_كونتيكستس_نو_سطر_بريك_كونتيكست_ماك": "sphinx_markdown_builder.contexts.NoLineBreakContext.make",
    "مكتبة_كونتيكستس_هل_سباك": "sphinx_markdown_builder.contexts.is_space",
    "مكتبة_كونتيكستس_هل_كونتينت_بدء": "sphinx_markdown_builder.contexts.is_content_start",
    "مكتبة_كونتيكستس_هل_ليتير": "sphinx_markdown_builder.contexts.is_letter",
    "مكتبة_كونتيكستس_هل_يول": "sphinx_markdown_builder.contexts.is_eol",
    "مكتبة_كونتيكستس_ورابيد_كونتيكست": "sphinx_markdown_builder.contexts.WrappedContext",
    "مكتبة_كونتيكستس_ورابيد_كونتيكست_ماك": "sphinx_markdown_builder.contexts.WrappedContext.make",
    "مكتبة_كونتيكستس_يندينت_كونتيكست": "sphinx_markdown_builder.contexts.IndentContext",
    "مكتبة_كونتيكستس_يندينت_كونتيكست_ماك": "sphinx_markdown_builder.contexts.IndentContext.make",
    "مكتبة_وريتير_ماركدون_وريتير": "sphinx_markdown_builder.writer.MarkdownWriter",
    "مكتبة_وريتير_ماركدون_وريتير_ترانسلات": "sphinx_markdown_builder.writer.MarkdownWriter.translate",
    "مكتبة_يسكاب_يسكاب_ماركدون_تشارس": "sphinx_markdown_builder.escape.escape_markdown_chars",
    "مكتبة_يسكاب_يسكاب_هتمل_كوت": "sphinx_markdown_builder.escape.escape_html_quote",
}

SPHINX_MARKDOWN_BUILDER_CONSTS = {
    "مكتبة_ترانسلاتور_SKIP": "sphinx_markdown_builder.translator.SKIP",
    "مكتبة_ترانسلاتور_TYPE_تشيكينج": "sphinx_markdown_builder.translator.TYPE_CHECKING",
    "مكتبة_كونتيكستس_EOL": "sphinx_markdown_builder.contexts.EOL",
    "مكتبة_كونتيكستس_SPACE": "sphinx_markdown_builder.contexts.SPACE",
    "مكتبة_كونتيكستس_افتراضي_تارجيت": "sphinx_markdown_builder.contexts.DEFAULT_TARGET",
    "مكتبة_كونتيكستس_كونتينت_START": "sphinx_markdown_builder.contexts.CONTENT_START",
}

IMPORT_MODULES = ['sphinx_markdown_builder', 'sphinx_markdown_builder.builder', 'sphinx_markdown_builder.contexts', 'sphinx_markdown_builder.escape', 'sphinx_markdown_builder.translator', 'sphinx_markdown_builder.writer']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_markdown_builder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_MARKDOWN_BUILDER_HELP = [
    "# sphinx_markdown_builder - مكتبة sphinx_markdown_builder للغة APL",
]

_SPHINX_MARKDOWN_BUILDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_markdown_builder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_MARKDOWN_BUILDER_CONSTS:
        return SPHINX_MARKDOWN_BUILDER_CONSTS[word]
    if word in SPHINX_MARKDOWN_BUILDER_FUNCS:
        return SPHINX_MARKDOWN_BUILDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_MARKDOWN_BUILDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_MARKDOWN_BUILDER_TOKEN.sub(_sphinx_markdown_builder_replace, text)
