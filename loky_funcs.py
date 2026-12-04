"""مولّد تلقائياً — مكتبة loky لـ APL.

مكتبة loky للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية loky، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOKY_FUNCS = {
    "لوكي_باكيند_بروسيس_اوثينتيكاتيون_مفتاح": "loky.backend.process.AuthenticationKey",
    "لوكي_باكيند_بروسيس_لوكي_بروسيس": "loky.backend.process.LokyProcess",
    "لوكي_باكيند_بروسيس_لوكي_ينيت_مين_بروسيس": "loky.backend.process.LokyInitMainProcess",
    "لوكي_باكيند_بوبين_لوكي_بوسيكس_بوبين": "loky.backend.popen_loky_posix.Popen",
    "لوكي_باكيند_بوبين_لوكي_بوسيكس_بوبين_انتظار": "loky.backend.popen_loky_posix.Popen.wait",
    "لوكي_باكيند_بوبين_لوكي_بوسيكس_بوبين_بول": "loky.backend.popen_loky_posix.Popen.poll",
    "لوكي_باكيند_بوبين_لوكي_بوسيكس_بوبين_تيرمينات": "loky.backend.popen_loky_posix.Popen.terminate",
    "لوكي_باكيند_بوبين_لوكي_بوسيكس_بوبين_ثريد_هل_سباونينج": "loky.backend.popen_loky_posix.Popen.thread_is_spawning",
    "لوكي_باكيند_بوبين_لوكي_بوسيكس_بوبين_دوبليكات_فور_تشيلد": "loky.backend.popen_loky_posix.Popen.duplicate_for_child",
    "لوكي_باكيند_ريدوكتيون_جلب_لوكي_بيكلير": "loky.backend.reduction.get_loky_pickler",
    "لوكي_باكيند_ريدوكتيون_جلب_لوكي_بيكلير_اسم": "loky.backend.reduction.get_loky_pickler_name",
    "لوكي_باكيند_ريدوكتيون_دومبس": "loky.backend.reduction.dumps",
    "لوكي_باكيند_ريدوكتيون_ريجيستير": "loky.backend.reduction.register",
    "لوكي_باكيند_ريدوكتيون_ضبط_لوكي_بيكلير": "loky.backend.reduction.set_loky_pickler",
    "لوكي_باكيند_ريدوكتيون_فرّغ": "loky.backend.reduction.dump",
    "لوكي_باكيند_ريساورك_تراكير_ريساورك_تراكير": "loky.backend.resource_tracker.ResourceTracker",
    "لوكي_باكيند_ريساورك_تراكير_ريساورك_تراكير_ميب_ونلينك": "loky.backend.resource_tracker.ResourceTracker.maybe_unlink",
    "لوكي_باكيند_ريساورك_تراكير_سباونف_باسفدس": "loky.backend.resource_tracker.spawnv_passfds",
    "لوكي_باكيند_ريساورك_تراكير_كلينوب_نوب": "loky.backend.resource_tracker.cleanup_noop",
    "لوكي_باكيند_ريساورك_تراكير_لوكي_R_قفل": "loky.backend.resource_tracker.LokyRLock",
    "لوكي_باكيند_ريساورك_تراكير_مين": "loky.backend.resource_tracker.main",
    "لوكي_باكيند_سباون_بريبار": "loky.backend.spawn.prepare",
    "لوكي_باكيند_سباون_جلب_بريباراتيون_بيانات": "loky.backend.spawn.get_preparation_data",
    "لوكي_باكيند_سباون_جلب_يكسيكوتابل": "loky.backend.spawn.get_executable",
    "لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_ريساورك_تراكير": "loky.backend.stdlib_py314_resource_tracker.ResourceTracker",
    "لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_ريساورك_تراكير_جيتفد": "loky.backend.stdlib_py314_resource_tracker.ResourceTracker.getfd",
    "لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_ريساورك_تراكير_ريجيستير": "loky.backend.stdlib_py314_resource_tracker.ResourceTracker.register",
    "لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_ريساورك_تراكير_ونريجيستير": "loky.backend.stdlib_py314_resource_tracker.ResourceTracker.unregister",
    "لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_ريساورك_تراكير_ينسور_رونينج": "loky.backend.stdlib_py314_resource_tracker.ResourceTracker.ensure_running",
    "لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_رينترانت_استدعاء_خطأ": "loky.backend.stdlib_py314_resource_tracker.ReentrantCallError",
    "لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_كلينوب_نوب": "loky.backend.stdlib_py314_resource_tracker.cleanup_noop",
    "لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_مين": "loky.backend.stdlib_py314_resource_tracker.main",
    "لوكي_باكيند_سينتشرونيز_R_قفل": "loky.backend.synchronize.RLock",
    "لوكي_باكيند_سينتشرونيز_باونديد_سيمافور": "loky.backend.synchronize.BoundedSemaphore",
    "لوكي_باكيند_سينتشرونيز_سيم_قفل": "loky.backend.synchronize.SemLock",
    "لوكي_باكيند_سينتشرونيز_سيمافور": "loky.backend.synchronize.Semaphore",
    "لوكي_باكيند_سينتشرونيز_سيمافور_جلب_قيمة": "loky.backend.synchronize.Semaphore.get_value",
    "لوكي_باكيند_سينتشرونيز_شرط": "loky.backend.synchronize.Condition",
    "لوكي_باكيند_سينتشرونيز_شرط_انتظار": "loky.backend.synchronize.Condition.wait",
    "لوكي_باكيند_سينتشرونيز_شرط_انتظار_فور": "loky.backend.synchronize.Condition.wait_for",
    "لوكي_باكيند_سينتشرونيز_شرط_نوتيفي": "loky.backend.synchronize.Condition.notify",
    "لوكي_باكيند_سينتشرونيز_شرط_نوتيفي_كل": "loky.backend.synchronize.Condition.notify_all",
    "لوكي_باكيند_سينتشرونيز_قفل": "loky.backend.synchronize.Lock",
    "لوكي_باكيند_سينتشرونيز_يفينت": "loky.backend.synchronize.Event",
    "لوكي_باكيند_سينتشرونيز_يفينت_امسح": "loky.backend.synchronize.Event.clear",
    "لوكي_باكيند_سينتشرونيز_يفينت_انتظار": "loky.backend.synchronize.Event.wait",
    "لوكي_باكيند_سينتشرونيز_يفينت_ضبط": "loky.backend.synchronize.Event.set",
    "لوكي_باكيند_سينتشرونيز_يفينت_هل_ضبط": "loky.backend.synchronize.Event.is_set",
    "لوكي_باكيند_فورك_يكسيك_فورك_يكسيك": "loky.backend.fork_exec.fork_exec",
    "لوكي_باكيند_كونتيكست_جلب_بدء_ميثود": "loky.backend.context.get_start_method",
    "لوكي_باكيند_كونتيكست_جلب_كونتيكست": "loky.backend.context.get_context",
    "لوكي_باكيند_كونتيكست_ضبط_بدء_ميثود": "loky.backend.context.set_start_method",
    "لوكي_باكيند_كونتيكست_كبو_عدد": "loky.backend.context.cpu_count",
    "لوكي_باكيند_كونتيكست_لوكي_كونتيكست": "loky.backend.context.LokyContext",
    "لوكي_باكيند_كونتيكست_لوكي_كونتيكست_R_قفل": "loky.backend.context.LokyContext.RLock",
    "لوكي_باكيند_كونتيكست_لوكي_كونتيكست_باونديد_سيمافور": "loky.backend.context.LokyContext.BoundedSemaphore",
    "لوكي_باكيند_كونتيكست_لوكي_كونتيكست_سيمافور": "loky.backend.context.LokyContext.Semaphore",
    "لوكي_باكيند_كونتيكست_لوكي_كونتيكست_سيمبل_كويوي": "loky.backend.context.LokyContext.SimpleQueue",
    "لوكي_باكيند_كونتيكست_لوكي_كونتيكست_شرط": "loky.backend.context.LokyContext.Condition",
    "لوكي_باكيند_كونتيكست_لوكي_كونتيكست_قفل": "loky.backend.context.LokyContext.Lock",
    "لوكي_باكيند_كونتيكست_لوكي_كونتيكست_كبو_عدد": "loky.backend.context.LokyContext.cpu_count",
    "لوكي_باكيند_كونتيكست_لوكي_كونتيكست_كويوي": "loky.backend.context.LokyContext.Queue",
    "لوكي_باكيند_كونتيكست_لوكي_كونتيكست_يفينت": "loky.backend.context.LokyContext.Event",
    "لوكي_باكيند_كونتيكست_لوكي_ينيت_مين_كونتيكست": "loky.backend.context.LokyInitMainContext",
    "لوكي_باكيند_كويويس_سيمبل_كويوي": "loky.backend.queues.SimpleQueue",
    "لوكي_باكيند_كويويس_سيمبل_كويوي_أغلق": "loky.backend.queues.SimpleQueue.close",
    "لوكي_باكيند_كويويس_سيمبل_كويوي_بوت": "loky.backend.queues.SimpleQueue.put",
    "لوكي_باكيند_كويويس_كويوي": "loky.backend.queues.Queue",
    "لوكي_باكيند_وتيلس_جلب_يكسيتكوديس_تيرميناتيد_وركير": "loky.backend.utils.get_exitcodes_terminated_worker",
    "لوكي_باكيند_وتيلس_ريكورسيف_تيرمينات": "loky.backend.utils.recursive_terminate",
    "لوكي_باكيند_وتيلس_كيل_بروسيس_تري": "loky.backend.utils.kill_process_tree",
    "لوكي_بروسيس_يكسيكوتور_بروسيس_بول_يكسيكوتور": "loky.process_executor.ProcessPoolExecutor",
    "لوكي_بروسيس_يكسيكوتور_بروسيس_بول_يكسيكوتور_سوبميت": "loky.process_executor.ProcessPoolExecutor.submit",
    "لوكي_بروسيس_يكسيكوتور_بروسيس_بول_يكسيكوتور_شوتدون": "loky.process_executor.ProcessPoolExecutor.shutdown",
    "لوكي_بروسيس_يكسيكوتور_بروسيس_بول_يكسيكوتور_طبّق": "loky.process_executor.ProcessPoolExecutor.map",
    "لوكي_بروسيس_يكسيكوتور_بروكين_بروسيس_بول": "loky.process_executor.BrokenProcessPool",
    "لوكي_بروسيس_يكسيكوتور_تيرميناتيد_وركير_خطأ": "loky.process_executor.TerminatedWorkerError",
    "لوكي_بروسيس_يكسيكوتور_شوتدون_يكسيكوتور_خطأ": "loky.process_executor.ShutdownExecutorError",
    "لوكي_بروسيس_يكسيكوتور_لوكي_ريكورسيون_خطأ": "loky.process_executor.LokyRecursionError",
    "لوكي_ريوسابل_يكسيكوتور_جلب_ريوسابل_يكسيكوتور": "loky.reusable_executor.get_reusable_executor",
    "لوكي_كلاودبيكل_غلاف_كالابل_وبجيكت_غلاف": "loky.cloudpickle_wrapper.CallableObjectWrapper",
    "لوكي_كلاودبيكل_غلاف_كلاودبيكليد_وبجيكت_غلاف": "loky.cloudpickle_wrapper.CloudpickledObjectWrapper",
    "لوكي_كلاودبيكل_غلاف_وراب_نون_بيكلابل_وبجيكتس": "loky.cloudpickle_wrapper.wrap_non_picklable_objects",
}

LOKY_CONSTS = {
    "لوكي_ALL_كومبليتيد": "loky.ALL_COMPLETED",
    "لوكي_FIRST_استثناء": "loky.FIRST_EXCEPTION",
    "لوكي_FIRST_كومبليتيد": "loky.FIRST_COMPLETED",
    "لوكي_باكيند_ريدوكتيون_ENV_LOKY_بيكلير": "loky.backend.reduction.ENV_LOKY_PICKLER",
    "لوكي_باكيند_ريدوكتيون_افتراضي_ENV": "loky.backend.reduction.DEFAULT_ENV",
    "لوكي_باكيند_ريدوكتيون_هيغيست_بروتوكول": "loky.backend.reduction.HIGHEST_PROTOCOL",
    "لوكي_باكيند_ريساورك_تراكير_فيربوس": "loky.backend.resource_tracker.VERBOSE",
    "لوكي_باكيند_سباون_وينسيرفيك": "loky.backend.spawn.WINSERVICE",
    "لوكي_باكيند_سباون_وينيكس": "loky.backend.spawn.WINEXE",
    "لوكي_باكيند_سينتشرونيز_SEM_VALUE_MAX": "loky.backend.synchronize.SEM_VALUE_MAX",
    "لوكي_باكيند_سينتشرونيز_ريكورسيف_MUTEX": "loky.backend.synchronize.RECURSIVE_MUTEX",
    "لوكي_باكيند_سينتشرونيز_سيمافور_2": "loky.backend.synchronize.SEMAPHORE",
    "لوكي_بروسيس_يكسيكوتور_EXTRA_كويويد_CALLS": "loky.process_executor.EXTRA_QUEUED_CALLS",
    "لوكي_بروسيس_يكسيكوتور_MAX_DEPTH": "loky.process_executor.MAX_DEPTH",
    "لوكي_ريوسابل_يكسيكوتور_EXTRA_كويويد_CALLS": "loky.reusable_executor.EXTRA_QUEUED_CALLS",
}

IMPORT_MODULES = ['loky', 'loky.backend.context', 'loky.backend.fork_exec', 'loky.backend.popen_loky_posix', 'loky.backend.process', 'loky.backend.queues', 'loky.backend.reduction', 'loky.backend.resource_tracker', 'loky.backend.spawn', 'loky.backend.stdlib_py314_resource_tracker', 'loky.backend.synchronize', 'loky.backend.utils', 'loky.cloudpickle_wrapper', 'loky.process_executor', 'loky.reusable_executor']
IMPORT_CHECK = r"(?<![\w.])(?:loky)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOKY_HELP = [
    "# loky - مكتبة loky للغة APL",
]

_LOKY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _loky_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOKY_CONSTS:
        return LOKY_CONSTS[word]
    if word in LOKY_FUNCS:
        return LOKY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOKY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOKY_TOKEN.sub(_loky_replace, text)
