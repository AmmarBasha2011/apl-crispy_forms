"""مولّد تلقائياً — مكتبة crispy_forms لـ APL.

نماذج جانغو.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crispy_forms، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRISPY_FORMS_FUNCS = {
    "كريسبي_فورمز_أساس_كيب_كونتيكست": "crispy_forms.base.KeepContext",
    "كريسبي_فورمز_بوتستراب_ابينديد_نص": "crispy_forms.bootstrap.AppendedText",
    "كريسبي_فورمز_بوتستراب_اكورديون": "crispy_forms.bootstrap.Accordion",
    "كريسبي_فورمز_بوتستراب_اكورديون_جمّع": "crispy_forms.bootstrap.AccordionGroup",
    "كريسبي_فورمز_بوتستراب_اكورديون_ريندير": "crispy_forms.bootstrap.Accordion.render",
    "كريسبي_فورمز_بوتستراب_اليرت": "crispy_forms.bootstrap.Alert",
    "كريسبي_فورمز_بوتستراب_اليرت_ريندير": "crispy_forms.bootstrap.Alert.render",
    "كريسبي_فورمز_بوتستراب_بريبينديد_ابينديد_نص": "crispy_forms.bootstrap.PrependedAppendedText",
    "كريسبي_فورمز_بوتستراب_بريبينديد_ابينديد_نص_ريندير": "crispy_forms.bootstrap.PrependedAppendedText.render",
    "كريسبي_فورمز_بوتستراب_بريبينديد_نص": "crispy_forms.bootstrap.PrependedText",
    "كريسبي_فورمز_بوتستراب_تاب": "crispy_forms.bootstrap.Tab",
    "كريسبي_فورمز_بوتستراب_تاب_ريندير": "crispy_forms.bootstrap.Tab.render",
    "كريسبي_فورمز_بوتستراب_تاب_ريندير_لينك": "crispy_forms.bootstrap.Tab.render_link",
    "كريسبي_فورمز_بوتستراب_تاب_هولدير": "crispy_forms.bootstrap.TabHolder",
    "كريسبي_فورمز_بوتستراب_تاب_هولدير_ريندير": "crispy_forms.bootstrap.TabHolder.render",
    "كريسبي_فورمز_بوتستراب_صارم_بوتون": "crispy_forms.bootstrap.StrictButton",
    "كريسبي_فورمز_بوتستراب_صارم_بوتون_ريندير": "crispy_forms.bootstrap.StrictButton.render",
    "كريسبي_فورمز_بوتستراب_فورم_اكتيونس": "crispy_forms.bootstrap.FormActions",
    "كريسبي_فورمز_بوتستراب_فورم_اكتيونس_ريندير": "crispy_forms.bootstrap.FormActions.render",
    "كريسبي_فورمز_بوتستراب_فيلد_ويث_بوتونس": "crispy_forms.bootstrap.FieldWithButtons",
    "كريسبي_فورمز_بوتستراب_فيلد_ويث_بوتونس_ريندير": "crispy_forms.bootstrap.FieldWithButtons.render",
    "كريسبي_فورمز_بوتستراب_كونتينير": "crispy_forms.bootstrap.Container",
    "كريسبي_فورمز_بوتستراب_كونتينير_هولدير": "crispy_forms.bootstrap.ContainerHolder",
    "كريسبي_فورمز_بوتستراب_كونتينير_هولدير_أول_كونتينير_ويث_يرورس": "crispy_forms.bootstrap.ContainerHolder.first_container_with_errors",
    "كريسبي_فورمز_بوتستراب_كونتينير_هولدير_افتح_تارجيت_جمّع_فور_فورم": "crispy_forms.bootstrap.ContainerHolder.open_target_group_for_form",
    "كريسبي_فورمز_بوتستراب_مودال": "crispy_forms.bootstrap.Modal",
    "كريسبي_فورمز_بوتستراب_مودال_ريندير": "crispy_forms.bootstrap.Modal.render",
    "كريسبي_فورمز_بوتستراب_ونيديتابل_فيلد": "crispy_forms.bootstrap.UneditableField",
    "كريسبي_فورمز_بوتستراب_ينلين_تشيكبوكسيس": "crispy_forms.bootstrap.InlineCheckboxes",
    "كريسبي_فورمز_بوتستراب_ينلين_تشيكبوكسيس_ريندير": "crispy_forms.bootstrap.InlineCheckboxes.render",
    "كريسبي_فورمز_بوتستراب_ينلين_راديوس": "crispy_forms.bootstrap.InlineRadios",
    "كريسبي_فورمز_بوتستراب_ينلين_راديوس_ريندير": "crispy_forms.bootstrap.InlineRadios.render",
    "كريسبي_فورمز_بوتستراب_ينلين_فيلد": "crispy_forms.bootstrap.InlineField",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_تاجس_باسيك_نود": "crispy_forms.templatetags.crispy_forms_tags.BasicNode",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_تاجس_باسيك_نود_جلب_ريسبونس_قاموس": "crispy_forms.templatetags.crispy_forms_tags.BasicNode.get_response_dict",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_تاجس_باسيك_نود_جلب_ريندير": "crispy_forms.templatetags.crispy_forms_tags.BasicNode.get_render",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_تاجس_دو_وني_فورم": "crispy_forms.templatetags.crispy_forms_tags.do_uni_form",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_تاجس_فور_لوب_سيمولاتور": "crispy_forms.templatetags.crispy_forms_tags.ForLoopSimulator",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_تاجس_فور_لوب_سيمولاتور_كرر": "crispy_forms.templatetags.crispy_forms_tags.ForLoopSimulator.iterate",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_تاجس_كريسبي_فورم_نود": "crispy_forms.templatetags.crispy_forms_tags.CrispyFormNode",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_تاجس_كريسبي_فورم_نود_ريندير": "crispy_forms.templatetags.crispy_forms_tags.CrispyFormNode.render",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلتيرس_اس_كريسبي_فورم": "crispy_forms.templatetags.crispy_forms_filters.as_crispy_form",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلتيرس_اس_كريسبي_فيلد": "crispy_forms.templatetags.crispy_forms_filters.as_crispy_field",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلتيرس_اس_كريسبي_يرورس": "crispy_forms.templatetags.crispy_forms_filters.as_crispy_errors",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلتيرس_فلاتات_صفّي": "crispy_forms.templatetags.crispy_forms_filters.flatatt_filter",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلتيرس_وبتجراوبس": "crispy_forms.templatetags.crispy_forms_filters.optgroups",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_بيرويس": "crispy_forms.templatetags.crispy_forms_field.pairwise",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_كريسبي_ادون": "crispy_forms.templatetags.crispy_forms_field.crispy_addon",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_كريسبي_فيلد": "crispy_forms.templatetags.crispy_forms_field.crispy_field",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_كريسبي_فيلد_نود": "crispy_forms.templatetags.crispy_forms_field.CrispyFieldNode",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_كريسبي_فيلد_نود_ريندير": "crispy_forms.templatetags.crispy_forms_field.CrispyFieldNode.render",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_كس_كلاس": "crispy_forms.templatetags.crispy_forms_field.css_class",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_كلاسيس": "crispy_forms.templatetags.crispy_forms_field.classes",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_يس_باسورد": "crispy_forms.templatetags.crispy_forms_field.is_password",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_يس_تشيكبوكس": "crispy_forms.templatetags.crispy_forms_field.is_checkbox",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_يس_تشيكبوكسيليكتمولتيبل": "crispy_forms.templatetags.crispy_forms_field.is_checkboxselectmultiple",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_يس_راديوسيليكت": "crispy_forms.templatetags.crispy_forms_field.is_radioselect",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_يس_سيليكت": "crispy_forms.templatetags.crispy_forms_field.is_select",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_يس_كليرابل_ملف": "crispy_forms.templatetags.crispy_forms_field.is_clearable_file",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_يس_ملف": "crispy_forms.templatetags.crispy_forms_field.is_file",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلد_يس_مولتيفالوي": "crispy_forms.templatetags.crispy_forms_field.is_multivalue",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_وتيلس_احذف_سباسيس": "crispy_forms.templatetags.crispy_forms_utils.remove_spaces",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_وتيلس_سبيسيال_سباسيليس_نود": "crispy_forms.templatetags.crispy_forms_utils.SpecialSpacelessNode",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_وتيلس_سبيسيال_سباسيليس_نود_ريندير": "crispy_forms.templatetags.crispy_forms_utils.SpecialSpacelessNode.render",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_وتيلس_سبيسيالسباسيليس": "crispy_forms.templatetags.crispy_forms_utils.specialspaceless",
    "كريسبي_فورمز_لياوت_HTML": "crispy_forms.layout.HTML",
    "كريسبي_فورمز_لياوت_HTML_ريندير": "crispy_forms.layout.HTML.render",
    "كريسبي_فورمز_لياوت_أساس_ينبوت": "crispy_forms.layout.BaseInput",
    "كريسبي_فورمز_لياوت_أساس_ينبوت_ريندير": "crispy_forms.layout.BaseInput.render",
    "كريسبي_فورمز_لياوت_بوتون": "crispy_forms.layout.Button",
    "كريسبي_فورمز_لياوت_بوتون_هولدير": "crispy_forms.layout.ButtonHolder",
    "كريسبي_فورمز_لياوت_بوتون_هولدير_ريندير": "crispy_forms.layout.ButtonHolder.render",
    "كريسبي_فورمز_لياوت_بوينتير": "crispy_forms.layout.Pointer",
    "كريسبي_فورمز_لياوت_تيمبلات_اسم_ميكسين": "crispy_forms.layout.TemplateNameMixin",
    "كريسبي_فورمز_لياوت_تيمبلات_اسم_ميكسين_جلب_تيمبلات_اسم": "crispy_forms.layout.TemplateNameMixin.get_template_name",
    "كريسبي_فورمز_لياوت_ديف": "crispy_forms.layout.Div",
    "كريسبي_فورمز_لياوت_ديف_ريندير": "crispy_forms.layout.Div.render",
    "كريسبي_فورمز_لياوت_رو": "crispy_forms.layout.Row",
    "كريسبي_فورمز_لياوت_ريسيت": "crispy_forms.layout.Reset",
    "كريسبي_فورمز_لياوت_سوبميت": "crispy_forms.layout.Submit",
    "كريسبي_فورمز_لياوت_شريحة_لياوت_شريحة": "crispy_forms.layout_slice.LayoutSlice",
    "كريسبي_فورمز_لياوت_شريحة_لياوت_شريحة_بر_طبّق": "crispy_forms.layout_slice.LayoutSlice.pre_map",
    "كريسبي_فورمز_لياوت_شريحة_لياوت_شريحة_حدّث_اتريبوتيس": "crispy_forms.layout_slice.LayoutSlice.update_attributes",
    "كريسبي_فورمز_لياوت_شريحة_لياوت_شريحة_طبّق": "crispy_forms.layout_slice.LayoutSlice.map",
    "كريسبي_فورمز_لياوت_شريحة_لياوت_شريحة_وراب": "crispy_forms.layout_slice.LayoutSlice.wrap",
    "كريسبي_فورمز_لياوت_شريحة_لياوت_شريحة_وراب_توجيثير": "crispy_forms.layout_slice.LayoutSlice.wrap_together",
    "كريسبي_فورمز_لياوت_شريحة_لياوت_شريحة_وراب_ونك": "crispy_forms.layout_slice.LayoutSlice.wrap_once",
    "كريسبي_فورمز_لياوت_شريحة_لياوت_شريحة_ورابيد_وبجيكت": "crispy_forms.layout_slice.LayoutSlice.wrapped_object",
    "كريسبي_فورمز_لياوت_فيلد": "crispy_forms.layout.Field",
    "كريسبي_فورمز_لياوت_فيلد_ريندير": "crispy_forms.layout.Field.render",
    "كريسبي_فورمز_لياوت_فيلدسيت": "crispy_forms.layout.Fieldset",
    "كريسبي_فورمز_لياوت_فيلدسيت_ريندير": "crispy_forms.layout.Fieldset.render",
    "كريسبي_فورمز_لياوت_كولومن": "crispy_forms.layout.Column",
    "كريسبي_فورمز_لياوت_لياوت": "crispy_forms.layout.Layout",
    "كريسبي_فورمز_لياوت_لياوت_ريندير": "crispy_forms.layout.Layout.render",
    "كريسبي_فورمز_لياوت_لياوت_وبجيكت": "crispy_forms.layout.LayoutObject",
    "كريسبي_فورمز_لياوت_لياوت_وبجيكت_جلب_رينديريد_فيلدس": "crispy_forms.layout.LayoutObject.get_rendered_fields",
    "كريسبي_فورمز_لياوت_لياوت_وبجيكت_جلب_فيلد_ناميس": "crispy_forms.layout.LayoutObject.get_field_names",
    "كريسبي_فورمز_لياوت_لياوت_وبجيكت_جلب_لياوت_وبجيكتس": "crispy_forms.layout.LayoutObject.get_layout_objects",
    "كريسبي_فورمز_لياوت_مولتي_فيلد": "crispy_forms.layout.MultiField",
    "كريسبي_فورمز_لياوت_مولتي_فيلد_ريندير": "crispy_forms.layout.MultiField.render",
    "كريسبي_فورمز_لياوت_مولتي_ويدجيت_فيلد": "crispy_forms.layout.MultiWidgetField",
    "كريسبي_فورمز_لياوت_هيدين": "crispy_forms.layout.Hidden",
    "كريسبي_فورمز_هيلبير_ديناميك_لياوت_هاندلير": "crispy_forms.helper.DynamicLayoutHandler",
    "كريسبي_فورمز_هيلبير_ديناميك_لياوت_هاندلير_استثناء_حسب_ويدجيت": "crispy_forms.helper.DynamicLayoutHandler.exclude_by_widget",
    "كريسبي_فورمز_هيلبير_ديناميك_لياوت_هاندلير_صفّي": "crispy_forms.helper.DynamicLayoutHandler.filter",
    "كريسبي_فورمز_هيلبير_ديناميك_لياوت_هاندلير_صفّي_حسب_ويدجيت": "crispy_forms.helper.DynamicLayoutHandler.filter_by_widget",
    "كريسبي_فورمز_هيلبير_ديناميك_لياوت_هاندلير_كل": "crispy_forms.helper.DynamicLayoutHandler.all",
    "كريسبي_فورمز_هيلبير_فورم_هيلبير": "crispy_forms.helper.FormHelper",
    "كريسبي_فورمز_هيلبير_فورم_هيلبير_أضف_لياوت": "crispy_forms.helper.FormHelper.add_layout",
    "كريسبي_فورمز_هيلبير_فورم_هيلبير_أضف_ينبوت": "crispy_forms.helper.FormHelper.add_input",
    "كريسبي_فورمز_هيلبير_فورم_هيلبير_بويلد_افتراضي_لياوت": "crispy_forms.helper.FormHelper.build_default_layout",
    "كريسبي_فورمز_هيلبير_فورم_هيلبير_جلب_اتريبوتيس": "crispy_forms.helper.FormHelper.get_attributes",
    "كريسبي_فورمز_هيلبير_فورم_هيلبير_ريندير_لياوت": "crispy_forms.helper.FormHelper.render_layout",
    "كريسبي_فورمز_وتيلس_جلب_تيمبلات_باك": "crispy_forms.utils.get_template_pack",
    "كريسبي_فورمز_وتيلس_ريندير_فيلد": "crispy_forms.utils.render_field",
    "كريسبي_فورمز_وتيلس_ريندير_كريسبي_فورم": "crispy_forms.utils.render_crispy_form",
    "كريسبي_فورمز_وتيلس_فلاتات": "crispy_forms.utils.flatatt",
    "كريسبي_فورمز_وتيلس_قائمة_تقاطع": "crispy_forms.utils.list_intersection",
    "كريسبي_فورمز_وتيلس_قائمة_فرق": "crispy_forms.utils.list_difference",
    "كريسبي_فورمز_يكسيبتيونس_ديناميك_خطأ": "crispy_forms.exceptions.DynamicError",
    "كريسبي_فورمز_يكسيبتيونس_فورم_هيلبيرس_استثناء": "crispy_forms.exceptions.FormHelpersException",
    "كريسبي_فورمز_يكسيبتيونس_كريسبي_خطأ": "crispy_forms.exceptions.CrispyError",
}

CRISPY_FORMS_CONSTS = {
    "كريسبي_فورمز_بوتستراب_تيمبلات_PACK": "crispy_forms.bootstrap.TEMPLATE_PACK",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_تاجس_تيمبلات_PACK": "crispy_forms.templatetags.crispy_forms_tags.TEMPLATE_PACK",
    "كريسبي_فورمز_تيمبلاتيتاجس_كريسبي_فورمس_فيلتيرس_تيمبلات_PACK": "crispy_forms.templatetags.crispy_forms_filters.TEMPLATE_PACK",
    "كريسبي_فورمز_لياوت_تيمبلات_PACK": "crispy_forms.layout.TEMPLATE_PACK",
    "كريسبي_فورمز_هيلبير_تيمبلات_PACK": "crispy_forms.helper.TEMPLATE_PACK",
    "كريسبي_فورمز_وتيلس_تيمبلات_PACK": "crispy_forms.utils.TEMPLATE_PACK",
}

IMPORT_MODULES = ['crispy_forms', 'crispy_forms.base', 'crispy_forms.bootstrap', 'crispy_forms.exceptions', 'crispy_forms.helper', 'crispy_forms.layout', 'crispy_forms.layout_slice', 'crispy_forms.templatetags.crispy_forms_field', 'crispy_forms.templatetags.crispy_forms_filters', 'crispy_forms.templatetags.crispy_forms_tags', 'crispy_forms.templatetags.crispy_forms_utils', 'crispy_forms.utils']
IMPORT_CHECK = r"(?<![\w.])(?:crispy_forms)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRISPY_FORMS_HELP = [
    "# crispy_forms - نماذج جانغو",
]

_CRISPY_FORMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _crispy_forms_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRISPY_FORMS_CONSTS:
        return CRISPY_FORMS_CONSTS[word]
    if word in CRISPY_FORMS_FUNCS:
        return CRISPY_FORMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRISPY_FORMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRISPY_FORMS_TOKEN.sub(_crispy_forms_replace, text)
