"""مولّد تلقائياً — مكتبة aliyunsdkmoguan_sdk لـ APL.

مكتبة aliyunsdkmoguan_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aliyunsdkmoguan_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALIYUNSDKMOGUAN_SDK_FUNCS = {
    "مكتبة_ريكويست_ف_20210415_ريجيستير_ديفيك_ريكويست_ريجيستير_ديفيك_ريكويست": "aliyunsdkmoguan_sdk.request.v20210415.RegisterDeviceRequest.RegisterDeviceRequest",
    "مكتبة_ريكويست_ف_20210415_ريجيستير_ديفيك_ريكويست_ريجيستير_ديفيك_ريكويست_جلب_اب_مفتاح": "aliyunsdkmoguan_sdk.request.v20210415.RegisterDeviceRequest.RegisterDeviceRequest.get_AppKey",
    "مكتبة_ريكويست_ف_20210415_ريجيستير_ديفيك_ريكويست_ريجيستير_ديفيك_ريكويست_جلب_ديفيك_يد": "aliyunsdkmoguan_sdk.request.v20210415.RegisterDeviceRequest.RegisterDeviceRequest.get_DeviceId",
    "مكتبة_ريكويست_ف_20210415_ريجيستير_ديفيك_ريكويست_ريجيستير_ديفيك_ريكويست_جلب_سدك_كود": "aliyunsdkmoguan_sdk.request.v20210415.RegisterDeviceRequest.RegisterDeviceRequest.get_SdkCode",
    "مكتبة_ريكويست_ف_20210415_ريجيستير_ديفيك_ريكويست_ريجيستير_ديفيك_ريكويست_جلب_مدّد": "aliyunsdkmoguan_sdk.request.v20210415.RegisterDeviceRequest.RegisterDeviceRequest.get_Extend",
    "مكتبة_ريكويست_ف_20210415_ريجيستير_ديفيك_ريكويست_ريجيستير_ديفيك_ريكويست_جلب_وسير_ديفيك_يد": "aliyunsdkmoguan_sdk.request.v20210415.RegisterDeviceRequest.RegisterDeviceRequest.get_UserDeviceId",
    "مكتبة_ريكويست_ف_20210415_ريجيستير_ديفيك_ريكويست_ريجيستير_ديفيك_ريكويست_ضبط_اب_مفتاح": "aliyunsdkmoguan_sdk.request.v20210415.RegisterDeviceRequest.RegisterDeviceRequest.set_AppKey",
    "مكتبة_ريكويست_ف_20210415_ريجيستير_ديفيك_ريكويست_ريجيستير_ديفيك_ريكويست_ضبط_ديفيك_يد": "aliyunsdkmoguan_sdk.request.v20210415.RegisterDeviceRequest.RegisterDeviceRequest.set_DeviceId",
    "مكتبة_ريكويست_ف_20210415_ريجيستير_ديفيك_ريكويست_ريجيستير_ديفيك_ريكويست_ضبط_سدك_كود": "aliyunsdkmoguan_sdk.request.v20210415.RegisterDeviceRequest.RegisterDeviceRequest.set_SdkCode",
    "مكتبة_ريكويست_ف_20210415_ريجيستير_ديفيك_ريكويست_ريجيستير_ديفيك_ريكويست_ضبط_مدّد": "aliyunsdkmoguan_sdk.request.v20210415.RegisterDeviceRequest.RegisterDeviceRequest.set_Extend",
    "مكتبة_ريكويست_ف_20210415_ريجيستير_ديفيك_ريكويست_ريجيستير_ديفيك_ريكويست_ضبط_وسير_ديفيك_يد": "aliyunsdkmoguan_sdk.request.v20210415.RegisterDeviceRequest.RegisterDeviceRequest.set_UserDeviceId",
    "مكتبة_يندبوينت_يندبوينت_بيانات": "aliyunsdkmoguan_sdk.endpoint.EndpointData",
    "مكتبة_يندبوينت_يندبوينت_بيانات_جلب_يندبوينت_ريجيونال": "aliyunsdkmoguan_sdk.endpoint.EndpointData.getEndpointRegional",
    "مكتبة_يندبوينت_يندبوينت_بيانات_جلب_يندبوينت_طبّق": "aliyunsdkmoguan_sdk.endpoint.EndpointData.getEndpointMap",
}

ALIYUNSDKMOGUAN_SDK_CONSTS = {
}

IMPORT_MODULES = ['aliyunsdkmoguan_sdk', 'aliyunsdkmoguan_sdk.endpoint', 'aliyunsdkmoguan_sdk.request.v20210415.RegisterDeviceRequest']
IMPORT_CHECK = r"(?<![\w.])(?:aliyunsdkmoguan_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALIYUNSDKMOGUAN_SDK_HELP = [
    "# aliyunsdkmoguan_sdk - مكتبة aliyunsdkmoguan_sdk للغة APL",
]

_ALIYUNSDKMOGUAN_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aliyunsdkmoguan_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALIYUNSDKMOGUAN_SDK_CONSTS:
        return ALIYUNSDKMOGUAN_SDK_CONSTS[word]
    if word in ALIYUNSDKMOGUAN_SDK_FUNCS:
        return ALIYUNSDKMOGUAN_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALIYUNSDKMOGUAN_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALIYUNSDKMOGUAN_SDK_TOKEN.sub(_aliyunsdkmoguan_sdk_replace, text)
