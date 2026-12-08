"""مولّد تلقائياً — مكتبة agent_cli_hub لـ APL.

مكتبة cli_gateway للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cli_gateway، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENT_CLI_HUB_FUNCS = {
    "كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير": "cli_gateway.adapters.base.AbstractAdapter",
    "كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_اوث": "cli_gateway.adapters.base.AbstractAdapter.auth",
    "كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_اوث_ستاتوس": "cli_gateway.adapters.base.AbstractAdapter.auth_status",
    "كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_جلب_وبيراتيونس": "cli_gateway.adapters.base.AbstractAdapter.get_operations",
    "كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_ريفريش_ستشيما": "cli_gateway.adapters.base.AbstractAdapter.refresh_schema",
    "كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_ضبط_وبيراتيونس": "cli_gateway.adapters.base.AbstractAdapter.set_operations",
    "كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_هل_ينستاليد": "cli_gateway.adapters.base.AbstractAdapter.is_installed",
    "كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_ينستال": "cli_gateway.adapters.base.AbstractAdapter.install",
    "كلي_جاتيوي_ادابتيرس_أساس_مجرد_ادابتير_ينفوك": "cli_gateway.adapters.base.AbstractAdapter.invoke",
    "كلي_جاتيوي_ادابتيرس_أساس_ينفوك_نتيجة": "cli_gateway.adapters.base.InvokeResult",
    "كلي_جاتيوي_ادابتيرس_جينيريك_جينيريك_ادابتير": "cli_gateway.adapters.generic.GenericAdapter",
    "كلي_جاتيوي_ادابتيرس_جينيريك_جينيريك_ادابتير_اوث": "cli_gateway.adapters.generic.GenericAdapter.auth",
    "كلي_جاتيوي_ادابتيرس_جينيريك_جينيريك_ادابتير_اوث_ستاتوس": "cli_gateway.adapters.generic.GenericAdapter.auth_status",
    "كلي_جاتيوي_ادابتيرس_جينيريك_جينيريك_ادابتير_ريفريش_ستشيما": "cli_gateway.adapters.generic.GenericAdapter.refresh_schema",
    "كلي_جاتيوي_ادابتيرس_جينيريك_جينيريك_ادابتير_ينستال": "cli_gateway.adapters.generic.GenericAdapter.install",
    "كلي_جاتيوي_ادابتيرس_جينيريك_جينيريك_ادابتير_ينفوك": "cli_gateway.adapters.generic.GenericAdapter.invoke",
    "كلي_جاتيوي_ادابتيرس_جينيريك_ينفوك_ستيل": "cli_gateway.adapters.generic.InvokeStyle",
    "كلي_جاتيوي_ادابتيرس_دينجتالك_دينج_تالك_ادابتير": "cli_gateway.adapters.dingtalk.DingTalkAdapter",
    "كلي_جاتيوي_ادابتيرس_دينجتالك_دينج_تالك_ادابتير_اوث": "cli_gateway.adapters.dingtalk.DingTalkAdapter.auth",
    "كلي_جاتيوي_ادابتيرس_دينجتالك_دينج_تالك_ادابتير_اوث_ستاتوس": "cli_gateway.adapters.dingtalk.DingTalkAdapter.auth_status",
    "كلي_جاتيوي_ادابتيرس_دينجتالك_دينج_تالك_ادابتير_ريفريش_ستشيما": "cli_gateway.adapters.dingtalk.DingTalkAdapter.refresh_schema",
    "كلي_جاتيوي_ادابتيرس_دينجتالك_دينج_تالك_ادابتير_ينستال": "cli_gateway.adapters.dingtalk.DingTalkAdapter.install",
    "كلي_جاتيوي_ادابتيرس_دينجتالك_دينج_تالك_ادابتير_ينفوك": "cli_gateway.adapters.dingtalk.DingTalkAdapter.invoke",
    "كلي_جاتيوي_ادابتيرس_لارك_لارك_ادابتير": "cli_gateway.adapters.lark.LarkAdapter",
    "كلي_جاتيوي_ادابتيرس_لارك_لارك_ادابتير_اوث": "cli_gateway.adapters.lark.LarkAdapter.auth",
    "كلي_جاتيوي_ادابتيرس_لارك_لارك_ادابتير_اوث_ستاتوس": "cli_gateway.adapters.lark.LarkAdapter.auth_status",
    "كلي_جاتيوي_ادابتيرس_لارك_لارك_ادابتير_ريفريش_ستشيما": "cli_gateway.adapters.lark.LarkAdapter.refresh_schema",
    "كلي_جاتيوي_ادابتيرس_لارك_لارك_ادابتير_ينستال": "cli_gateway.adapters.lark.LarkAdapter.install",
    "كلي_جاتيوي_ادابتيرس_لارك_لارك_ادابتير_ينفوك": "cli_gateway.adapters.lark.LarkAdapter.invoke",
    "كلي_جاتيوي_ادابتيرس_ويكوم_وي_كوم_ادابتير": "cli_gateway.adapters.wecom.WeComAdapter",
    "كلي_جاتيوي_ادابتيرس_ويكوم_وي_كوم_ادابتير_اوث": "cli_gateway.adapters.wecom.WeComAdapter.auth",
    "كلي_جاتيوي_ادابتيرس_ويكوم_وي_كوم_ادابتير_اوث_ستاتوس": "cli_gateway.adapters.wecom.WeComAdapter.auth_status",
    "كلي_جاتيوي_ادابتيرس_ويكوم_وي_كوم_ادابتير_ريفريش_ستشيما": "cli_gateway.adapters.wecom.WeComAdapter.refresh_schema",
    "كلي_جاتيوي_ادابتيرس_ويكوم_وي_كوم_ادابتير_ينستال": "cli_gateway.adapters.wecom.WeComAdapter.install",
    "كلي_جاتيوي_ادابتيرس_ويكوم_وي_كوم_ادابتير_ينفوك": "cli_gateway.adapters.wecom.WeComAdapter.invoke",
    "كلي_جاتيوي_اوث_ماناجير_اوث_ماناجير": "cli_gateway.auth.manager.AuthManager",
    "كلي_جاتيوي_اوث_ماناجير_اوث_ماناجير_اوث": "cli_gateway.auth.manager.AuthManager.auth",
    "كلي_جاتيوي_اوث_ماناجير_اوث_ماناجير_تشيك_ستاتوس": "cli_gateway.auth.manager.AuthManager.check_status",
    "كلي_جاتيوي_كلي_أضف": "cli_gateway.cli.add",
    "كلي_جاتيوي_كلي_اوث": "cli_gateway.cli.auth",
    "كلي_جاتيوي_كلي_دوكتور": "cli_gateway.cli.doctor",
    "كلي_جاتيوي_كلي_ريفريش": "cli_gateway.cli.refresh",
    "كلي_جاتيوي_كلي_سيرتش": "cli_gateway.cli.search",
    "كلي_جاتيوي_كلي_شغّل": "cli_gateway.cli.run",
    "كلي_جاتيوي_كلي_فيرسيون": "cli_gateway.cli.version",
    "كلي_جاتيوي_كلي_قائمة_كمد": "cli_gateway.cli.list_cmd",
    "كلي_جاتيوي_كلي_معلومات": "cli_gateway.cli.info",
    "كلي_جاتيوي_كلي_ينستال": "cli_gateway.cli.install",
    "كلي_جاتيوي_كور_ديسباتشير_ديسباتشير": "cli_gateway.core.dispatcher.Dispatcher",
    "كلي_جاتيوي_كور_ديسباتشير_ديسباتشير_جلب_ادابتير": "cli_gateway.core.dispatcher.Dispatcher.get_adapter",
    "كلي_جاتيوي_كور_ديسباتشير_ديسباتشير_ريجيستير_ادابتير": "cli_gateway.core.dispatcher.Dispatcher.register_adapter",
    "كلي_جاتيوي_كور_ديسباتشير_ديسباتشير_ينفوك": "cli_gateway.core.dispatcher.Dispatcher.invoke",
    "كلي_جاتيوي_كور_ديسباتشير_ديسباتشير_ينفوك_وبيراتيون": "cli_gateway.core.dispatcher.Dispatcher.invoke_operation",
    "كلي_جاتيوي_كور_ريجيستري_جلب_ريجيستري": "cli_gateway.core.registry.get_registry",
    "كلي_جاتيوي_كور_ريجيستري_ريجيستري": "cli_gateway.core.registry.Registry",
    "كلي_جاتيوي_كور_ريجيستري_ريجيستري_أضف_وبيراتيونس": "cli_gateway.core.registry.Registry.add_operations",
    "كلي_جاتيوي_كور_ريجيستري_ريجيستري_جلب_بروفيدير": "cli_gateway.core.registry.Registry.get_provider",
    "كلي_جاتيوي_كور_ريجيستري_ريجيستري_جلب_كاتيجوريس": "cli_gateway.core.registry.Registry.get_categories",
    "كلي_جاتيوي_كور_ريجيستري_ريجيستري_جلب_وبيراتيون": "cli_gateway.core.registry.Registry.get_operation",
    "كلي_جاتيوي_كور_ريجيستري_ريجيستري_حمّل": "cli_gateway.core.registry.Registry.load",
    "كلي_جاتيوي_كور_ريجيستري_ريجيستري_ريجيستير_بروفيدير": "cli_gateway.core.registry.Registry.register_provider",
    "كلي_جاتيوي_كور_ريجيستري_ريجيستري_قائمة_وبيراتيونس": "cli_gateway.core.registry.Registry.list_operations",
    "كلي_جاتيوي_كور_ستشيما_يكستراكتور_اوتو_يكستراكت": "cli_gateway.core.schema_extractor.auto_extract",
    "كلي_جاتيوي_كور_ستشيما_يكستراكتور_ساف_ستشيما": "cli_gateway.core.schema_extractor.save_schema",
    "كلي_جاتيوي_كور_ستشيما_يكستراكتور_يكستراكت_فروم_ستشيما_كوماند": "cli_gateway.core.schema_extractor.extract_from_schema_command",
    "كلي_جاتيوي_كور_ستشيما_يكستراكتور_يكستراكت_فروم_هيلب": "cli_gateway.core.schema_extractor.extract_from_help",
    "كلي_جاتيوي_كور_سيرتش_سيرتش_وبيراتيونس": "cli_gateway.core.search.search_operations",
    "كلي_جاتيوي_موديلس_بروفيدير_بروفيدير": "cli_gateway.models.provider.Provider",
    "كلي_جاتيوي_موديلس_بروفيدير_بروفيدير_ستاتوس": "cli_gateway.models.provider.ProviderStatus",
    "كلي_جاتيوي_موديلس_وبيراتيون_وبيراتيون": "cli_gateway.models.operation.Operation",
    "كلي_جاتيوي_ينستالير_ماناجير_ينستالير_ماناجير": "cli_gateway.installer.manager.InstallerManager",
    "كلي_جاتيوي_ينستالير_ماناجير_ينستالير_ماناجير_تشيك_كل": "cli_gateway.installer.manager.InstallerManager.check_all",
    "كلي_جاتيوي_ينستالير_ماناجير_ينستالير_ماناجير_تشيك_ينستاليد": "cli_gateway.installer.manager.InstallerManager.check_installed",
    "كلي_جاتيوي_ينستالير_ماناجير_ينستالير_ماناجير_ينستال": "cli_gateway.installer.manager.InstallerManager.install",
}

AGENT_CLI_HUB_CONSTS = {
    "كلي_جاتيوي_ادابتيرس_جينيريك_ينفوك_ستيل_FLAGS": "cli_gateway.adapters.generic.InvokeStyle.FLAGS",
    "كلي_جاتيوي_ادابتيرس_جينيريك_ينفوك_ستيل_JSON_ARG": "cli_gateway.adapters.generic.InvokeStyle.JSON_ARG",
    "كلي_جاتيوي_كور_ريجيستري_ريموت_ريجيستري_URL": "cli_gateway.core.registry.REMOTE_REGISTRY_URL",
    "كلي_جاتيوي_موديلس_بروفيدير_بروفيدير_ستاتوس_NOT_ينستاليد": "cli_gateway.models.provider.ProviderStatus.NOT_INSTALLED",
    "كلي_جاتيوي_موديلس_بروفيدير_بروفيدير_ستاتوس_اوثينتيكاتيد": "cli_gateway.models.provider.ProviderStatus.AUTHENTICATED",
    "كلي_جاتيوي_موديلس_بروفيدير_بروفيدير_ستاتوس_ينستاليد": "cli_gateway.models.provider.ProviderStatus.INSTALLED",
    "كلي_جاتيوي_ينستالير_ماناجير_افتراضي_ينستال_مهلة": "cli_gateway.installer.manager.DEFAULT_INSTALL_TIMEOUT",
}

IMPORT_MODULES = ['cli_gateway', 'cli_gateway.adapters.base', 'cli_gateway.adapters.dingtalk', 'cli_gateway.adapters.generic', 'cli_gateway.adapters.lark', 'cli_gateway.adapters.wecom', 'cli_gateway.auth.manager', 'cli_gateway.cli', 'cli_gateway.core.dispatcher', 'cli_gateway.core.registry', 'cli_gateway.core.schema_extractor', 'cli_gateway.core.search', 'cli_gateway.installer.manager', 'cli_gateway.models.operation', 'cli_gateway.models.provider']
IMPORT_CHECK = r"(?<![\w.])(?:cli_gateway)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENT_CLI_HUB_HELP = [
    "# agent_cli_hub - مكتبة cli_gateway للغة APL",
]

_AGENT_CLI_HUB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agent_cli_hub_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENT_CLI_HUB_CONSTS:
        return AGENT_CLI_HUB_CONSTS[word]
    if word in AGENT_CLI_HUB_FUNCS:
        return AGENT_CLI_HUB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENT_CLI_HUB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENT_CLI_HUB_TOKEN.sub(_agent_cli_hub_replace, text)
