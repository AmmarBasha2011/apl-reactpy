"""مولّد تلقائياً — مكتبة reactpy لـ APL.

مكتبة reactpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية reactpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REACTPY_FUNCS = {
    "ريكتبي_إعداد_بولين": "reactpy.config.boolean",
    "ريكتبي_باكيند_أنواع_باكيند_نوع": "reactpy.backend.types.BackendType",
    "ريكتبي_باكيند_أنواع_باكيند_نوع_إنشاء_ديفيلوبمينت_اب": "reactpy.backend.types.BackendType.create_development_app",
    "ريكتبي_باكيند_أنواع_باكيند_نوع_سيرف_ديفيلوبمينت_اب": "reactpy.backend.types.BackendType.serve_development_app",
    "ريكتبي_باكيند_أنواع_باكيند_نوع_كونفيجور": "reactpy.backend.types.BackendType.configure",
    "ريكتبي_باكيند_أنواع_كونيكتيون": "reactpy.backend.types.Connection",
    "ريكتبي_باكيند_أنواع_لوكاتيون": "reactpy.backend.types.Location",
    "ريكتبي_باكيند_افتراضي_إنشاء_ديفيلوبمينت_اب": "reactpy.backend.default.create_development_app",
    "ريكتبي_باكيند_افتراضي_خيارات": "reactpy.backend.default.Options",
    "ريكتبي_باكيند_افتراضي_سيرف_ديفيلوبمينت_اب": "reactpy.backend.default.serve_development_app",
    "ريكتبي_باكيند_افتراضي_كونفيجور": "reactpy.backend.default.configure",
    "ريكتبي_باكيند_تورنادو_إنشاء_ديفيلوبمينت_اب": "reactpy.backend.tornado.create_development_app",
    "ريكتبي_باكيند_تورنادو_سيرف_ديفيلوبمينت_اب": "reactpy.backend.tornado.serve_development_app",
    "ريكتبي_باكيند_تورنادو_فهرس_هاندلير": "reactpy.backend.tornado.IndexHandler",
    "ريكتبي_باكيند_تورنادو_فهرس_هاندلير_جلب": "reactpy.backend.tornado.IndexHandler.get",
    "ريكتبي_باكيند_تورنادو_فهرس_هاندلير_ينيتياليز": "reactpy.backend.tornado.IndexHandler.initialize",
    "ريكتبي_باكيند_تورنادو_كونفيجور": "reactpy.backend.tornado.configure",
    "ريكتبي_باكيند_تورنادو_موديل_تدفق_هاندلير": "reactpy.backend.tornado.ModelStreamHandler",
    "ريكتبي_باكيند_تورنادو_موديل_تدفق_هاندلير_افتح": "reactpy.backend.tornado.ModelStreamHandler.open",
    "ريكتبي_باكيند_تورنادو_موديل_تدفق_هاندلير_عند_أغلق": "reactpy.backend.tornado.ModelStreamHandler.on_close",
    "ريكتبي_باكيند_تورنادو_موديل_تدفق_هاندلير_عند_ميساج": "reactpy.backend.tornado.ModelStreamHandler.on_message",
    "ريكتبي_باكيند_تورنادو_موديل_تدفق_هاندلير_ينيتياليز": "reactpy.backend.tornado.ModelStreamHandler.initialize",
    "ريكتبي_باكيند_تورنادو_وس_ريكويست": "reactpy.backend.tornado.use_request",
    "ريكتبي_باكيند_تورنادو_وس_كونيكتيون": "reactpy.backend.tornado.use_connection",
    "ريكتبي_باكيند_ستارليت_إنشاء_ديفيلوبمينت_اب": "reactpy.backend.starlette.create_development_app",
    "ريكتبي_باكيند_ستارليت_خيارات": "reactpy.backend.starlette.Options",
    "ريكتبي_باكيند_ستارليت_سيرف_ديفيلوبمينت_اب": "reactpy.backend.starlette.serve_development_app",
    "ريكتبي_باكيند_ستارليت_كونفيجور": "reactpy.backend.starlette.configure",
    "ريكتبي_باكيند_ستارليت_وس_كونيكتيون": "reactpy.backend.starlette.use_connection",
    "ريكتبي_باكيند_ستارليت_وس_ويبسوكيت": "reactpy.backend.starlette.use_websocket",
    "ريكتبي_باكيند_فاستابي_إنشاء_ديفيلوبمينت_اب": "reactpy.backend.fastapi.create_development_app",
    "ريكتبي_باكيند_هوكس_وس_سكوب": "reactpy.backend.hooks.use_scope",
    "ريكتبي_باكيند_هوكس_وس_كونيكتيون": "reactpy.backend.hooks.use_connection",
    "ريكتبي_باكيند_هوكس_وس_لوكاتيون": "reactpy.backend.hooks.use_location",
    "ريكتبي_باكيند_وتيلس_جد_افيلابل_بورت": "reactpy.backend.utils.find_available_port",
    "ريكتبي_باكيند_وتيلس_شغّل": "reactpy.backend.utils.run",
    "ريكتبي_باكيند_وتيلس_كل_يمبليمينتاتيونس": "reactpy.backend.utils.all_implementations",
    "ريكتبي_عينة_عينة_اب": "reactpy.sample.SampleApp",
    "ريكتبي_كور_أنواع_حالة": "reactpy.core.types.State",
    "ريكتبي_كور_أنواع_فدوم_جسون": "reactpy.core.types.VdomJson",
    "ريكتبي_كور_أنواع_فدوم_قاموس": "reactpy.core.types.VdomDict",
    "ريكتبي_كور_أنواع_فدوم_قاموس_كونستروكتور": "reactpy.core.types.VdomDictConstructor",
    "ريكتبي_كور_أنواع_كومبونينت_نوع": "reactpy.core.types.ComponentType",
    "ريكتبي_كور_أنواع_كومبونينت_نوع_ريندير": "reactpy.core.types.ComponentType.render",
    "ريكتبي_كور_أنواع_كونتيكست": "reactpy.core.types.Context",
    "ريكتبي_كور_أنواع_كونتيكست_بروفيدير_نوع": "reactpy.core.types.ContextProviderType",
    "ريكتبي_كور_أنواع_لياوت_حدّث_ميساج": "reactpy.core.types.LayoutUpdateMessage",
    "ريكتبي_كور_أنواع_لياوت_نوع": "reactpy.core.types.LayoutType",
    "ريكتبي_كور_أنواع_لياوت_نوع_ديليفير": "reactpy.core.types.LayoutType.deliver",
    "ريكتبي_كور_أنواع_لياوت_نوع_ريندير": "reactpy.core.types.LayoutType.render",
    "ريكتبي_كور_أنواع_لياوت_يفينت_ميساج": "reactpy.core.types.LayoutEventMessage",
    "ريكتبي_كور_أنواع_يفينت_هاندلير_فونك": "reactpy.core.types.EventHandlerFunc",
    "ريكتبي_كور_أنواع_يفينت_هاندلير_نوع": "reactpy.core.types.EventHandlerType",
    "ريكتبي_كور_أنواع_يمبورت_ساورك_قاموس": "reactpy.core.types.ImportSourceDict",
    "ريكتبي_كور_سيرف_إيقاف": "reactpy.core.serve.Stop",
    "ريكتبي_كور_سيرف_سيرف_لياوت": "reactpy.core.serve.serve_layout",
    "ريكتبي_كور_فدوم_سيبارات_اتريبوتيس_اند_تشيلدرين": "reactpy.core.vdom.separate_attributes_and_children",
    "ريكتبي_كور_فدوم_سيبارات_اتريبوتيس_اند_يفينت_هاندليرس": "reactpy.core.vdom.separate_attributes_and_event_handlers",
    "ريكتبي_كور_فدوم_فاليدات_فدوم_جسون": "reactpy.core.vdom.validate_vdom_json",
    "ريكتبي_كور_فدوم_فدوم": "reactpy.core.vdom.vdom",
    "ريكتبي_كور_فدوم_كوستوم_فدوم_كونستروكتور": "reactpy.core.vdom.custom_vdom_constructor",
    "ريكتبي_كور_فدوم_ماك_فدوم_كونستروكتور": "reactpy.core.vdom.make_vdom_constructor",
    "ريكتبي_كور_فدوم_هل_فدوم": "reactpy.core.vdom.is_vdom",
    "ريكتبي_كور_كومبونينت_كومبونينت": "reactpy.core.component.Component",
    "ريكتبي_كور_كومبونينت_كومبونينت_2": "reactpy.core.component.component",
    "ريكتبي_كور_كومبونينت_كومبونينت_ريندير": "reactpy.core.component.Component.render",
    "ريكتبي_كور_لياوت_لياوت": "reactpy.core.layout.Layout",
    "ريكتبي_كور_لياوت_لياوت_ديليفير": "reactpy.core.layout.Layout.deliver",
    "ريكتبي_كور_لياوت_لياوت_ريندير": "reactpy.core.layout.Layout.render",
    "ريكتبي_كور_هوكس_إنشاء_كونتيكست": "reactpy.core.hooks.create_context",
    "ريكتبي_كور_هوكس_ستريكتلي_يكوال": "reactpy.core.hooks.strictly_equal",
    "ريكتبي_كور_هوكس_وس_حالة": "reactpy.core.hooks.use_state",
    "ريكتبي_كور_هوكس_وس_ديبوج_قيمة": "reactpy.core.hooks.use_debug_value",
    "ريكتبي_كور_هوكس_وس_رد_نداء": "reactpy.core.hooks.use_callback",
    "ريكتبي_كور_هوكس_وس_ريدوسير": "reactpy.core.hooks.use_reducer",
    "ريكتبي_كور_هوكس_وس_ريف": "reactpy.core.hooks.use_ref",
    "ريكتبي_كور_هوكس_وس_سكوب": "reactpy.core.hooks.use_scope",
    "ريكتبي_كور_هوكس_وس_كونتيكست": "reactpy.core.hooks.use_context",
    "ريكتبي_كور_هوكس_وس_كونيكتيون": "reactpy.core.hooks.use_connection",
    "ريكتبي_كور_هوكس_وس_لوكاتيون": "reactpy.core.hooks.use_location",
    "ريكتبي_كور_هوكس_وس_ميمو": "reactpy.core.hooks.use_memo",
    "ريكتبي_كور_هوكس_وس_يفيكت": "reactpy.core.hooks.use_effect",
    "ريكتبي_كور_يفينتس_إلى_يفينت_هاندلير_فونكتيون": "reactpy.core.events.to_event_handler_function",
    "ريكتبي_كور_يفينتس_ميرج_يفينت_هاندلير_فونكس": "reactpy.core.events.merge_event_handler_funcs",
    "ريكتبي_كور_يفينتس_ميرج_يفينت_هاندليرس": "reactpy.core.events.merge_event_handlers",
    "ريكتبي_كور_يفينتس_يفينت": "reactpy.core.events.event",
    "ريكتبي_كور_يفينتس_يفينت_هاندلير": "reactpy.core.events.EventHandler",
    "ريكتبي_وتيلس_HTML_بارس_خطأ": "reactpy.utils.HTMLParseError",
    "ريكتبي_وتيلس_ديل_هتمل_رأس_بودي_ترانسفورم": "reactpy.utils.del_html_head_body_transform",
    "ريكتبي_وتيلس_ريف": "reactpy.utils.Ref",
    "ريكتبي_وتيلس_ريف_ضبط_كورينت": "reactpy.utils.Ref.set_current",
    "ريكتبي_وتيلس_فدوم_إلى_هتمل": "reactpy.utils.vdom_to_html",
    "ريكتبي_وتيلس_هتمل_إلى_فدوم": "reactpy.utils.html_to_vdom",
    "ريكتبي_ويب_مودول_مودول_فروم_تيمبلات": "reactpy.web.module.module_from_template",
    "ريكتبي_ويب_مودول_مودول_فروم_ملف": "reactpy.web.module.module_from_file",
    "ريكتبي_ويب_مودول_مودول_فروم_نص": "reactpy.web.module.module_from_string",
    "ريكتبي_ويب_مودول_مودول_فروم_ورل": "reactpy.web.module.module_from_url",
    "ريكتبي_ويب_مودول_ويب_مودول": "reactpy.web.module.WebModule",
    "ريكتبي_ويب_مودول_يكسبورت": "reactpy.web.module.export",
    "ريكتبي_ويب_وتيلس_ريسولف_مودول_يكسبورتس_فروم_ساورك": "reactpy.web.utils.resolve_module_exports_from_source",
    "ريكتبي_ويب_وتيلس_ريسولف_مودول_يكسبورتس_فروم_ملف": "reactpy.web.utils.resolve_module_exports_from_file",
    "ريكتبي_ويب_وتيلس_ريسولف_مودول_يكسبورتس_فروم_ورل": "reactpy.web.utils.resolve_module_exports_from_url",
    "ريكتبي_ويب_وتيلس_مودول_اسم_سوفيكس": "reactpy.web.utils.module_name_suffix",
    "ريكتبي_ويدجيتس_هوتسواب": "reactpy.widgets.hotswap",
    "ريكتبي_ويدجيتس_وس_لينكيد_ينبوتس": "reactpy.widgets.use_linked_inputs",
    "ريكتبي_ويدجيتس_يماج": "reactpy.widgets.image",
}

REACTPY_CONSTS = {
    "ريكتبي_كور_أنواع_TYPE_تشيكينج": "reactpy.core.types.TYPE_CHECKING",
    "ريكتبي_كور_لياوت_FIRST_كومبليتيد": "reactpy.core.layout.FIRST_COMPLETED",
    "ريكتبي_كور_هوكس_TYPE_تشيكينج": "reactpy.core.hooks.TYPE_CHECKING",
    "ريكتبي_ويب_مودول_NAME_ساورك": "reactpy.web.module.NAME_SOURCE",
    "ريكتبي_ويب_مودول_URL_ساورك": "reactpy.web.module.URL_SOURCE",
    "ريكتبي_ويدجيتس_TYPE_تشيكينج": "reactpy.widgets.TYPE_CHECKING",
}

IMPORT_MODULES = ['reactpy', 'reactpy.backend.default', 'reactpy.backend.fastapi', 'reactpy.backend.hooks', 'reactpy.backend.starlette', 'reactpy.backend.tornado', 'reactpy.backend.types', 'reactpy.backend.utils', 'reactpy.config', 'reactpy.core.component', 'reactpy.core.events', 'reactpy.core.hooks', 'reactpy.core.layout', 'reactpy.core.serve', 'reactpy.core.types', 'reactpy.core.vdom', 'reactpy.sample', 'reactpy.utils', 'reactpy.web.module', 'reactpy.web.utils', 'reactpy.widgets']
IMPORT_CHECK = r"(?<![\w.])(?:reactpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REACTPY_HELP = [
    "# reactpy - مكتبة reactpy للغة APL",
]

_REACTPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _reactpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REACTPY_CONSTS:
        return REACTPY_CONSTS[word]
    if word in REACTPY_FUNCS:
        return REACTPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REACTPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REACTPY_TOKEN.sub(_reactpy_replace, text)
