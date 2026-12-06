"""مولّد تلقائياً — مكتبة vcstool لـ APL.

مكتبة vcstool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vcstool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VCSTOOL_FUNCS = {
    "فكستول_ستريمس_ضبط_ستريمس": "vcstool.streams.set_streams",
    "فكستول_كراولير_جد_ريبوسيتوريس": "vcstool.crawler.find_repositories",
    "فكستول_كراولير_جلب_فكس_كلينت": "vcstool.crawler.get_vcs_client",
    "فكستول_كلينتس_اضمم_اضمم_كلينت": "vcstool.clients.zip.ZipClient",
    "فكستول_كلينتس_اضمم_اضمم_كلينت_فاليدات": "vcstool.clients.zip.ZipClient.validate",
    "فكستول_كلينتس_اضمم_اضمم_كلينت_هل_ريبوسيتوري": "vcstool.clients.zip.ZipClient.is_repository",
    "فكستول_كلينتس_اضمم_اضمم_كلينت_يمبورت": "vcstool.clients.zip.ZipClient.import_",
    "فكستول_كلينتس_بزر_بزر_كلينت": "vcstool.clients.bzr.BzrClient",
    "فكستول_كلينتس_بزر_بزر_كلينت_برانتش": "vcstool.clients.bzr.BzrClient.branch",
    "فكستول_كلينتس_بزر_بزر_كلينت_بوش": "vcstool.clients.bzr.BzrClient.push",
    "فكستول_كلينتس_بزر_بزر_كلينت_بول": "vcstool.clients.bzr.BzrClient.pull",
    "فكستول_كلينتس_بزر_بزر_كلينت_ديف": "vcstool.clients.bzr.BzrClient.diff",
    "فكستول_كلينتس_بزر_بزر_كلينت_ريموتيس": "vcstool.clients.bzr.BzrClient.remotes",
    "فكستول_كلينتس_بزر_بزر_كلينت_ستاتوس": "vcstool.clients.bzr.BzrClient.status",
    "فكستول_كلينتس_بزر_بزر_كلينت_سجل": "vcstool.clients.bzr.BzrClient.log",
    "فكستول_كلينتس_بزر_بزر_كلينت_كوستوم": "vcstool.clients.bzr.BzrClient.custom",
    "فكستول_كلينتس_بزر_بزر_كلينت_هل_ريبوسيتوري": "vcstool.clients.bzr.BzrClient.is_repository",
    "فكستول_كلينتس_بزر_بزر_كلينت_يمبورت": "vcstool.clients.bzr.BzrClient.import_",
    "فكستول_كلينتس_تار_تار_كلينت": "vcstool.clients.tar.TarClient",
    "فكستول_كلينتس_تار_تار_كلينت_فاليدات": "vcstool.clients.tar.TarClient.validate",
    "فكستول_كلينتس_تار_تار_كلينت_هل_ريبوسيتوري": "vcstool.clients.tar.TarClient.is_repository",
    "فكستول_كلينتس_تار_تار_كلينت_يمبورت": "vcstool.clients.tar.TarClient.import_",
    "فكستول_كلينتس_جيت_جيت_كلينت": "vcstool.clients.git.GitClient",
    "فكستول_كلينتس_جيت_جيت_كلينت_برانتش": "vcstool.clients.git.GitClient.branch",
    "فكستول_كلينتس_جيت_جيت_كلينت_بوش": "vcstool.clients.git.GitClient.push",
    "فكستول_كلينتس_جيت_جيت_كلينت_بول": "vcstool.clients.git.GitClient.pull",
    "فكستول_كلينتس_جيت_جيت_كلينت_جلب_جيت_فيرسيون": "vcstool.clients.git.GitClient.get_git_version",
    "فكستول_كلينتس_جيت_جيت_كلينت_ديف": "vcstool.clients.git.GitClient.diff",
    "فكستول_كلينتس_جيت_جيت_كلينت_ريموتيس": "vcstool.clients.git.GitClient.remotes",
    "فكستول_كلينتس_جيت_جيت_كلينت_ستاتوس": "vcstool.clients.git.GitClient.status",
    "فكستول_كلينتس_جيت_جيت_كلينت_سجل": "vcstool.clients.git.GitClient.log",
    "فكستول_كلينتس_جيت_جيت_كلينت_فاليدات": "vcstool.clients.git.GitClient.validate",
    "فكستول_كلينتس_جيت_جيت_كلينت_كوستوم": "vcstool.clients.git.GitClient.custom",
    "فكستول_كلينتس_جيت_جيت_كلينت_هل_ريبوسيتوري": "vcstool.clients.git.GitClient.is_repository",
    "فكستول_كلينتس_جيت_جيت_كلينت_يكسبورت": "vcstool.clients.git.GitClient.export",
    "فكستول_كلينتس_جيت_جيت_كلينت_يمبورت": "vcstool.clients.git.GitClient.import_",
    "فكستول_كلينتس_سفن_سفن_كلينت": "vcstool.clients.svn.SvnClient",
    "فكستول_كلينتس_سفن_سفن_كلينت_برانتش": "vcstool.clients.svn.SvnClient.branch",
    "فكستول_كلينتس_سفن_سفن_كلينت_بوش": "vcstool.clients.svn.SvnClient.push",
    "فكستول_كلينتس_سفن_سفن_كلينت_بول": "vcstool.clients.svn.SvnClient.pull",
    "فكستول_كلينتس_سفن_سفن_كلينت_ديف": "vcstool.clients.svn.SvnClient.diff",
    "فكستول_كلينتس_سفن_سفن_كلينت_ريموتيس": "vcstool.clients.svn.SvnClient.remotes",
    "فكستول_كلينتس_سفن_سفن_كلينت_ستاتوس": "vcstool.clients.svn.SvnClient.status",
    "فكستول_كلينتس_سفن_سفن_كلينت_سجل": "vcstool.clients.svn.SvnClient.log",
    "فكستول_كلينتس_سفن_سفن_كلينت_فاليدات": "vcstool.clients.svn.SvnClient.validate",
    "فكستول_كلينتس_سفن_سفن_كلينت_كوستوم": "vcstool.clients.svn.SvnClient.custom",
    "فكستول_كلينتس_سفن_سفن_كلينت_هل_ريبوسيتوري": "vcstool.clients.svn.SvnClient.is_repository",
    "فكستول_كلينتس_سفن_سفن_كلينت_يكسبورت": "vcstool.clients.svn.SvnClient.export",
    "فكستول_كلينتس_سفن_سفن_كلينت_يمبورت": "vcstool.clients.svn.SvnClient.import_",
    "فكستول_كلينتس_فكس_أساس_تيست_ورل": "vcstool.clients.vcs_base.test_url",
    "فكستول_كلينتس_فكس_أساس_حمّل_ورل": "vcstool.clients.vcs_base.load_url",
    "فكستول_كلينتس_فكس_أساس_شغّل_كوماند": "vcstool.clients.vcs_base.run_command",
    "فكستول_كلينتس_فكس_أساس_فكس_كلينت_أساس": "vcstool.clients.vcs_base.VcsClientBase",
    "فكستول_كلينتس_لاشيء_لاشيء_كلينت": "vcstool.clients.none.NoneClient",
    "فكستول_كلينتس_هج_هج_كلينت": "vcstool.clients.hg.HgClient",
    "فكستول_كلينتس_هج_هج_كلينت_برانتش": "vcstool.clients.hg.HgClient.branch",
    "فكستول_كلينتس_هج_هج_كلينت_بوش": "vcstool.clients.hg.HgClient.push",
    "فكستول_كلينتس_هج_هج_كلينت_بول": "vcstool.clients.hg.HgClient.pull",
    "فكستول_كلينتس_هج_هج_كلينت_ديف": "vcstool.clients.hg.HgClient.diff",
    "فكستول_كلينتس_هج_هج_كلينت_ريموتيس": "vcstool.clients.hg.HgClient.remotes",
    "فكستول_كلينتس_هج_هج_كلينت_ستاتوس": "vcstool.clients.hg.HgClient.status",
    "فكستول_كلينتس_هج_هج_كلينت_سجل": "vcstool.clients.hg.HgClient.log",
    "فكستول_كلينتس_هج_هج_كلينت_فاليدات": "vcstool.clients.hg.HgClient.validate",
    "فكستول_كلينتس_هج_هج_كلينت_كوستوم": "vcstool.clients.hg.HgClient.custom",
    "فكستول_كلينتس_هج_هج_كلينت_هل_ريبوسيتوري": "vcstool.clients.hg.HgClient.is_repository",
    "فكستول_كلينتس_هج_هج_كلينت_يكسبورت": "vcstool.clients.hg.HgClient.export",
    "فكستول_كلينتس_هج_هج_كلينت_يمبورت": "vcstool.clients.hg.HgClient.import_",
    "فكستول_كوماندس_برانتش_برانتش_كوماند": "vcstool.commands.branch.BranchCommand",
    "فكستول_كوماندس_برانتش_جلب_بارسير": "vcstool.commands.branch.get_parser",
    "فكستول_كوماندس_برانتش_مين": "vcstool.commands.branch.main",
    "فكستول_كوماندس_بوش_بوش_كوماند": "vcstool.commands.push.PushCommand",
    "فكستول_كوماندس_بوش_جلب_بارسير": "vcstool.commands.push.get_parser",
    "فكستول_كوماندس_بوش_مين": "vcstool.commands.push.main",
    "فكستول_كوماندس_بول_بول_كوماند": "vcstool.commands.pull.PullCommand",
    "فكستول_كوماندس_بول_جلب_بارسير": "vcstool.commands.pull.get_parser",
    "فكستول_كوماندس_بول_مين": "vcstool.commands.pull.main",
    "فكستول_كوماندس_ديف_جلب_بارسير": "vcstool.commands.diff.get_parser",
    "فكستول_كوماندس_ديف_ديف_كوماند": "vcstool.commands.diff.DiffCommand",
    "فكستول_كوماندس_ديف_مين": "vcstool.commands.diff.main",
    "فكستول_كوماندس_ريموتيس_جلب_بارسير": "vcstool.commands.remotes.get_parser",
    "فكستول_كوماندس_ريموتيس_ريموتيس_كوماند": "vcstool.commands.remotes.RemotesCommand",
    "فكستول_كوماندس_ريموتيس_مين": "vcstool.commands.remotes.main",
    "فكستول_كوماندس_ستاتوس_جلب_بارسير": "vcstool.commands.status.get_parser",
    "فكستول_كوماندس_ستاتوس_ستاتوس_كوماند": "vcstool.commands.status.StatusCommand",
    "فكستول_كوماندس_ستاتوس_مين": "vcstool.commands.status.main",
    "فكستول_كوماندس_سجل_جلب_بارسير": "vcstool.commands.log.get_parser",
    "فكستول_كوماندس_سجل_سجل_كوماند": "vcstool.commands.log.LogCommand",
    "فكستول_كوماندس_سجل_مين": "vcstool.commands.log.main",
    "فكستول_كوماندس_فاليدات_جلب_بارسير": "vcstool.commands.validate.get_parser",
    "فكستول_كوماندس_فاليدات_جينيرات_جوبس": "vcstool.commands.validate.generate_jobs",
    "فكستول_كوماندس_فاليدات_فاليدات_كوماند": "vcstool.commands.validate.ValidateCommand",
    "فكستول_كوماندس_فاليدات_مين": "vcstool.commands.validate.main",
    "فكستول_كوماندس_فكس_مين": "vcstool.commands.vcs.main",
    "فكستول_كوماندس_كوستوم_بزر_مين": "vcstool.commands.custom.bzr_main",
    "فكستول_كوماندس_كوستوم_جلب_بارسير": "vcstool.commands.custom.get_parser",
    "فكستول_كوماندس_كوستوم_جيت_مين": "vcstool.commands.custom.git_main",
    "فكستول_كوماندس_كوستوم_سفن_مين": "vcstool.commands.custom.svn_main",
    "فكستول_كوماندس_كوستوم_كوستوم_كوماند": "vcstool.commands.custom.CustomCommand",
    "فكستول_كوماندس_كوستوم_مين": "vcstool.commands.custom.main",
    "فكستول_كوماندس_كوستوم_هج_مين": "vcstool.commands.custom.hg_main",
    "فكستول_كوماندس_كوماند_أضف_كومون_ارجومينتس": "vcstool.commands.command.add_common_arguments",
    "فكستول_كوماندس_كوماند_تشيك_جريتير_زيرو": "vcstool.commands.command.check_greater_zero",
    "فكستول_كوماندس_كوماند_سيمبل_مين": "vcstool.commands.command.simple_main",
    "فكستول_كوماندس_كوماند_كوماند": "vcstool.commands.command.Command",
    "فكستول_كوماندس_كوماند_يكسيستينج_دير": "vcstool.commands.command.existing_dir",
    "فكستول_كوماندس_هيلب_جلب_بارسير": "vcstool.commands.help.get_parser",
    "فكستول_كوماندس_هيلب_جلب_بارسير_ويث_كوماند_فقط": "vcstool.commands.help.get_parser_with_command_only",
    "فكستول_كوماندس_هيلب_جلب_ينتريبوينت": "vcstool.commands.help.get_entrypoint",
    "فكستول_كوماندس_هيلب_مين": "vcstool.commands.help.main",
    "فكستول_كوماندس_يكسبورت_اوتبوت_خطأ_ينفورماتيون": "vcstool.commands.export.output_error_information",
    "فكستول_كوماندس_يكسبورت_اوتبوت_يكسبورت_بيانات": "vcstool.commands.export.output_export_data",
    "فكستول_كوماندس_يكسبورت_جلب_بارسير": "vcstool.commands.export.get_parser",
    "فكستول_كوماندس_يكسبورت_جلب_ريلاتيف_مسار_من_نتيجة": "vcstool.commands.export.get_relative_path_of_result",
    "فكستول_كوماندس_يكسبورت_مين": "vcstool.commands.export.main",
    "فكستول_كوماندس_يكسبورت_يكسبورت_كوماند": "vcstool.commands.export.ExportCommand",
    "فكستول_كوماندس_يمبورت_أضف_ديبيندينسيس": "vcstool.commands.import_.add_dependencies",
    "فكستول_كوماندس_يمبورت_جلب_بارسير": "vcstool.commands.import_.get_parser",
    "فكستول_كوماندس_يمبورت_جلب_ريبوس_ين_روسينستال_فورمات": "vcstool.commands.import_.get_repos_in_rosinstall_format",
    "فكستول_كوماندس_يمبورت_جلب_ريبوس_ين_فكستول_فورمات": "vcstool.commands.import_.get_repos_in_vcstool_format",
    "فكستول_كوماندس_يمبورت_جلب_ريبوسيتوريس": "vcstool.commands.import_.get_repositories",
    "فكستول_كوماندس_يمبورت_جينيرات_جوبس": "vcstool.commands.import_.generate_jobs",
    "فكستول_كوماندس_يمبورت_ملف_ور_ورل_نوع": "vcstool.commands.import_.file_or_url_type",
    "فكستول_كوماندس_يمبورت_مين": "vcstool.commands.import_.main",
    "فكستول_كوماندس_يمبورت_يمبورت_كوماند": "vcstool.commands.import_.ImportCommand",
    "فكستول_وتيل_رمتري": "vcstool.util.rmtree",
    "فكستول_يكسيكوتور_انسي": "vcstool.executor.ansi",
    "فكستول_يكسيكوتور_اوتبوت_ريبوسيتوريس": "vcstool.executor.output_repositories",
    "فكستول_يكسيكوتور_اوتبوت_ريسولتس": "vcstool.executor.output_results",
    "فكستول_يكسيكوتور_اوتبوت_نتيجة": "vcstool.executor.output_result",
    "فكستول_يكسيكوتور_جلب_ريدي_جوب": "vcstool.executor.get_ready_job",
    "فكستول_يكسيكوتور_جينيرات_جوبس": "vcstool.executor.generate_jobs",
    "فكستول_يكسيكوتور_دوبليكات_كوماند_هاندلير": "vcstool.executor.DuplicateCommandHandler",
    "فكستول_يكسيكوتور_فيكس_اوتبوت_مسار": "vcstool.executor.fix_output_path",
    "فكستول_يكسيكوتور_وركير": "vcstool.executor.Worker",
    "فكستول_يكسيكوتور_وركير_بروسيس_جوب": "vcstool.executor.Worker.process_job",
    "فكستول_يكسيكوتور_وركير_شغّل": "vcstool.executor.Worker.run",
    "فكستول_يكسيكوتور_يكسيكوت_جوبس": "vcstool.executor.execute_jobs",
}

VCSTOOL_CONSTS = {
    "فكستول_كلينتس_جيت_USE_COLOR": "vcstool.clients.git.USE_COLOR",
    "فكستول_كلينتس_هج_USE_COLOR": "vcstool.clients.hg.USE_COLOR",
    "فكستول_وتيل_EPERM": "vcstool.util.EPERM",
    "فكستول_وتيل_يكسيس": "vcstool.util.EACCES",
    "فكستول_يكسيكوتور_USE_COLOR": "vcstool.executor.USE_COLOR",
}

IMPORT_MODULES = ['vcstool', 'vcstool.clients.bzr', 'vcstool.clients.git', 'vcstool.clients.hg', 'vcstool.clients.none', 'vcstool.clients.svn', 'vcstool.clients.tar', 'vcstool.clients.vcs_base', 'vcstool.clients.zip', 'vcstool.commands.branch', 'vcstool.commands.command', 'vcstool.commands.custom', 'vcstool.commands.diff', 'vcstool.commands.export', 'vcstool.commands.help', 'vcstool.commands.import_', 'vcstool.commands.log', 'vcstool.commands.pull', 'vcstool.commands.push', 'vcstool.commands.remotes', 'vcstool.commands.status', 'vcstool.commands.validate', 'vcstool.commands.vcs', 'vcstool.crawler', 'vcstool.executor', 'vcstool.streams', 'vcstool.util']
IMPORT_CHECK = r"(?<![\w.])(?:vcstool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VCSTOOL_HELP = [
    "# vcstool - مكتبة vcstool للغة APL",
]

_VCSTOOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vcstool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VCSTOOL_CONSTS:
        return VCSTOOL_CONSTS[word]
    if word in VCSTOOL_FUNCS:
        return VCSTOOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VCSTOOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VCSTOOL_TOKEN.sub(_vcstool_replace, text)
