Last updated: 2026-12-14

# مكتبة reactpy للغة APL

مكتبة reactpy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `reactpy`.

## التثبيت

```
عمار مكتبة تحميل reactpy
```

أو من داخل مشروعك:

```apl
استورد reactpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `reactpy`، فلازم تكون متسطبة:

```
pip install reactpy
```

## الكلمات اللي بتضيفها

**112 عنصراً عربياً** (الدوال: 106، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريكتبي_إعداد_بولين` | `reactpy.config.boolean` | دالة |
| `ريكتبي_باكيند_أنواع_باكيند_نوع` | `reactpy.backend.types.BackendType` | دالة |
| `ريكتبي_باكيند_أنواع_باكيند_نوع_إنشاء_ديفيلوبمينت_اب` | `reactpy.backend.types.BackendType.create_development_app` | دالة |
| `ريكتبي_باكيند_أنواع_باكيند_نوع_سيرف_ديفيلوبمينت_اب` | `reactpy.backend.types.BackendType.serve_development_app` | دالة |
| `ريكتبي_باكيند_أنواع_باكيند_نوع_كونفيجور` | `reactpy.backend.types.BackendType.configure` | دالة |
| `ريكتبي_باكيند_أنواع_كونيكتيون` | `reactpy.backend.types.Connection` | دالة |
| `ريكتبي_باكيند_أنواع_لوكاتيون` | `reactpy.backend.types.Location` | دالة |
| `ريكتبي_باكيند_افتراضي_إنشاء_ديفيلوبمينت_اب` | `reactpy.backend.default.create_development_app` | دالة |
| `ريكتبي_باكيند_افتراضي_خيارات` | `reactpy.backend.default.Options` | دالة |
| `ريكتبي_باكيند_افتراضي_سيرف_ديفيلوبمينت_اب` | `reactpy.backend.default.serve_development_app` | دالة |
| `ريكتبي_باكيند_افتراضي_كونفيجور` | `reactpy.backend.default.configure` | دالة |
| `ريكتبي_باكيند_تورنادو_إنشاء_ديفيلوبمينت_اب` | `reactpy.backend.tornado.create_development_app` | دالة |
| `ريكتبي_باكيند_تورنادو_سيرف_ديفيلوبمينت_اب` | `reactpy.backend.tornado.serve_development_app` | دالة |
| `ريكتبي_باكيند_تورنادو_فهرس_هاندلير` | `reactpy.backend.tornado.IndexHandler` | دالة |
| `ريكتبي_باكيند_تورنادو_فهرس_هاندلير_جلب` | `reactpy.backend.tornado.IndexHandler.get` | دالة |
| `ريكتبي_باكيند_تورنادو_فهرس_هاندلير_ينيتياليز` | `reactpy.backend.tornado.IndexHandler.initialize` | دالة |
| `ريكتبي_باكيند_تورنادو_كونفيجور` | `reactpy.backend.tornado.configure` | دالة |
| `ريكتبي_باكيند_تورنادو_موديل_تدفق_هاندلير` | `reactpy.backend.tornado.ModelStreamHandler` | دالة |
| `ريكتبي_باكيند_تورنادو_موديل_تدفق_هاندلير_افتح` | `reactpy.backend.tornado.ModelStreamHandler.open` | دالة |
| `ريكتبي_باكيند_تورنادو_موديل_تدفق_هاندلير_عند_أغلق` | `reactpy.backend.tornado.ModelStreamHandler.on_close` | دالة |
| `ريكتبي_باكيند_تورنادو_موديل_تدفق_هاندلير_عند_ميساج` | `reactpy.backend.tornado.ModelStreamHandler.on_message` | دالة |
| `ريكتبي_باكيند_تورنادو_موديل_تدفق_هاندلير_ينيتياليز` | `reactpy.backend.tornado.ModelStreamHandler.initialize` | دالة |
| `ريكتبي_باكيند_تورنادو_وس_ريكويست` | `reactpy.backend.tornado.use_request` | دالة |
| `ريكتبي_باكيند_تورنادو_وس_كونيكتيون` | `reactpy.backend.tornado.use_connection` | دالة |
| `ريكتبي_باكيند_ستارليت_إنشاء_ديفيلوبمينت_اب` | `reactpy.backend.starlette.create_development_app` | دالة |
| `ريكتبي_باكيند_ستارليت_خيارات` | `reactpy.backend.starlette.Options` | دالة |
| `ريكتبي_باكيند_ستارليت_سيرف_ديفيلوبمينت_اب` | `reactpy.backend.starlette.serve_development_app` | دالة |
| `ريكتبي_باكيند_ستارليت_كونفيجور` | `reactpy.backend.starlette.configure` | دالة |
| `ريكتبي_باكيند_ستارليت_وس_كونيكتيون` | `reactpy.backend.starlette.use_connection` | دالة |
| `ريكتبي_باكيند_ستارليت_وس_ويبسوكيت` | `reactpy.backend.starlette.use_websocket` | دالة |
| `ريكتبي_باكيند_فاستابي_إنشاء_ديفيلوبمينت_اب` | `reactpy.backend.fastapi.create_development_app` | دالة |
| `ريكتبي_باكيند_هوكس_وس_سكوب` | `reactpy.backend.hooks.use_scope` | دالة |
| `ريكتبي_باكيند_هوكس_وس_كونيكتيون` | `reactpy.backend.hooks.use_connection` | دالة |
| `ريكتبي_باكيند_هوكس_وس_لوكاتيون` | `reactpy.backend.hooks.use_location` | دالة |
| `ريكتبي_باكيند_وتيلس_جد_افيلابل_بورت` | `reactpy.backend.utils.find_available_port` | دالة |
| `ريكتبي_باكيند_وتيلس_شغّل` | `reactpy.backend.utils.run` | دالة |
| `ريكتبي_باكيند_وتيلس_كل_يمبليمينتاتيونس` | `reactpy.backend.utils.all_implementations` | دالة |
| `ريكتبي_عينة_عينة_اب` | `reactpy.sample.SampleApp` | دالة |
| `ريكتبي_كور_أنواع_حالة` | `reactpy.core.types.State` | دالة |
| `ريكتبي_كور_أنواع_فدوم_جسون` | `reactpy.core.types.VdomJson` | دالة |
| `ريكتبي_كور_أنواع_فدوم_قاموس` | `reactpy.core.types.VdomDict` | دالة |
| `ريكتبي_كور_أنواع_فدوم_قاموس_كونستروكتور` | `reactpy.core.types.VdomDictConstructor` | دالة |
| `ريكتبي_كور_أنواع_كومبونينت_نوع` | `reactpy.core.types.ComponentType` | دالة |
| `ريكتبي_كور_أنواع_كومبونينت_نوع_ريندير` | `reactpy.core.types.ComponentType.render` | دالة |
| `ريكتبي_كور_أنواع_كونتيكست` | `reactpy.core.types.Context` | دالة |
| `ريكتبي_كور_أنواع_كونتيكست_بروفيدير_نوع` | `reactpy.core.types.ContextProviderType` | دالة |
| `ريكتبي_كور_أنواع_لياوت_حدّث_ميساج` | `reactpy.core.types.LayoutUpdateMessage` | دالة |
| `ريكتبي_كور_أنواع_لياوت_نوع` | `reactpy.core.types.LayoutType` | دالة |
| `ريكتبي_كور_أنواع_لياوت_نوع_ديليفير` | `reactpy.core.types.LayoutType.deliver` | دالة |
| `ريكتبي_كور_أنواع_لياوت_نوع_ريندير` | `reactpy.core.types.LayoutType.render` | دالة |
| `ريكتبي_كور_أنواع_لياوت_يفينت_ميساج` | `reactpy.core.types.LayoutEventMessage` | دالة |
| `ريكتبي_كور_أنواع_يفينت_هاندلير_فونك` | `reactpy.core.types.EventHandlerFunc` | دالة |
| `ريكتبي_كور_أنواع_يفينت_هاندلير_نوع` | `reactpy.core.types.EventHandlerType` | دالة |
| `ريكتبي_كور_أنواع_يمبورت_ساورك_قاموس` | `reactpy.core.types.ImportSourceDict` | دالة |
| `ريكتبي_كور_سيرف_إيقاف` | `reactpy.core.serve.Stop` | دالة |
| `ريكتبي_كور_سيرف_سيرف_لياوت` | `reactpy.core.serve.serve_layout` | دالة |
| `ريكتبي_كور_فدوم_سيبارات_اتريبوتيس_اند_تشيلدرين` | `reactpy.core.vdom.separate_attributes_and_children` | دالة |
| `ريكتبي_كور_فدوم_سيبارات_اتريبوتيس_اند_يفينت_هاندليرس` | `reactpy.core.vdom.separate_attributes_and_event_handlers` | دالة |
| `ريكتبي_كور_فدوم_فاليدات_فدوم_جسون` | `reactpy.core.vdom.validate_vdom_json` | دالة |
| `ريكتبي_كور_فدوم_فدوم` | `reactpy.core.vdom.vdom` | دالة |
| `ريكتبي_كور_فدوم_كوستوم_فدوم_كونستروكتور` | `reactpy.core.vdom.custom_vdom_constructor` | دالة |
| `ريكتبي_كور_فدوم_ماك_فدوم_كونستروكتور` | `reactpy.core.vdom.make_vdom_constructor` | دالة |
| `ريكتبي_كور_فدوم_هل_فدوم` | `reactpy.core.vdom.is_vdom` | دالة |
| `ريكتبي_كور_كومبونينت_كومبونينت` | `reactpy.core.component.Component` | دالة |
| `ريكتبي_كور_كومبونينت_كومبونينت_2` | `reactpy.core.component.component` | دالة |
| `ريكتبي_كور_كومبونينت_كومبونينت_ريندير` | `reactpy.core.component.Component.render` | دالة |
| `ريكتبي_كور_لياوت_لياوت` | `reactpy.core.layout.Layout` | دالة |
| `ريكتبي_كور_لياوت_لياوت_ديليفير` | `reactpy.core.layout.Layout.deliver` | دالة |
| `ريكتبي_كور_لياوت_لياوت_ريندير` | `reactpy.core.layout.Layout.render` | دالة |
| `ريكتبي_كور_هوكس_إنشاء_كونتيكست` | `reactpy.core.hooks.create_context` | دالة |
| `ريكتبي_كور_هوكس_ستريكتلي_يكوال` | `reactpy.core.hooks.strictly_equal` | دالة |
| `ريكتبي_كور_هوكس_وس_حالة` | `reactpy.core.hooks.use_state` | دالة |
| `ريكتبي_كور_هوكس_وس_ديبوج_قيمة` | `reactpy.core.hooks.use_debug_value` | دالة |
| `ريكتبي_كور_هوكس_وس_رد_نداء` | `reactpy.core.hooks.use_callback` | دالة |
| `ريكتبي_كور_هوكس_وس_ريدوسير` | `reactpy.core.hooks.use_reducer` | دالة |
| `ريكتبي_كور_هوكس_وس_ريف` | `reactpy.core.hooks.use_ref` | دالة |
| `ريكتبي_كور_هوكس_وس_سكوب` | `reactpy.core.hooks.use_scope` | دالة |
| `ريكتبي_كور_هوكس_وس_كونتيكست` | `reactpy.core.hooks.use_context` | دالة |
| `ريكتبي_كور_هوكس_وس_كونيكتيون` | `reactpy.core.hooks.use_connection` | دالة |
| `ريكتبي_كور_هوكس_وس_لوكاتيون` | `reactpy.core.hooks.use_location` | دالة |
| `ريكتبي_كور_هوكس_وس_ميمو` | `reactpy.core.hooks.use_memo` | دالة |
| `ريكتبي_كور_هوكس_وس_يفيكت` | `reactpy.core.hooks.use_effect` | دالة |
| `ريكتبي_كور_يفينتس_إلى_يفينت_هاندلير_فونكتيون` | `reactpy.core.events.to_event_handler_function` | دالة |
| `ريكتبي_كور_يفينتس_ميرج_يفينت_هاندلير_فونكس` | `reactpy.core.events.merge_event_handler_funcs` | دالة |
| `ريكتبي_كور_يفينتس_ميرج_يفينت_هاندليرس` | `reactpy.core.events.merge_event_handlers` | دالة |
| `ريكتبي_كور_يفينتس_يفينت` | `reactpy.core.events.event` | دالة |
| `ريكتبي_كور_يفينتس_يفينت_هاندلير` | `reactpy.core.events.EventHandler` | دالة |
| `ريكتبي_وتيلس_HTML_بارس_خطأ` | `reactpy.utils.HTMLParseError` | دالة |
| `ريكتبي_وتيلس_ديل_هتمل_رأس_بودي_ترانسفورم` | `reactpy.utils.del_html_head_body_transform` | دالة |
| `ريكتبي_وتيلس_ريف` | `reactpy.utils.Ref` | دالة |
| `ريكتبي_وتيلس_ريف_ضبط_كورينت` | `reactpy.utils.Ref.set_current` | دالة |
| `ريكتبي_وتيلس_فدوم_إلى_هتمل` | `reactpy.utils.vdom_to_html` | دالة |
| `ريكتبي_وتيلس_هتمل_إلى_فدوم` | `reactpy.utils.html_to_vdom` | دالة |
| `ريكتبي_ويب_مودول_مودول_فروم_تيمبلات` | `reactpy.web.module.module_from_template` | دالة |
| `ريكتبي_ويب_مودول_مودول_فروم_ملف` | `reactpy.web.module.module_from_file` | دالة |
| `ريكتبي_ويب_مودول_مودول_فروم_نص` | `reactpy.web.module.module_from_string` | دالة |
| `ريكتبي_ويب_مودول_مودول_فروم_ورل` | `reactpy.web.module.module_from_url` | دالة |
| `ريكتبي_ويب_مودول_ويب_مودول` | `reactpy.web.module.WebModule` | دالة |
| `ريكتبي_ويب_مودول_يكسبورت` | `reactpy.web.module.export` | دالة |
| `ريكتبي_ويب_وتيلس_ريسولف_مودول_يكسبورتس_فروم_ساورك` | `reactpy.web.utils.resolve_module_exports_from_source` | دالة |
| `ريكتبي_ويب_وتيلس_ريسولف_مودول_يكسبورتس_فروم_ملف` | `reactpy.web.utils.resolve_module_exports_from_file` | دالة |
| `ريكتبي_ويب_وتيلس_ريسولف_مودول_يكسبورتس_فروم_ورل` | `reactpy.web.utils.resolve_module_exports_from_url` | دالة |
| `ريكتبي_ويب_وتيلس_مودول_اسم_سوفيكس` | `reactpy.web.utils.module_name_suffix` | دالة |
| `ريكتبي_ويدجيتس_هوتسواب` | `reactpy.widgets.hotswap` | دالة |
| `ريكتبي_ويدجيتس_وس_لينكيد_ينبوتس` | `reactpy.widgets.use_linked_inputs` | دالة |
| `ريكتبي_ويدجيتس_يماج` | `reactpy.widgets.image` | دالة |
| `ريكتبي_كور_أنواع_TYPE_تشيكينج` | `reactpy.core.types.TYPE_CHECKING` | ثابت |
| `ريكتبي_كور_لياوت_FIRST_كومبليتيد` | `reactpy.core.layout.FIRST_COMPLETED` | ثابت |
| `ريكتبي_كور_هوكس_TYPE_تشيكينج` | `reactpy.core.hooks.TYPE_CHECKING` | ثابت |
| `ريكتبي_ويب_مودول_NAME_ساورك` | `reactpy.web.module.NAME_SOURCE` | ثابت |
| `ريكتبي_ويب_مودول_URL_ساورك` | `reactpy.web.module.URL_SOURCE` | ثابت |
| `ريكتبي_ويدجيتس_TYPE_تشيكينج` | `reactpy.widgets.TYPE_CHECKING` | ثابت |
