"""مولّد تلقائياً — مكتبة fvcore لـ APL.

مكتبة fvcore للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fvcore، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FVCORE_FUNCS = {
    "فكور_ترانسفورمس_ترانسفورم_H_فليب_ترانسفورم": "fvcore.transforms.transform.HFlipTransform",
    "فكور_ترانسفورمس_ترانسفورم_H_فليب_ترانسفورم_ابلي_كوردس": "fvcore.transforms.transform.HFlipTransform.apply_coords",
    "فكور_ترانسفورمس_ترانسفورم_H_فليب_ترانسفورم_ابلي_يماج": "fvcore.transforms.transform.HFlipTransform.apply_image",
    "فكور_ترانسفورمس_ترانسفورم_H_فليب_ترانسفورم_ينفيرس": "fvcore.transforms.transform.HFlipTransform.inverse",
    "فكور_ترانسفورمس_ترانسفورم_V_فليب_ترانسفورم": "fvcore.transforms.transform.VFlipTransform",
    "فكور_ترانسفورمس_ترانسفورم_V_فليب_ترانسفورم_ابلي_كوردس": "fvcore.transforms.transform.VFlipTransform.apply_coords",
    "فكور_ترانسفورمس_ترانسفورم_V_فليب_ترانسفورم_ابلي_يماج": "fvcore.transforms.transform.VFlipTransform.apply_image",
    "فكور_ترانسفورمس_ترانسفورم_V_فليب_ترانسفورم_ينفيرس": "fvcore.transforms.transform.VFlipTransform.inverse",
    "فكور_ترانسفورمس_ترانسفورم_بليند_ترانسفورم": "fvcore.transforms.transform.BlendTransform",
    "فكور_ترانسفورمس_ترانسفورم_بليند_ترانسفورم_ابلي_سيجمينتاتيون": "fvcore.transforms.transform.BlendTransform.apply_segmentation",
    "فكور_ترانسفورمس_ترانسفورم_بليند_ترانسفورم_ابلي_كوردس": "fvcore.transforms.transform.BlendTransform.apply_coords",
    "فكور_ترانسفورمس_ترانسفورم_بليند_ترانسفورم_ابلي_يماج": "fvcore.transforms.transform.BlendTransform.apply_image",
    "فكور_ترانسفورمس_ترانسفورم_بليند_ترانسفورم_ينفيرس": "fvcore.transforms.transform.BlendTransform.inverse",
    "فكور_ترانسفورمس_ترانسفورم_ترانسفورم": "fvcore.transforms.transform.Transform",
    "فكور_ترانسفورمس_ترانسفورم_ترانسفورم_ابلي_بوكس": "fvcore.transforms.transform.Transform.apply_box",
    "فكور_ترانسفورمس_ترانسفورم_ترانسفورم_ابلي_بوليجونس": "fvcore.transforms.transform.Transform.apply_polygons",
    "فكور_ترانسفورمس_ترانسفورم_ترانسفورم_ابلي_سيجمينتاتيون": "fvcore.transforms.transform.Transform.apply_segmentation",
    "فكور_ترانسفورمس_ترانسفورم_ترانسفورم_ابلي_كوردس": "fvcore.transforms.transform.Transform.apply_coords",
    "فكور_ترانسفورمس_ترانسفورم_ترانسفورم_ابلي_يماج": "fvcore.transforms.transform.Transform.apply_image",
    "فكور_ترانسفورمس_ترانسفورم_ترانسفورم_ريجيستير_نوع": "fvcore.transforms.transform.Transform.register_type",
    "فكور_ترانسفورمس_ترانسفورم_ترانسفورم_قائمة": "fvcore.transforms.transform.TransformList",
    "فكور_ترانسفورمس_ترانسفورم_ترانسفورم_قائمة_ابلي_كوردس": "fvcore.transforms.transform.TransformList.apply_coords",
    "فكور_ترانسفورمس_ترانسفورم_ترانسفورم_قائمة_ابلي_يماج": "fvcore.transforms.transform.TransformList.apply_image",
    "فكور_ترانسفورمس_ترانسفورم_ترانسفورم_قائمة_ينفيرس": "fvcore.transforms.transform.TransformList.inverse",
    "فكور_ترانسفورمس_ترانسفورم_ترانسفورم_ينفيرس": "fvcore.transforms.transform.Transform.inverse",
    "فكور_ترانسفورمس_ترانسفورم_جريد_عينة_ترانسفورم": "fvcore.transforms.transform.GridSampleTransform",
    "فكور_ترانسفورمس_ترانسفورم_جريد_عينة_ترانسفورم_ابلي_سيجمينتاتيون": "fvcore.transforms.transform.GridSampleTransform.apply_segmentation",
    "فكور_ترانسفورمس_ترانسفورم_جريد_عينة_ترانسفورم_ابلي_كوردس": "fvcore.transforms.transform.GridSampleTransform.apply_coords",
    "فكور_ترانسفورمس_ترانسفورم_جريد_عينة_ترانسفورم_ابلي_يماج": "fvcore.transforms.transform.GridSampleTransform.apply_image",
    "فكور_ترانسفورمس_ترانسفورم_حشو_ترانسفورم": "fvcore.transforms.transform.PadTransform",
    "فكور_ترانسفورمس_ترانسفورم_حشو_ترانسفورم_ابلي_سيجمينتاتيون": "fvcore.transforms.transform.PadTransform.apply_segmentation",
    "فكور_ترانسفورمس_ترانسفورم_حشو_ترانسفورم_ابلي_كوردس": "fvcore.transforms.transform.PadTransform.apply_coords",
    "فكور_ترانسفورمس_ترانسفورم_حشو_ترانسفورم_ابلي_يماج": "fvcore.transforms.transform.PadTransform.apply_image",
    "فكور_ترانسفورمس_ترانسفورم_حشو_ترانسفورم_ينفيرس": "fvcore.transforms.transform.PadTransform.inverse",
    "فكور_ترانسفورمس_ترانسفورم_سكال_ترانسفورم": "fvcore.transforms.transform.ScaleTransform",
    "فكور_ترانسفورمس_ترانسفورم_سكال_ترانسفورم_ابلي_سيجمينتاتيون": "fvcore.transforms.transform.ScaleTransform.apply_segmentation",
    "فكور_ترانسفورمس_ترانسفورم_سكال_ترانسفورم_ابلي_كوردس": "fvcore.transforms.transform.ScaleTransform.apply_coords",
    "فكور_ترانسفورمس_ترانسفورم_سكال_ترانسفورم_ابلي_يماج": "fvcore.transforms.transform.ScaleTransform.apply_image",
    "فكور_ترانسفورمس_ترانسفورم_سكال_ترانسفورم_ينفيرس": "fvcore.transforms.transform.ScaleTransform.inverse",
    "فكور_ترانسفورمس_ترانسفورم_كروب_ترانسفورم": "fvcore.transforms.transform.CropTransform",
    "فكور_ترانسفورمس_ترانسفورم_كروب_ترانسفورم_ابلي_بوليجونس": "fvcore.transforms.transform.CropTransform.apply_polygons",
    "فكور_ترانسفورمس_ترانسفورم_كروب_ترانسفورم_ابلي_كوردس": "fvcore.transforms.transform.CropTransform.apply_coords",
    "فكور_ترانسفورمس_ترانسفورم_كروب_ترانسفورم_ابلي_يماج": "fvcore.transforms.transform.CropTransform.apply_image",
    "فكور_ترانسفورمس_ترانسفورم_كروب_ترانسفورم_ينفيرس": "fvcore.transforms.transform.CropTransform.inverse",
    "فكور_ترانسفورمس_ترانسفورم_نو_وب_ترانسفورم": "fvcore.transforms.transform.NoOpTransform",
    "فكور_ترانسفورمس_ترانسفورم_نو_وب_ترانسفورم_ابلي_كوردس": "fvcore.transforms.transform.NoOpTransform.apply_coords",
    "فكور_ترانسفورمس_ترانسفورم_نو_وب_ترانسفورم_ابلي_يماج": "fvcore.transforms.transform.NoOpTransform.apply_image",
    "فكور_ترانسفورمس_ترانسفورم_نو_وب_ترانسفورم_ينفيرس": "fvcore.transforms.transform.NoOpTransform.inverse",
    "فكور_ترانسفورمس_ترانسفورم_وتيل_إلى_عشري_تينسور": "fvcore.transforms.transform_util.to_float_tensor",
    "فكور_ترانسفورمس_ترانسفورم_وتيل_إلى_نومبي": "fvcore.transforms.transform_util.to_numpy",
    "فكور_كومون_إعداد_كفج_نود": "fvcore.common.config.CfgNode",
    "فكور_كومون_إعداد_كفج_نود_حمّل_يامل_ويث_أساس": "fvcore.common.config.CfgNode.load_yaml_with_base",
    "فكور_كومون_إعداد_كفج_نود_ميرج_فروم_قائمة": "fvcore.common.config.CfgNode.merge_from_list",
    "فكور_كومون_إعداد_كفج_نود_ميرج_فروم_ملف": "fvcore.common.config.CfgNode.merge_from_file",
    "فكور_كومون_إعداد_كفج_نود_ميرج_فروم_وثير_كفج": "fvcore.common.config.CfgNode.merge_from_other_cfg",
    "فكور_كومون_بارام_ستشيدولير_أسّي_بارام_ستشيدولير": "fvcore.common.param_scheduler.ExponentialParamScheduler",
    "فكور_كومون_بارام_ستشيدولير_بارام_ستشيدولير": "fvcore.common.param_scheduler.ParamScheduler",
    "فكور_كومون_بارام_ستشيدولير_ستيب_بارام_ستشيدولير": "fvcore.common.param_scheduler.StepParamScheduler",
    "فكور_كومون_بارام_ستشيدولير_ستيب_ويث_ثابت_جاما_بارام_ستشيدولير": "fvcore.common.param_scheduler.StepWithFixedGammaParamScheduler",
    "فكور_كومون_بارام_ستشيدولير_كثير_حدود_ديكي_بارام_ستشيدولير": "fvcore.common.param_scheduler.PolynomialDecayParamScheduler",
    "فكور_كومون_بارام_ستشيدولير_كوسين_بارام_ستشيدولير": "fvcore.common.param_scheduler.CosineParamScheduler",
    "فكور_كومون_بارام_ستشيدولير_كومبوسيت_بارام_ستشيدولير": "fvcore.common.param_scheduler.CompositeParamScheduler",
    "فكور_كومون_بارام_ستشيدولير_كونستانت_بارام_ستشيدولير": "fvcore.common.param_scheduler.ConstantParamScheduler",
    "فكور_كومون_بارام_ستشيدولير_لينير_بارام_ستشيدولير": "fvcore.common.param_scheduler.LinearParamScheduler",
    "فكور_كومون_بارام_ستشيدولير_مولتي_ستيب_بارام_ستشيدولير": "fvcore.common.param_scheduler.MultiStepParamScheduler",
    "فكور_كومون_بينتشمارك_بينتشمارك": "fvcore.common.benchmark.benchmark",
    "فكور_كومون_بينتشمارك_تيميت": "fvcore.common.benchmark.timeit",
    "فكور_كومون_تشيكبوينت_بيريوديك_تشيكبوينتير": "fvcore.common.checkpoint.PeriodicCheckpointer",
    "فكور_كومون_تشيكبوينت_بيريوديك_تشيكبوينتير_ساف": "fvcore.common.checkpoint.PeriodicCheckpointer.save",
    "فكور_كومون_تشيكبوينت_بيريوديك_تشيكبوينتير_ستيب": "fvcore.common.checkpoint.PeriodicCheckpointer.step",
    "فكور_كومون_تشيكبوينت_تشيكبوينتير": "fvcore.common.checkpoint.Checkpointer",
    "فكور_كومون_تشيكبوينت_تشيكبوينتير_أضف_تشيكبوينتابل": "fvcore.common.checkpoint.Checkpointer.add_checkpointable",
    "فكور_كومون_تشيكبوينت_تشيكبوينتير_تاج_آخر_تشيكبوينت": "fvcore.common.checkpoint.Checkpointer.tag_last_checkpoint",
    "فكور_كومون_تشيكبوينت_تشيكبوينتير_جلب_تشيكبوينت_ملف": "fvcore.common.checkpoint.Checkpointer.get_checkpoint_file",
    "فكور_كومون_تشيكبوينت_تشيكبوينتير_جلب_كل_تشيكبوينت_فيليس": "fvcore.common.checkpoint.Checkpointer.get_all_checkpoint_files",
    "فكور_كومون_تشيكبوينت_تشيكبوينتير_حمّل": "fvcore.common.checkpoint.Checkpointer.load",
    "فكور_كومون_تشيكبوينت_تشيكبوينتير_ريسوم_ور_حمّل": "fvcore.common.checkpoint.Checkpointer.resume_or_load",
    "فكور_كومون_تشيكبوينت_تشيكبوينتير_ساف": "fvcore.common.checkpoint.Checkpointer.save",
    "فكور_كومون_تشيكبوينت_تشيكبوينتير_يملك_تشيكبوينت": "fvcore.common.checkpoint.Checkpointer.has_checkpoint",
    "فكور_كومون_تشيكبوينت_جلب_ميسينج_باراميتيرس_ميساج": "fvcore.common.checkpoint.get_missing_parameters_message",
    "فكور_كومون_تشيكبوينت_جلب_ونيكسبيكتيد_باراميتيرس_ميساج": "fvcore.common.checkpoint.get_unexpected_parameters_message",
    "فكور_كومون_تيمير_تيمير": "fvcore.common.timer.Timer",
    "فكور_كومون_تيمير_تيمير_افج_ثوانٍ": "fvcore.common.timer.Timer.avg_seconds",
    "فكور_كومون_تيمير_تيمير_باوس": "fvcore.common.timer.Timer.pause",
    "فكور_كومون_تيمير_تيمير_ثوانٍ": "fvcore.common.timer.Timer.seconds",
    "فكور_كومون_تيمير_تيمير_ريسوم": "fvcore.common.timer.Timer.resume",
    "فكور_كومون_تيمير_تيمير_ريسيت": "fvcore.common.timer.Timer.reset",
    "فكور_كومون_تيمير_تيمير_هل_باوسيد": "fvcore.common.timer.Timer.is_paused",
    "فكور_كومون_ريجيستري_ريجيستري": "fvcore.common.registry.Registry",
    "فكور_كومون_ريجيستري_ريجيستري_جلب": "fvcore.common.registry.Registry.get",
    "فكور_كومون_ريجيستري_ريجيستري_ريجيستير": "fvcore.common.registry.Registry.register",
    "فكور_كومون_ملف_يو_جلب_ذاكرة_مؤقتة_دير": "fvcore.common.file_io.get_cache_dir",
    "فكور_كومون_هيستوري_بوفير_هيستوري_بوفير": "fvcore.common.history_buffer.HistoryBuffer",
    "فكور_كومون_هيستوري_بوفير_هيستوري_بوفير_افج": "fvcore.common.history_buffer.HistoryBuffer.avg",
    "فكور_كومون_هيستوري_بوفير_هيستوري_بوفير_جلوبال_افج": "fvcore.common.history_buffer.HistoryBuffer.global_avg",
    "فكور_كومون_هيستوري_بوفير_هيستوري_بوفير_حدّث": "fvcore.common.history_buffer.HistoryBuffer.update",
    "فكور_كومون_هيستوري_بوفير_هيستوري_بوفير_قيم": "fvcore.common.history_buffer.HistoryBuffer.values",
    "فكور_كومون_هيستوري_بوفير_هيستوري_بوفير_لاتيست": "fvcore.common.history_buffer.HistoryBuffer.latest",
    "فكور_كومون_هيستوري_بوفير_هيستوري_بوفير_وسيط": "fvcore.common.history_buffer.HistoryBuffer.median",
    "فكور_ن_بريسيس_بن_جلب_بن_مودوليس": "fvcore.nn.precise_bn.get_bn_modules",
    "فكور_ن_بريسيس_بن_حدّث_بن_إحصاءات": "fvcore.nn.precise_bn.update_bn_stats",
    "فكور_ن_برينت_موديل_إحصاءات_فلوب_عدد_تابل": "fvcore.nn.print_model_statistics.flop_count_table",
    "فكور_ن_برينت_موديل_إحصاءات_فلوب_عدد_نص": "fvcore.nn.print_model_statistics.flop_count_str",
    "فكور_ن_جيت_اناليسيس_إحصاءات": "fvcore.nn.jit_analysis.Statistics",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس": "fvcore.nn.jit_analysis.JitModelAnalysis",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_إجمالي": "fvcore.nn.jit_analysis.JitModelAnalysis.total",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_امسح_وب_هاندليس": "fvcore.nn.jit_analysis.JitModelAnalysis.clear_op_handles",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_انسخ": "fvcore.nn.jit_analysis.JitModelAnalysis.copy",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_انسيستور_نمط": "fvcore.nn.jit_analysis.JitModelAnalysis.ancestor_mode",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_تراسير_وارنينجس": "fvcore.nn.jit_analysis.JitModelAnalysis.tracer_warnings",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_حسب_مودول": "fvcore.nn.jit_analysis.JitModelAnalysis.by_module",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_حسب_مودول_اند_وبيراتور": "fvcore.nn.jit_analysis.JitModelAnalysis.by_module_and_operator",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_حسب_وبيراتور": "fvcore.nn.jit_analysis.JitModelAnalysis.by_operator",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_ضبط_وب_هاندل": "fvcore.nn.jit_analysis.JitModelAnalysis.set_op_handle",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_كانونيكال_مودول_اسم": "fvcore.nn.jit_analysis.JitModelAnalysis.canonical_module_name",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_ونسوبورتيد_وبس": "fvcore.nn.jit_analysis.JitModelAnalysis.unsupported_ops",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_ونسوبورتيد_وبس_وارنينجس": "fvcore.nn.jit_analysis.JitModelAnalysis.unsupported_ops_warnings",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_ونكاليد_مودوليس": "fvcore.nn.jit_analysis.JitModelAnalysis.uncalled_modules",
    "فكور_ن_جيت_اناليسيس_جيت_موديل_اناليسيس_ونكاليد_مودوليس_وارنينجس": "fvcore.nn.jit_analysis.JitModelAnalysis.uncalled_modules_warnings",
    "فكور_ن_جيت_هاندليس_ادم_فلوب_جيت": "fvcore.nn.jit_handles.addmm_flop_jit",
    "فكور_ن_جيت_هاندليس_باتشنورم_فلوب_جيت": "fvcore.nn.jit_handles.batchnorm_flop_jit",
    "فكور_ن_جيت_هاندليس_بم_فلوب_جيت": "fvcore.nn.jit_handles.bmm_flop_jit",
    "فكور_ن_جيت_هاندليس_جلب_شاب": "fvcore.nn.jit_handles.get_shape",
    "فكور_ن_جيت_هاندليس_جينيريك_اكتيفاتيون_جيت": "fvcore.nn.jit_handles.generic_activation_jit",
    "فكور_ن_جيت_هاندليس_ضرب_مصفوفات_فلوب_جيت": "fvcore.nn.jit_handles.matmul_flop_jit",
    "فكور_ن_جيت_هاندليس_كونف_فلوب_جيت": "fvcore.nn.jit_handles.conv_flop_jit",
    "فكور_ن_جيت_هاندليس_كونف_فلوب_عدد": "fvcore.nn.jit_handles.conv_flop_count",
    "فكور_ن_جيت_هاندليس_لينير_فلوب_جيت": "fvcore.nn.jit_handles.linear_flop_jit",
    "فكور_ن_جيت_هاندليس_نورم_فلوب_كاونتير": "fvcore.nn.jit_handles.norm_flop_counter",
    "فكور_ن_جيت_هاندليس_يليمينتويس_فلوب_كاونتير": "fvcore.nn.jit_handles.elementwise_flop_counter",
    "فكور_ن_جيت_هاندليس_ينسوم_فلوب_جيت": "fvcore.nn.jit_handles.einsum_flop_jit",
    "فكور_ن_ديستريبوتيد_ديفيرينتيابل_كل_جاثير": "fvcore.nn.distributed.differentiable_all_gather",
    "فكور_ن_ديستريبوتيد_ديفيرينتيابل_كل_ريدوك": "fvcore.nn.distributed.differentiable_all_reduce",
    "فكور_ن_سكويز_يكسيتاتيون_تشانيل_سباتيال_سكويز_يكسيتاتيون": "fvcore.nn.squeeze_excitation.ChannelSpatialSqueezeExcitation",
    "فكور_ن_سكويز_يكسيتاتيون_تشانيل_سباتيال_سكويز_يكسيتاتيون_فوروارد": "fvcore.nn.squeeze_excitation.ChannelSpatialSqueezeExcitation.forward",
    "فكور_ن_سكويز_يكسيتاتيون_سباتيال_سكويز_يكسيتاتيون": "fvcore.nn.squeeze_excitation.SpatialSqueezeExcitation",
    "فكور_ن_سكويز_يكسيتاتيون_سباتيال_سكويز_يكسيتاتيون_فوروارد": "fvcore.nn.squeeze_excitation.SpatialSqueezeExcitation.forward",
    "فكور_ن_سكويز_يكسيتاتيون_سكويز_يكسيتاتيون": "fvcore.nn.squeeze_excitation.SqueezeExcitation",
    "فكور_ن_سكويز_يكسيتاتيون_سكويز_يكسيتاتيون_فوروارد": "fvcore.nn.squeeze_excitation.SqueezeExcitation.forward",
    "فكور_ن_فوكال_لوس_سيجمويد_فوكال_لوس": "fvcore.nn.focal_loss.sigmoid_focal_loss",
    "فكور_ن_فوكال_لوس_سيجمويد_فوكال_لوس_ستار": "fvcore.nn.focal_loss.sigmoid_focal_loss_star",
    "فكور_ن_ويغت_ينيت_ك_2_كسافير_فيل": "fvcore.nn.weight_init.c2_xavier_fill",
    "فكور_ن_ويغت_ينيت_ك_2_مسرا_فيل": "fvcore.nn.weight_init.c2_msra_fill",
}

FVCORE_CONSTS = {
    "فكور_كومون_إعداد_BASE_KEY": "fvcore.common.config.BASE_KEY",
    "فكور_كومون_بارام_ستشيدولير_بارام_ستشيدولير_WHERE_يبسيلون": "fvcore.common.param_scheduler.ParamScheduler.WHERE_EPSILON",
}

IMPORT_MODULES = ['fvcore', 'fvcore.common.benchmark', 'fvcore.common.checkpoint', 'fvcore.common.config', 'fvcore.common.file_io', 'fvcore.common.history_buffer', 'fvcore.common.param_scheduler', 'fvcore.common.registry', 'fvcore.common.timer', 'fvcore.nn.activation_count', 'fvcore.nn.distributed', 'fvcore.nn.flop_count', 'fvcore.nn.focal_loss', 'fvcore.nn.giou_loss', 'fvcore.nn.jit_analysis', 'fvcore.nn.jit_handles', 'fvcore.nn.parameter_count', 'fvcore.nn.precise_bn', 'fvcore.nn.print_model_statistics', 'fvcore.nn.smooth_l1_loss', 'fvcore.nn.squeeze_excitation', 'fvcore.nn.weight_init', 'fvcore.transforms.transform', 'fvcore.transforms.transform_util']
IMPORT_CHECK = r"(?<![\w.])(?:fvcore)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FVCORE_HELP = [
    "# fvcore - مكتبة fvcore للغة APL",
]

_FVCORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fvcore_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FVCORE_CONSTS:
        return FVCORE_CONSTS[word]
    if word in FVCORE_FUNCS:
        return FVCORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FVCORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FVCORE_TOKEN.sub(_fvcore_replace, text)
