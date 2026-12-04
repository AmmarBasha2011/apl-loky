# مكتبة loky للغة APL

مكتبة loky للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `loky`.

## التثبيت

```
عمار مكتبة تحميل loky
```

أو من داخل مشروعك:

```apl
استورد loky
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `loky`، فلازم تكون متسطبة:

```
pip install loky
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 83، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوكي_باكيند_بروسيس_اوثينتيكاتيون_مفتاح` | `loky.backend.process.AuthenticationKey` | دالة |
| `لوكي_باكيند_بروسيس_لوكي_بروسيس` | `loky.backend.process.LokyProcess` | دالة |
| `لوكي_باكيند_بروسيس_لوكي_ينيت_مين_بروسيس` | `loky.backend.process.LokyInitMainProcess` | دالة |
| `لوكي_باكيند_بوبين_لوكي_بوسيكس_بوبين` | `loky.backend.popen_loky_posix.Popen` | دالة |
| `لوكي_باكيند_بوبين_لوكي_بوسيكس_بوبين_انتظار` | `loky.backend.popen_loky_posix.Popen.wait` | دالة |
| `لوكي_باكيند_بوبين_لوكي_بوسيكس_بوبين_بول` | `loky.backend.popen_loky_posix.Popen.poll` | دالة |
| `لوكي_باكيند_بوبين_لوكي_بوسيكس_بوبين_تيرمينات` | `loky.backend.popen_loky_posix.Popen.terminate` | دالة |
| `لوكي_باكيند_بوبين_لوكي_بوسيكس_بوبين_ثريد_هل_سباونينج` | `loky.backend.popen_loky_posix.Popen.thread_is_spawning` | دالة |
| `لوكي_باكيند_بوبين_لوكي_بوسيكس_بوبين_دوبليكات_فور_تشيلد` | `loky.backend.popen_loky_posix.Popen.duplicate_for_child` | دالة |
| `لوكي_باكيند_ريدوكتيون_جلب_لوكي_بيكلير` | `loky.backend.reduction.get_loky_pickler` | دالة |
| `لوكي_باكيند_ريدوكتيون_جلب_لوكي_بيكلير_اسم` | `loky.backend.reduction.get_loky_pickler_name` | دالة |
| `لوكي_باكيند_ريدوكتيون_دومبس` | `loky.backend.reduction.dumps` | دالة |
| `لوكي_باكيند_ريدوكتيون_ريجيستير` | `loky.backend.reduction.register` | دالة |
| `لوكي_باكيند_ريدوكتيون_ضبط_لوكي_بيكلير` | `loky.backend.reduction.set_loky_pickler` | دالة |
| `لوكي_باكيند_ريدوكتيون_فرّغ` | `loky.backend.reduction.dump` | دالة |
| `لوكي_باكيند_ريساورك_تراكير_ريساورك_تراكير` | `loky.backend.resource_tracker.ResourceTracker` | دالة |
| `لوكي_باكيند_ريساورك_تراكير_ريساورك_تراكير_ميب_ونلينك` | `loky.backend.resource_tracker.ResourceTracker.maybe_unlink` | دالة |
| `لوكي_باكيند_ريساورك_تراكير_سباونف_باسفدس` | `loky.backend.resource_tracker.spawnv_passfds` | دالة |
| `لوكي_باكيند_ريساورك_تراكير_كلينوب_نوب` | `loky.backend.resource_tracker.cleanup_noop` | دالة |
| `لوكي_باكيند_ريساورك_تراكير_لوكي_R_قفل` | `loky.backend.resource_tracker.LokyRLock` | دالة |
| `لوكي_باكيند_ريساورك_تراكير_مين` | `loky.backend.resource_tracker.main` | دالة |
| `لوكي_باكيند_سباون_بريبار` | `loky.backend.spawn.prepare` | دالة |
| `لوكي_باكيند_سباون_جلب_بريباراتيون_بيانات` | `loky.backend.spawn.get_preparation_data` | دالة |
| `لوكي_باكيند_سباون_جلب_يكسيكوتابل` | `loky.backend.spawn.get_executable` | دالة |
| `لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_ريساورك_تراكير` | `loky.backend.stdlib_py314_resource_tracker.ResourceTracker` | دالة |
| `لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_ريساورك_تراكير_جيتفد` | `loky.backend.stdlib_py314_resource_tracker.ResourceTracker.getfd` | دالة |
| `لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_ريساورك_تراكير_ريجيستير` | `loky.backend.stdlib_py314_resource_tracker.ResourceTracker.register` | دالة |
| `لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_ريساورك_تراكير_ونريجيستير` | `loky.backend.stdlib_py314_resource_tracker.ResourceTracker.unregister` | دالة |
| `لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_ريساورك_تراكير_ينسور_رونينج` | `loky.backend.stdlib_py314_resource_tracker.ResourceTracker.ensure_running` | دالة |
| `لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_رينترانت_استدعاء_خطأ` | `loky.backend.stdlib_py314_resource_tracker.ReentrantCallError` | دالة |
| `لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_كلينوب_نوب` | `loky.backend.stdlib_py314_resource_tracker.cleanup_noop` | دالة |
| `لوكي_باكيند_ستدليب_بي_314_ريساورك_تراكير_مين` | `loky.backend.stdlib_py314_resource_tracker.main` | دالة |
| `لوكي_باكيند_سينتشرونيز_R_قفل` | `loky.backend.synchronize.RLock` | دالة |
| `لوكي_باكيند_سينتشرونيز_باونديد_سيمافور` | `loky.backend.synchronize.BoundedSemaphore` | دالة |
| `لوكي_باكيند_سينتشرونيز_سيم_قفل` | `loky.backend.synchronize.SemLock` | دالة |
| `لوكي_باكيند_سينتشرونيز_سيمافور` | `loky.backend.synchronize.Semaphore` | دالة |
| `لوكي_باكيند_سينتشرونيز_سيمافور_جلب_قيمة` | `loky.backend.synchronize.Semaphore.get_value` | دالة |
| `لوكي_باكيند_سينتشرونيز_شرط` | `loky.backend.synchronize.Condition` | دالة |
| `لوكي_باكيند_سينتشرونيز_شرط_انتظار` | `loky.backend.synchronize.Condition.wait` | دالة |
| `لوكي_باكيند_سينتشرونيز_شرط_انتظار_فور` | `loky.backend.synchronize.Condition.wait_for` | دالة |
| `لوكي_باكيند_سينتشرونيز_شرط_نوتيفي` | `loky.backend.synchronize.Condition.notify` | دالة |
| `لوكي_باكيند_سينتشرونيز_شرط_نوتيفي_كل` | `loky.backend.synchronize.Condition.notify_all` | دالة |
| `لوكي_باكيند_سينتشرونيز_قفل` | `loky.backend.synchronize.Lock` | دالة |
| `لوكي_باكيند_سينتشرونيز_يفينت` | `loky.backend.synchronize.Event` | دالة |
| `لوكي_باكيند_سينتشرونيز_يفينت_امسح` | `loky.backend.synchronize.Event.clear` | دالة |
| `لوكي_باكيند_سينتشرونيز_يفينت_انتظار` | `loky.backend.synchronize.Event.wait` | دالة |
| `لوكي_باكيند_سينتشرونيز_يفينت_ضبط` | `loky.backend.synchronize.Event.set` | دالة |
| `لوكي_باكيند_سينتشرونيز_يفينت_هل_ضبط` | `loky.backend.synchronize.Event.is_set` | دالة |
| `لوكي_باكيند_فورك_يكسيك_فورك_يكسيك` | `loky.backend.fork_exec.fork_exec` | دالة |
| `لوكي_باكيند_كونتيكست_جلب_بدء_ميثود` | `loky.backend.context.get_start_method` | دالة |
| `لوكي_باكيند_كونتيكست_جلب_كونتيكست` | `loky.backend.context.get_context` | دالة |
| `لوكي_باكيند_كونتيكست_ضبط_بدء_ميثود` | `loky.backend.context.set_start_method` | دالة |
| `لوكي_باكيند_كونتيكست_كبو_عدد` | `loky.backend.context.cpu_count` | دالة |
| `لوكي_باكيند_كونتيكست_لوكي_كونتيكست` | `loky.backend.context.LokyContext` | دالة |
| `لوكي_باكيند_كونتيكست_لوكي_كونتيكست_R_قفل` | `loky.backend.context.LokyContext.RLock` | دالة |
| `لوكي_باكيند_كونتيكست_لوكي_كونتيكست_باونديد_سيمافور` | `loky.backend.context.LokyContext.BoundedSemaphore` | دالة |
| `لوكي_باكيند_كونتيكست_لوكي_كونتيكست_سيمافور` | `loky.backend.context.LokyContext.Semaphore` | دالة |
| `لوكي_باكيند_كونتيكست_لوكي_كونتيكست_سيمبل_كويوي` | `loky.backend.context.LokyContext.SimpleQueue` | دالة |
| `لوكي_باكيند_كونتيكست_لوكي_كونتيكست_شرط` | `loky.backend.context.LokyContext.Condition` | دالة |
| `لوكي_باكيند_كونتيكست_لوكي_كونتيكست_قفل` | `loky.backend.context.LokyContext.Lock` | دالة |
| `لوكي_باكيند_كونتيكست_لوكي_كونتيكست_كبو_عدد` | `loky.backend.context.LokyContext.cpu_count` | دالة |
| `لوكي_باكيند_كونتيكست_لوكي_كونتيكست_كويوي` | `loky.backend.context.LokyContext.Queue` | دالة |
| `لوكي_باكيند_كونتيكست_لوكي_كونتيكست_يفينت` | `loky.backend.context.LokyContext.Event` | دالة |
| `لوكي_باكيند_كونتيكست_لوكي_ينيت_مين_كونتيكست` | `loky.backend.context.LokyInitMainContext` | دالة |
| `لوكي_باكيند_كويويس_سيمبل_كويوي` | `loky.backend.queues.SimpleQueue` | دالة |
| `لوكي_باكيند_كويويس_سيمبل_كويوي_أغلق` | `loky.backend.queues.SimpleQueue.close` | دالة |
| `لوكي_باكيند_كويويس_سيمبل_كويوي_بوت` | `loky.backend.queues.SimpleQueue.put` | دالة |
| `لوكي_باكيند_كويويس_كويوي` | `loky.backend.queues.Queue` | دالة |
| `لوكي_باكيند_وتيلس_جلب_يكسيتكوديس_تيرميناتيد_وركير` | `loky.backend.utils.get_exitcodes_terminated_worker` | دالة |
| `لوكي_باكيند_وتيلس_ريكورسيف_تيرمينات` | `loky.backend.utils.recursive_terminate` | دالة |
| `لوكي_باكيند_وتيلس_كيل_بروسيس_تري` | `loky.backend.utils.kill_process_tree` | دالة |
| `لوكي_بروسيس_يكسيكوتور_بروسيس_بول_يكسيكوتور` | `loky.process_executor.ProcessPoolExecutor` | دالة |
| `لوكي_بروسيس_يكسيكوتور_بروسيس_بول_يكسيكوتور_سوبميت` | `loky.process_executor.ProcessPoolExecutor.submit` | دالة |
| `لوكي_بروسيس_يكسيكوتور_بروسيس_بول_يكسيكوتور_شوتدون` | `loky.process_executor.ProcessPoolExecutor.shutdown` | دالة |
| `لوكي_بروسيس_يكسيكوتور_بروسيس_بول_يكسيكوتور_طبّق` | `loky.process_executor.ProcessPoolExecutor.map` | دالة |
| `لوكي_بروسيس_يكسيكوتور_بروكين_بروسيس_بول` | `loky.process_executor.BrokenProcessPool` | دالة |
| `لوكي_بروسيس_يكسيكوتور_تيرميناتيد_وركير_خطأ` | `loky.process_executor.TerminatedWorkerError` | دالة |
| `لوكي_بروسيس_يكسيكوتور_شوتدون_يكسيكوتور_خطأ` | `loky.process_executor.ShutdownExecutorError` | دالة |
| `لوكي_بروسيس_يكسيكوتور_لوكي_ريكورسيون_خطأ` | `loky.process_executor.LokyRecursionError` | دالة |
| `لوكي_ريوسابل_يكسيكوتور_جلب_ريوسابل_يكسيكوتور` | `loky.reusable_executor.get_reusable_executor` | دالة |
| `لوكي_كلاودبيكل_غلاف_كالابل_وبجيكت_غلاف` | `loky.cloudpickle_wrapper.CallableObjectWrapper` | دالة |
| `لوكي_كلاودبيكل_غلاف_كلاودبيكليد_وبجيكت_غلاف` | `loky.cloudpickle_wrapper.CloudpickledObjectWrapper` | دالة |
| `لوكي_كلاودبيكل_غلاف_وراب_نون_بيكلابل_وبجيكتس` | `loky.cloudpickle_wrapper.wrap_non_picklable_objects` | دالة |
| `لوكي_ALL_كومبليتيد` | `loky.ALL_COMPLETED` | ثابت |
| `لوكي_FIRST_استثناء` | `loky.FIRST_EXCEPTION` | ثابت |
| `لوكي_FIRST_كومبليتيد` | `loky.FIRST_COMPLETED` | ثابت |
| `لوكي_باكيند_ريدوكتيون_ENV_LOKY_بيكلير` | `loky.backend.reduction.ENV_LOKY_PICKLER` | ثابت |
| `لوكي_باكيند_ريدوكتيون_افتراضي_ENV` | `loky.backend.reduction.DEFAULT_ENV` | ثابت |
| `لوكي_باكيند_ريدوكتيون_هيغيست_بروتوكول` | `loky.backend.reduction.HIGHEST_PROTOCOL` | ثابت |
| `لوكي_باكيند_ريساورك_تراكير_فيربوس` | `loky.backend.resource_tracker.VERBOSE` | ثابت |
| `لوكي_باكيند_سباون_وينسيرفيك` | `loky.backend.spawn.WINSERVICE` | ثابت |
| `لوكي_باكيند_سباون_وينيكس` | `loky.backend.spawn.WINEXE` | ثابت |
| `لوكي_باكيند_سينتشرونيز_SEM_VALUE_MAX` | `loky.backend.synchronize.SEM_VALUE_MAX` | ثابت |
| `لوكي_باكيند_سينتشرونيز_ريكورسيف_MUTEX` | `loky.backend.synchronize.RECURSIVE_MUTEX` | ثابت |
| `لوكي_باكيند_سينتشرونيز_سيمافور_2` | `loky.backend.synchronize.SEMAPHORE` | ثابت |
| `لوكي_بروسيس_يكسيكوتور_EXTRA_كويويد_CALLS` | `loky.process_executor.EXTRA_QUEUED_CALLS` | ثابت |
| `لوكي_بروسيس_يكسيكوتور_MAX_DEPTH` | `loky.process_executor.MAX_DEPTH` | ثابت |
| `لوكي_ريوسابل_يكسيكوتور_EXTRA_كويويد_CALLS` | `loky.reusable_executor.EXTRA_QUEUED_CALLS` | ثابت |
