Last updated: 2026-12-06

# مكتبة vcstool للغة APL

مكتبة vcstool للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vcstool`.

## التثبيت

```
عمار مكتبة تحميل vcstool
```

أو من داخل مشروعك:

```apl
استورد vcstool
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vcstool`، فلازم تكون متسطبة:

```
pip install vcstool
```

## الكلمات اللي بتضيفها

**142 عنصراً عربياً** (الدوال: 137، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فكستول_ستريمس_ضبط_ستريمس` | `vcstool.streams.set_streams` | دالة |
| `فكستول_كراولير_جد_ريبوسيتوريس` | `vcstool.crawler.find_repositories` | دالة |
| `فكستول_كراولير_جلب_فكس_كلينت` | `vcstool.crawler.get_vcs_client` | دالة |
| `فكستول_كلينتس_اضمم_اضمم_كلينت` | `vcstool.clients.zip.ZipClient` | دالة |
| `فكستول_كلينتس_اضمم_اضمم_كلينت_فاليدات` | `vcstool.clients.zip.ZipClient.validate` | دالة |
| `فكستول_كلينتس_اضمم_اضمم_كلينت_هل_ريبوسيتوري` | `vcstool.clients.zip.ZipClient.is_repository` | دالة |
| `فكستول_كلينتس_اضمم_اضمم_كلينت_يمبورت` | `vcstool.clients.zip.ZipClient.import_` | دالة |
| `فكستول_كلينتس_بزر_بزر_كلينت` | `vcstool.clients.bzr.BzrClient` | دالة |
| `فكستول_كلينتس_بزر_بزر_كلينت_برانتش` | `vcstool.clients.bzr.BzrClient.branch` | دالة |
| `فكستول_كلينتس_بزر_بزر_كلينت_بوش` | `vcstool.clients.bzr.BzrClient.push` | دالة |
| `فكستول_كلينتس_بزر_بزر_كلينت_بول` | `vcstool.clients.bzr.BzrClient.pull` | دالة |
| `فكستول_كلينتس_بزر_بزر_كلينت_ديف` | `vcstool.clients.bzr.BzrClient.diff` | دالة |
| `فكستول_كلينتس_بزر_بزر_كلينت_ريموتيس` | `vcstool.clients.bzr.BzrClient.remotes` | دالة |
| `فكستول_كلينتس_بزر_بزر_كلينت_ستاتوس` | `vcstool.clients.bzr.BzrClient.status` | دالة |
| `فكستول_كلينتس_بزر_بزر_كلينت_سجل` | `vcstool.clients.bzr.BzrClient.log` | دالة |
| `فكستول_كلينتس_بزر_بزر_كلينت_كوستوم` | `vcstool.clients.bzr.BzrClient.custom` | دالة |
| `فكستول_كلينتس_بزر_بزر_كلينت_هل_ريبوسيتوري` | `vcstool.clients.bzr.BzrClient.is_repository` | دالة |
| `فكستول_كلينتس_بزر_بزر_كلينت_يمبورت` | `vcstool.clients.bzr.BzrClient.import_` | دالة |
| `فكستول_كلينتس_تار_تار_كلينت` | `vcstool.clients.tar.TarClient` | دالة |
| `فكستول_كلينتس_تار_تار_كلينت_فاليدات` | `vcstool.clients.tar.TarClient.validate` | دالة |
| `فكستول_كلينتس_تار_تار_كلينت_هل_ريبوسيتوري` | `vcstool.clients.tar.TarClient.is_repository` | دالة |
| `فكستول_كلينتس_تار_تار_كلينت_يمبورت` | `vcstool.clients.tar.TarClient.import_` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت` | `vcstool.clients.git.GitClient` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_برانتش` | `vcstool.clients.git.GitClient.branch` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_بوش` | `vcstool.clients.git.GitClient.push` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_بول` | `vcstool.clients.git.GitClient.pull` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_جلب_جيت_فيرسيون` | `vcstool.clients.git.GitClient.get_git_version` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_ديف` | `vcstool.clients.git.GitClient.diff` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_ريموتيس` | `vcstool.clients.git.GitClient.remotes` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_ستاتوس` | `vcstool.clients.git.GitClient.status` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_سجل` | `vcstool.clients.git.GitClient.log` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_فاليدات` | `vcstool.clients.git.GitClient.validate` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_كوستوم` | `vcstool.clients.git.GitClient.custom` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_هل_ريبوسيتوري` | `vcstool.clients.git.GitClient.is_repository` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_يكسبورت` | `vcstool.clients.git.GitClient.export` | دالة |
| `فكستول_كلينتس_جيت_جيت_كلينت_يمبورت` | `vcstool.clients.git.GitClient.import_` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت` | `vcstool.clients.svn.SvnClient` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت_برانتش` | `vcstool.clients.svn.SvnClient.branch` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت_بوش` | `vcstool.clients.svn.SvnClient.push` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت_بول` | `vcstool.clients.svn.SvnClient.pull` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت_ديف` | `vcstool.clients.svn.SvnClient.diff` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت_ريموتيس` | `vcstool.clients.svn.SvnClient.remotes` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت_ستاتوس` | `vcstool.clients.svn.SvnClient.status` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت_سجل` | `vcstool.clients.svn.SvnClient.log` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت_فاليدات` | `vcstool.clients.svn.SvnClient.validate` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت_كوستوم` | `vcstool.clients.svn.SvnClient.custom` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت_هل_ريبوسيتوري` | `vcstool.clients.svn.SvnClient.is_repository` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت_يكسبورت` | `vcstool.clients.svn.SvnClient.export` | دالة |
| `فكستول_كلينتس_سفن_سفن_كلينت_يمبورت` | `vcstool.clients.svn.SvnClient.import_` | دالة |
| `فكستول_كلينتس_فكس_أساس_تيست_ورل` | `vcstool.clients.vcs_base.test_url` | دالة |
| `فكستول_كلينتس_فكس_أساس_حمّل_ورل` | `vcstool.clients.vcs_base.load_url` | دالة |
| `فكستول_كلينتس_فكس_أساس_شغّل_كوماند` | `vcstool.clients.vcs_base.run_command` | دالة |
| `فكستول_كلينتس_فكس_أساس_فكس_كلينت_أساس` | `vcstool.clients.vcs_base.VcsClientBase` | دالة |
| `فكستول_كلينتس_لاشيء_لاشيء_كلينت` | `vcstool.clients.none.NoneClient` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت` | `vcstool.clients.hg.HgClient` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت_برانتش` | `vcstool.clients.hg.HgClient.branch` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت_بوش` | `vcstool.clients.hg.HgClient.push` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت_بول` | `vcstool.clients.hg.HgClient.pull` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت_ديف` | `vcstool.clients.hg.HgClient.diff` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت_ريموتيس` | `vcstool.clients.hg.HgClient.remotes` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت_ستاتوس` | `vcstool.clients.hg.HgClient.status` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت_سجل` | `vcstool.clients.hg.HgClient.log` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت_فاليدات` | `vcstool.clients.hg.HgClient.validate` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت_كوستوم` | `vcstool.clients.hg.HgClient.custom` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت_هل_ريبوسيتوري` | `vcstool.clients.hg.HgClient.is_repository` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت_يكسبورت` | `vcstool.clients.hg.HgClient.export` | دالة |
| `فكستول_كلينتس_هج_هج_كلينت_يمبورت` | `vcstool.clients.hg.HgClient.import_` | دالة |
| `فكستول_كوماندس_برانتش_برانتش_كوماند` | `vcstool.commands.branch.BranchCommand` | دالة |
| `فكستول_كوماندس_برانتش_جلب_بارسير` | `vcstool.commands.branch.get_parser` | دالة |
| `فكستول_كوماندس_برانتش_مين` | `vcstool.commands.branch.main` | دالة |
| `فكستول_كوماندس_بوش_بوش_كوماند` | `vcstool.commands.push.PushCommand` | دالة |
| `فكستول_كوماندس_بوش_جلب_بارسير` | `vcstool.commands.push.get_parser` | دالة |
| `فكستول_كوماندس_بوش_مين` | `vcstool.commands.push.main` | دالة |
| `فكستول_كوماندس_بول_بول_كوماند` | `vcstool.commands.pull.PullCommand` | دالة |
| `فكستول_كوماندس_بول_جلب_بارسير` | `vcstool.commands.pull.get_parser` | دالة |
| `فكستول_كوماندس_بول_مين` | `vcstool.commands.pull.main` | دالة |
| `فكستول_كوماندس_ديف_جلب_بارسير` | `vcstool.commands.diff.get_parser` | دالة |
| `فكستول_كوماندس_ديف_ديف_كوماند` | `vcstool.commands.diff.DiffCommand` | دالة |
| `فكستول_كوماندس_ديف_مين` | `vcstool.commands.diff.main` | دالة |
| `فكستول_كوماندس_ريموتيس_جلب_بارسير` | `vcstool.commands.remotes.get_parser` | دالة |
| `فكستول_كوماندس_ريموتيس_ريموتيس_كوماند` | `vcstool.commands.remotes.RemotesCommand` | دالة |
| `فكستول_كوماندس_ريموتيس_مين` | `vcstool.commands.remotes.main` | دالة |
| `فكستول_كوماندس_ستاتوس_جلب_بارسير` | `vcstool.commands.status.get_parser` | دالة |
| `فكستول_كوماندس_ستاتوس_ستاتوس_كوماند` | `vcstool.commands.status.StatusCommand` | دالة |
| `فكستول_كوماندس_ستاتوس_مين` | `vcstool.commands.status.main` | دالة |
| `فكستول_كوماندس_سجل_جلب_بارسير` | `vcstool.commands.log.get_parser` | دالة |
| `فكستول_كوماندس_سجل_سجل_كوماند` | `vcstool.commands.log.LogCommand` | دالة |
| `فكستول_كوماندس_سجل_مين` | `vcstool.commands.log.main` | دالة |
| `فكستول_كوماندس_فاليدات_جلب_بارسير` | `vcstool.commands.validate.get_parser` | دالة |
| `فكستول_كوماندس_فاليدات_جينيرات_جوبس` | `vcstool.commands.validate.generate_jobs` | دالة |
| `فكستول_كوماندس_فاليدات_فاليدات_كوماند` | `vcstool.commands.validate.ValidateCommand` | دالة |
| `فكستول_كوماندس_فاليدات_مين` | `vcstool.commands.validate.main` | دالة |
| `فكستول_كوماندس_فكس_مين` | `vcstool.commands.vcs.main` | دالة |
| `فكستول_كوماندس_كوستوم_بزر_مين` | `vcstool.commands.custom.bzr_main` | دالة |
| `فكستول_كوماندس_كوستوم_جلب_بارسير` | `vcstool.commands.custom.get_parser` | دالة |
| `فكستول_كوماندس_كوستوم_جيت_مين` | `vcstool.commands.custom.git_main` | دالة |
| `فكستول_كوماندس_كوستوم_سفن_مين` | `vcstool.commands.custom.svn_main` | دالة |
| `فكستول_كوماندس_كوستوم_كوستوم_كوماند` | `vcstool.commands.custom.CustomCommand` | دالة |
| `فكستول_كوماندس_كوستوم_مين` | `vcstool.commands.custom.main` | دالة |
| `فكستول_كوماندس_كوستوم_هج_مين` | `vcstool.commands.custom.hg_main` | دالة |
| `فكستول_كوماندس_كوماند_أضف_كومون_ارجومينتس` | `vcstool.commands.command.add_common_arguments` | دالة |
| `فكستول_كوماندس_كوماند_تشيك_جريتير_زيرو` | `vcstool.commands.command.check_greater_zero` | دالة |
| `فكستول_كوماندس_كوماند_سيمبل_مين` | `vcstool.commands.command.simple_main` | دالة |
| `فكستول_كوماندس_كوماند_كوماند` | `vcstool.commands.command.Command` | دالة |
| `فكستول_كوماندس_كوماند_يكسيستينج_دير` | `vcstool.commands.command.existing_dir` | دالة |
| `فكستول_كوماندس_هيلب_جلب_بارسير` | `vcstool.commands.help.get_parser` | دالة |
| `فكستول_كوماندس_هيلب_جلب_بارسير_ويث_كوماند_فقط` | `vcstool.commands.help.get_parser_with_command_only` | دالة |
| `فكستول_كوماندس_هيلب_جلب_ينتريبوينت` | `vcstool.commands.help.get_entrypoint` | دالة |
| `فكستول_كوماندس_هيلب_مين` | `vcstool.commands.help.main` | دالة |
| `فكستول_كوماندس_يكسبورت_اوتبوت_خطأ_ينفورماتيون` | `vcstool.commands.export.output_error_information` | دالة |
| `فكستول_كوماندس_يكسبورت_اوتبوت_يكسبورت_بيانات` | `vcstool.commands.export.output_export_data` | دالة |
| `فكستول_كوماندس_يكسبورت_جلب_بارسير` | `vcstool.commands.export.get_parser` | دالة |
| `فكستول_كوماندس_يكسبورت_جلب_ريلاتيف_مسار_من_نتيجة` | `vcstool.commands.export.get_relative_path_of_result` | دالة |
| `فكستول_كوماندس_يكسبورت_مين` | `vcstool.commands.export.main` | دالة |
| `فكستول_كوماندس_يكسبورت_يكسبورت_كوماند` | `vcstool.commands.export.ExportCommand` | دالة |
| `فكستول_كوماندس_يمبورت_أضف_ديبيندينسيس` | `vcstool.commands.import_.add_dependencies` | دالة |
| `فكستول_كوماندس_يمبورت_جلب_بارسير` | `vcstool.commands.import_.get_parser` | دالة |
| `فكستول_كوماندس_يمبورت_جلب_ريبوس_ين_روسينستال_فورمات` | `vcstool.commands.import_.get_repos_in_rosinstall_format` | دالة |
| `فكستول_كوماندس_يمبورت_جلب_ريبوس_ين_فكستول_فورمات` | `vcstool.commands.import_.get_repos_in_vcstool_format` | دالة |
| `فكستول_كوماندس_يمبورت_جلب_ريبوسيتوريس` | `vcstool.commands.import_.get_repositories` | دالة |
| `فكستول_كوماندس_يمبورت_جينيرات_جوبس` | `vcstool.commands.import_.generate_jobs` | دالة |
| `فكستول_كوماندس_يمبورت_ملف_ور_ورل_نوع` | `vcstool.commands.import_.file_or_url_type` | دالة |
| `فكستول_كوماندس_يمبورت_مين` | `vcstool.commands.import_.main` | دالة |
| `فكستول_كوماندس_يمبورت_يمبورت_كوماند` | `vcstool.commands.import_.ImportCommand` | دالة |
| `فكستول_وتيل_رمتري` | `vcstool.util.rmtree` | دالة |
| `فكستول_يكسيكوتور_انسي` | `vcstool.executor.ansi` | دالة |
| `فكستول_يكسيكوتور_اوتبوت_ريبوسيتوريس` | `vcstool.executor.output_repositories` | دالة |
| `فكستول_يكسيكوتور_اوتبوت_ريسولتس` | `vcstool.executor.output_results` | دالة |
| `فكستول_يكسيكوتور_اوتبوت_نتيجة` | `vcstool.executor.output_result` | دالة |
| `فكستول_يكسيكوتور_جلب_ريدي_جوب` | `vcstool.executor.get_ready_job` | دالة |
| `فكستول_يكسيكوتور_جينيرات_جوبس` | `vcstool.executor.generate_jobs` | دالة |
| `فكستول_يكسيكوتور_دوبليكات_كوماند_هاندلير` | `vcstool.executor.DuplicateCommandHandler` | دالة |
| `فكستول_يكسيكوتور_فيكس_اوتبوت_مسار` | `vcstool.executor.fix_output_path` | دالة |
| `فكستول_يكسيكوتور_وركير` | `vcstool.executor.Worker` | دالة |
| `فكستول_يكسيكوتور_وركير_بروسيس_جوب` | `vcstool.executor.Worker.process_job` | دالة |
| `فكستول_يكسيكوتور_وركير_شغّل` | `vcstool.executor.Worker.run` | دالة |
| `فكستول_يكسيكوتور_يكسيكوت_جوبس` | `vcstool.executor.execute_jobs` | دالة |
| `فكستول_كلينتس_جيت_USE_COLOR` | `vcstool.clients.git.USE_COLOR` | ثابت |
| `فكستول_كلينتس_هج_USE_COLOR` | `vcstool.clients.hg.USE_COLOR` | ثابت |
| `فكستول_وتيل_EPERM` | `vcstool.util.EPERM` | ثابت |
| `فكستول_وتيل_يكسيس` | `vcstool.util.EACCES` | ثابت |
| `فكستول_يكسيكوتور_USE_COLOR` | `vcstool.executor.USE_COLOR` | ثابت |
