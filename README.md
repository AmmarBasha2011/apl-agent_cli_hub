Last updated: 2026-12-08

# مكتبة agent_cli_hub للغة APL

مكتبة cli_gateway للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cli_gateway`.

## التثبيت

```
عمار مكتبة تحميل agent_cli_hub
```

أو من داخل مشروعك:

```apl
استورد cli_gateway
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cli_gateway`، فلازم تكون متسطبة:

```
pip install agent-cli-hub
```

## الكلمات اللي بتضيفها

**81 عنصراً عربياً** (الدوال: 74، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير` | `cli_gateway.adapters.base.AbstractAdapter` | دالة |
| `كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_اوث` | `cli_gateway.adapters.base.AbstractAdapter.auth` | دالة |
| `كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_اوث_ستاتوس` | `cli_gateway.adapters.base.AbstractAdapter.auth_status` | دالة |
| `كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_جلب_وبيراتيونس` | `cli_gateway.adapters.base.AbstractAdapter.get_operations` | دالة |
| `كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_ريفريش_ستشيما` | `cli_gateway.adapters.base.AbstractAdapter.refresh_schema` | دالة |
| `كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_ضبط_وبيراتيونس` | `cli_gateway.adapters.base.AbstractAdapter.set_operations` | دالة |
| `كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_هل_ينستاليد` | `cli_gateway.adapters.base.AbstractAdapter.is_installed` | دالة |
| `كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_ينستال` | `cli_gateway.adapters.base.AbstractAdapter.install` | دالة |
| `كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_ينفوك` | `cli_gateway.adapters.base.AbstractAdapter.invoke` | دالة |
| `كلي_جاتيوي_ادابتيرس_أساس_ينفوك_نتيجة` | `cli_gateway.adapters.base.InvokeResult` | دالة |
| `كلي_جاتيوي_ادابتيرس_جينيريك_جينيريك_ادابتير` | `cli_gateway.adapters.generic.GenericAdapter` | دالة |
| `كلي_جاتيوي_ادابتيرس_جينيريك_جينيريك_ادابتير_اوث` | `cli_gateway.adapters.generic.GenericAdapter.auth` | دالة |
| `كلي_جاتيوي_ادابتيرس_جينيريك_جينيريك_ادابتير_اوث_ستاتوس` | `cli_gateway.adapters.generic.GenericAdapter.auth_status` | دالة |
| `كلي_جاتيوي_ادابتيرس_جينيريك_جينيريك_ادابتير_ريفريش_ستشيما` | `cli_gateway.adapters.generic.GenericAdapter.refresh_schema` | دالة |
| `كلي_جاتيوي_ادابتيرس_جينيريك_جينيريك_ادابتير_ينستال` | `cli_gateway.adapters.generic.GenericAdapter.install` | دالة |
| `كلي_جاتيوي_ادابتيرس_جينيريك_جينيريك_ادابتير_ينفوك` | `cli_gateway.adapters.generic.GenericAdapter.invoke` | دالة |
| `كلي_جاتيوي_ادابتيرس_جينيريك_ينفوك_ستيل` | `cli_gateway.adapters.generic.InvokeStyle` | دالة |
| `كلي_جاتيوي_ادابتيرس_دينجتالك_دينج_تالك_ادابتير` | `cli_gateway.adapters.dingtalk.DingTalkAdapter` | دالة |
| `كلي_جاتيوي_ادابتيرس_دينجتالك_دينج_تالك_ادابتير_اوث` | `cli_gateway.adapters.dingtalk.DingTalkAdapter.auth` | دالة |
| `كلي_جاتيوي_ادابتيرس_دينجتالك_دينج_تالك_ادابتير_اوث_ستاتوس` | `cli_gateway.adapters.dingtalk.DingTalkAdapter.auth_status` | دالة |
| `كلي_جاتيوي_ادابتيرس_دينجتالك_دينج_تالك_ادابتير_ريفريش_ستشيما` | `cli_gateway.adapters.dingtalk.DingTalkAdapter.refresh_schema` | دالة |
| `كلي_جاتيوي_ادابتيرس_دينجتالك_دينج_تالك_ادابتير_ينستال` | `cli_gateway.adapters.dingtalk.DingTalkAdapter.install` | دالة |
| `كلي_جاتيوي_ادابتيرس_دينجتالك_دينج_تالك_ادابتير_ينفوك` | `cli_gateway.adapters.dingtalk.DingTalkAdapter.invoke` | دالة |
| `كلي_جاتيوي_ادابتيرس_لارك_لارك_ادابتير` | `cli_gateway.adapters.lark.LarkAdapter` | دالة |
| `كلي_جاتيوي_ادابتيرس_لارك_لارك_ادابتير_اوث` | `cli_gateway.adapters.lark.LarkAdapter.auth` | دالة |
| `كلي_جاتيوي_ادابتيرس_لارك_لارك_ادابتير_اوث_ستاتوس` | `cli_gateway.adapters.lark.LarkAdapter.auth_status` | دالة |
| `كلي_جاتيوي_ادابتيرس_لارك_لارك_ادابتير_ريفريش_ستشيما` | `cli_gateway.adapters.lark.LarkAdapter.refresh_schema` | دالة |
| `كلي_جاتيوي_ادابتيرس_لارك_لارك_ادابتير_ينستال` | `cli_gateway.adapters.lark.LarkAdapter.install` | دالة |
| `كلي_جاتيوي_ادابتيرس_لارك_لارك_ادابتير_ينفوك` | `cli_gateway.adapters.lark.LarkAdapter.invoke` | دالة |
| `كلي_جاتيوي_ادابتيرس_ويكوم_وي_كوم_ادابتير` | `cli_gateway.adapters.wecom.WeComAdapter` | دالة |
| `كلي_جاتيوي_ادابتيرس_ويكوم_وي_كوم_ادابتير_اوث` | `cli_gateway.adapters.wecom.WeComAdapter.auth` | دالة |
| `كلي_جاتيوي_ادابتيرس_ويكوم_وي_كوم_ادابتير_اوث_ستاتوس` | `cli_gateway.adapters.wecom.WeComAdapter.auth_status` | دالة |
| `كلي_جاتيوي_ادابتيرس_ويكوم_وي_كوم_ادابتير_ريفريش_ستشيما` | `cli_gateway.adapters.wecom.WeComAdapter.refresh_schema` | دالة |
| `كلي_جاتيوي_ادابتيرس_ويكوم_وي_كوم_ادابتير_ينستال` | `cli_gateway.adapters.wecom.WeComAdapter.install` | دالة |
| `كلي_جاتيوي_ادابتيرس_ويكوم_وي_كوم_ادابتير_ينفوك` | `cli_gateway.adapters.wecom.WeComAdapter.invoke` | دالة |
| `كلي_جاتيوي_اوث_ماناجير_اوث_ماناجير` | `cli_gateway.auth.manager.AuthManager` | دالة |
| `كلي_جاتيوي_اوث_ماناجير_اوث_ماناجير_اوث` | `cli_gateway.auth.manager.AuthManager.auth` | دالة |
| `كلي_جاتيوي_اوث_ماناجير_اوث_ماناجير_تشيك_ستاتوس` | `cli_gateway.auth.manager.AuthManager.check_status` | دالة |
| `كلي_جاتيوي_كلي_أضف` | `cli_gateway.cli.add` | دالة |
| `كلي_جاتيوي_كلي_اوث` | `cli_gateway.cli.auth` | دالة |
| `كلي_جاتيوي_كلي_دوكتور` | `cli_gateway.cli.doctor` | دالة |
| `كلي_جاتيوي_كلي_ريفريش` | `cli_gateway.cli.refresh` | دالة |
| `كلي_جاتيوي_كلي_سيرتش` | `cli_gateway.cli.search` | دالة |
| `كلي_جاتيوي_كلي_شغّل` | `cli_gateway.cli.run` | دالة |
| `كلي_جاتيوي_كلي_فيرسيون` | `cli_gateway.cli.version` | دالة |
| `كلي_جاتيوي_كلي_قائمة_كمد` | `cli_gateway.cli.list_cmd` | دالة |
| `كلي_جاتيوي_كلي_معلومات` | `cli_gateway.cli.info` | دالة |
| `كلي_جاتيوي_كلي_ينستال` | `cli_gateway.cli.install` | دالة |
| `كلي_جاتيوي_كور_ديسباتشير_ديسباتشير` | `cli_gateway.core.dispatcher.Dispatcher` | دالة |
| `كلي_جاتيوي_كور_ديسباتشير_ديسباتشير_جلب_ادابتير` | `cli_gateway.core.dispatcher.Dispatcher.get_adapter` | دالة |
| `كلي_جاتيوي_كور_ديسباتشير_ديسباتشير_ريجيستير_ادابتير` | `cli_gateway.core.dispatcher.Dispatcher.register_adapter` | دالة |
| `كلي_جاتيوي_كور_ديسباتشير_ديسباتشير_ينفوك` | `cli_gateway.core.dispatcher.Dispatcher.invoke` | دالة |
| `كلي_جاتيوي_كور_ديسباتشير_ديسباتشير_ينفوك_وبيراتيون` | `cli_gateway.core.dispatcher.Dispatcher.invoke_operation` | دالة |
| `كلي_جاتيوي_كور_ريجيستري_جلب_ريجيستري` | `cli_gateway.core.registry.get_registry` | دالة |
| `كلي_جاتيوي_كور_ريجيستري_ريجيستري` | `cli_gateway.core.registry.Registry` | دالة |
| `كلي_جاتيوي_كور_ريجيستري_ريجيستري_أضف_وبيراتيونس` | `cli_gateway.core.registry.Registry.add_operations` | دالة |
| `كلي_جاتيوي_كور_ريجيستري_ريجيستري_جلب_بروفيدير` | `cli_gateway.core.registry.Registry.get_provider` | دالة |
| `كلي_جاتيوي_كور_ريجيستري_ريجيستري_جلب_كاتيجوريس` | `cli_gateway.core.registry.Registry.get_categories` | دالة |
| `كلي_جاتيوي_كور_ريجيستري_ريجيستري_جلب_وبيراتيون` | `cli_gateway.core.registry.Registry.get_operation` | دالة |
| `كلي_جاتيوي_كور_ريجيستري_ريجيستري_حمّل` | `cli_gateway.core.registry.Registry.load` | دالة |
| `كلي_جاتيوي_كور_ريجيستري_ريجيستري_ريجيستير_بروفيدير` | `cli_gateway.core.registry.Registry.register_provider` | دالة |
| `كلي_جاتيوي_كور_ريجيستري_ريجيستري_قائمة_وبيراتيونس` | `cli_gateway.core.registry.Registry.list_operations` | دالة |
| `كلي_جاتيوي_كور_ستشيما_يكستراكتور_اوتو_يكستراكت` | `cli_gateway.core.schema_extractor.auto_extract` | دالة |
| `كلي_جاتيوي_كور_ستشيما_يكستراكتور_ساف_ستشيما` | `cli_gateway.core.schema_extractor.save_schema` | دالة |
| `كلي_جاتيوي_كور_ستشيما_يكستراكتور_يكستراكت_فروم_ستشيما_كوماند` | `cli_gateway.core.schema_extractor.extract_from_schema_command` | دالة |
| `كلي_جاتيوي_كور_ستشيما_يكستراكتور_يكستراكت_فروم_هيلب` | `cli_gateway.core.schema_extractor.extract_from_help` | دالة |
| `كلي_جاتيوي_كور_سيرتش_سيرتش_وبيراتيونس` | `cli_gateway.core.search.search_operations` | دالة |
| `كلي_جاتيوي_موديلس_بروفيدير_بروفيدير` | `cli_gateway.models.provider.Provider` | دالة |
| `كلي_جاتيوي_موديلس_بروفيدير_بروفيدير_ستاتوس` | `cli_gateway.models.provider.ProviderStatus` | دالة |
| `كلي_جاتيوي_موديلس_وبيراتيون_وبيراتيون` | `cli_gateway.models.operation.Operation` | دالة |
| `كلي_جاتيوي_ينستالير_ماناجير_ينستالير_ماناجير` | `cli_gateway.installer.manager.InstallerManager` | دالة |
| `كلي_جاتيوي_ينستالير_ماناجير_ينستالير_ماناجير_تشيك_كل` | `cli_gateway.installer.manager.InstallerManager.check_all` | دالة |
| `كلي_جاتيوي_ينستالير_ماناجير_ينستالير_ماناجير_تشيك_ينستاليد` | `cli_gateway.installer.manager.InstallerManager.check_installed` | دالة |
| `كلي_جاتيوي_ينستالير_ماناجير_ينستالير_ماناجير_ينستال` | `cli_gateway.installer.manager.InstallerManager.install` | دالة |
| `كلي_جاتيوي_ادابتيرس_جينيريك_ينفوك_ستيل_FLAGS` | `cli_gateway.adapters.generic.InvokeStyle.FLAGS` | ثابت |
| `كلي_جاتيوي_ادابتيرس_جينيريك_ينفوك_ستيل_JSON_ARG` | `cli_gateway.adapters.generic.InvokeStyle.JSON_ARG` | ثابت |
| `كلي_جاتيوي_كور_ريجيستري_ريموت_ريجيستري_URL` | `cli_gateway.core.registry.REMOTE_REGISTRY_URL` | ثابت |
| `كلي_جاتيوي_موديلس_بروفيدير_بروفيدير_ستاتوس_NOT_ينستاليد` | `cli_gateway.models.provider.ProviderStatus.NOT_INSTALLED` | ثابت |
| `كلي_جاتيوي_موديلس_بروفيدير_بروفيدير_ستاتوس_اوثينتيكاتيد` | `cli_gateway.models.provider.ProviderStatus.AUTHENTICATED` | ثابت |
| `كلي_جاتيوي_موديلس_بروفيدير_بروفيدير_ستاتوس_ينستاليد` | `cli_gateway.models.provider.ProviderStatus.INSTALLED` | ثابت |
| `كلي_جاتيوي_ينستالير_ماناجير_افتراضي_ينستال_مهلة` | `cli_gateway.installer.manager.DEFAULT_INSTALL_TIMEOUT` | ثابت |
