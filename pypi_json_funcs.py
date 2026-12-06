"""مولّد تلقائياً — مكتبة pypi_json لـ APL.

مكتبة pypi_json للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pypi_json، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPI_JSON_FUNCS = {
    "بيبي_جسون_بروجيكت_ميتاداتا": "pypi_json.ProjectMetadata",
    "بيبي_جسون_بروجيكت_ميتاداتا_جلب_ريليسيس": "pypi_json.ProjectMetadata.get_releases",
    "بيبي_جسون_بروجيكت_ميتاداتا_جلب_ريليسيس_ويث_ديجيستس": "pypi_json.ProjectMetadata.get_releases_with_digests",
    "بيبي_جسون_بروجيكت_ميتاداتا_جلب_لاتيست_فيرسيون": "pypi_json.ProjectMetadata.get_latest_version",
    "بيبي_جسون_بروجيكت_ميتاداتا_جلب_وهيل_تاج_مابينج": "pypi_json.ProjectMetadata.get_wheel_tag_mapping",
    "بيبي_جسون_بي_بيجسون": "pypi_json.PyPIJSON",
    "بيبي_جسون_بي_بيجسون_جلب_ميتاداتا": "pypi_json.PyPIJSON.get_metadata",
    "بيبي_جسون_بي_بيجسون_دونلود_ملف": "pypi_json.PyPIJSON.download_file",
    "بيبي_جسون_تيبيهينتس_بروجيكت_معلومات_قاموس": "pypi_json.typehints.ProjectInfoDict",
    "بيبي_جسون_تيبيهينتس_ديستريبوتيون_باكاج_قاموس": "pypi_json.typehints.DistributionPackageDict",
    "بيبي_جسون_تيبيهينتس_رول_معلومات_قاموس": "pypi_json.typehints.RoleInfoDict",
    "بيبي_جسون_تيبيهينتس_فولنيرابيليتي_معلومات_قاموس": "pypi_json.typehints.VulnerabilityInfoDict",
    "بيبي_جسون_تيبيهينتس_ملف_URL": "pypi_json.typehints.FileURL",
    "بيبي_جسون_تيبيهينتس_ونيرشيب_معلومات_قاموس": "pypi_json.typehints.OwnershipInfoDict",
}

PYPI_JSON_CONSTS = {
    "بيبي_جسون_TYPE_تشيكينج": "pypi_json.TYPE_CHECKING",
    "بيبي_جسون_USER_AGENT": "pypi_json.USER_AGENT",
}

IMPORT_MODULES = ['pypi_json', 'pypi_json.typehints']
IMPORT_CHECK = r"(?<![\w.])(?:pypi_json)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPI_JSON_HELP = [
    "# pypi_json - مكتبة pypi_json للغة APL",
]

_PYPI_JSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pypi_json_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPI_JSON_CONSTS:
        return PYPI_JSON_CONSTS[word]
    if word in PYPI_JSON_FUNCS:
        return PYPI_JSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPI_JSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPI_JSON_TOKEN.sub(_pypi_json_replace, text)
