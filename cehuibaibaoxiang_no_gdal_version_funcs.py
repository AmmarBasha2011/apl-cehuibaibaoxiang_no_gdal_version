"""مولّد تلقائياً — مكتبة cehuibaibaoxiang_no_gdal_version لـ APL.

مكتبة cehuibaibaoxiang للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cehuibaibaoxiang، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CEHUIBAIBAOXIANG_NO_GDAL_VERSION_FUNCS = {
    "سيهويبيباوكسيانج_DEM_جينيراتور": "cehuibaibaoxiang.DEMGenerator",
    "سيهويبيباوكسيانج_DEM_جينيراتور_جينيرات_ديم": "cehuibaibaoxiang.DEMGenerator.generate_dem",
    "سيهويبيباوكسيانج_DEM_جينيراتور_حمّل_كسف_بيانات": "cehuibaibaoxiang.DEMGenerator.load_csv_data",
    "سيهويبيباوكسيانج_LOG_ديتيكتور": "cehuibaibaoxiang.LOGDetector",
    "سيهويبيباوكسيانج_LOG_ديتيكتور_بيجك": "cehuibaibaoxiang.LOGDetector.byjc",
    "سيهويبيباوكسيانج_LOG_ديتيكتور_جسلبلس": "cehuibaibaoxiang.LOGDetector.gslpls",
    "سيهويبيباوكسيانج_LOG_ديتيكتور_ديتيكت": "cehuibaibaoxiang.LOGDetector.detect",
    "سيهويبيباوكسيانج_ابسولوت_ورينتاتيون": "cehuibaibaoxiang.AbsoluteOrientation",
    "سيهويبيباوكسيانج_ابسولوت_ورينتاتيون_كالكولات_ابسولوت_ورينتاتيون": "cehuibaibaoxiang.AbsoluteOrientation.calculate_absolute_orientation",
    "سيهويبيباوكسيانج_اسبيكت_كالكولاتور": "cehuibaibaoxiang.AspectCalculator",
    "سيهويبيباوكسيانج_اسبيكت_كالكولاتور_حمّل_ديم_بيانات": "cehuibaibaoxiang.AspectCalculator.load_dem_data",
    "سيهويبيباوكسيانج_اسبيكت_كالكولاتور_كالكولات_اسبيكت": "cehuibaibaoxiang.AspectCalculator.calculate_aspect",
    "سيهويبيباوكسيانج_انجل_تقاطع": "cehuibaibaoxiang.AngleIntersection",
    "سيهويبيباوكسيانج_انجل_تقاطع_كالكولات": "cehuibaibaoxiang.AngleIntersection.calculate",
    "سيهويبيباوكسيانج_باكوارد_ينتيرسيكتيونسيليانجكسوي": "cehuibaibaoxiang.BackwardIntersectionceliangxue",
    "سيهويبيباوكسيانج_باكوارد_ينتيرسيكتيونسيليانجكسوي_كالكولات": "cehuibaibaoxiang.BackwardIntersectionceliangxue.calculate",
    "سيهويبيباوكسيانج_باكوارد_ينتيرسيكتيونسيليانجكسوي_كالكولات_انجل": "cehuibaibaoxiang.BackwardIntersectionceliangxue.calculate_angle",
    "سيهويبيباوكسيانج_باكوارد_ينتيرسيكتيونسيليانجكسوي_كالكولات_ديستانك": "cehuibaibaoxiang.BackwardIntersectionceliangxue.calculate_distance",
    "سيهويبيباوكسيانج_باكوارد_ينتيرسيكتيونشينج": "cehuibaibaoxiang.BackwardIntersectionsheying",
    "سيهويبيباوكسيانج_باكوارد_ينتيرسيكتيونشينج_اقرأ_كونترول_بوينتس": "cehuibaibaoxiang.BackwardIntersectionsheying.read_control_points",
    "سيهويبيباوكسيانج_باكوارد_ينتيرسيكتيونشينج_تشيك_كولينير": "cehuibaibaoxiang.BackwardIntersectionsheying.check_colinear",
    "سيهويبيباوكسيانج_باكوارد_ينتيرسيكتيونشينج_ديسبلي_باكوارد_تقاطع_ريسولتس": "cehuibaibaoxiang.BackwardIntersectionsheying.display_backward_intersection_results",
    "سيهويبيباوكسيانج_باكوارد_ينتيرسيكتيونشينج_كالكولات": "cehuibaibaoxiang.BackwardIntersectionsheying.calculate",
    "سيهويبيباوكسيانج_بيرفورمانك_كومباراتور": "cehuibaibaoxiang.PerformanceComparator",
    "سيهويبيباوكسيانج_بيرفورمانك_كومباراتور_دوج_ترانسفورم": "cehuibaibaoxiang.PerformanceComparator.dog_transform",
    "سيهويبيباوكسيانج_بيرفورمانك_كومباراتور_سجل_ترانسفورم": "cehuibaibaoxiang.PerformanceComparator.log_transform",
    "سيهويبيباوكسيانج_بيرفورمانك_كومباراتور_سكجسجز": "cehuibaibaoxiang.PerformanceComparator.scgsjz",
    "سيهويبيباوكسيانج_بيرفورمانك_كومباراتور_كومبار": "cehuibaibaoxiang.PerformanceComparator.compare",
    "سيهويبيباوكسيانج_جاوس_فوروارد": "cehuibaibaoxiang.GaussForward",
    "سيهويبيباوكسيانج_جاوس_فوروارد_دمس_إلى_ديسيمال": "cehuibaibaoxiang.GaussForward.dms_to_decimal",
    "سيهويبيباوكسيانج_جاوس_فوروارد_ديسيمال_إلى_دمس": "cehuibaibaoxiang.GaussForward.decimal_to_dms",
    "سيهويبيباوكسيانج_جاوس_فوروارد_فوروارد_جاوس": "cehuibaibaoxiang.GaussForward.forward_gauss",
    "سيهويبيباوكسيانج_جاوس_فوروارد_كالكولات_جاوس_باراميتيرس": "cehuibaibaoxiang.GaussForward.calculate_gauss_parameters",
    "سيهويبيباوكسيانج_جاوس_ينفيرس": "cehuibaibaoxiang.GaussInverse",
    "سيهويبيباوكسيانج_جاوس_ينفيرس_كالكولات_جاوس_باراميتيرس": "cehuibaibaoxiang.GaussInverse.calculate_gauss_parameters",
    "سيهويبيباوكسيانج_جاوس_ينفيرس_ينفيرس_جاوس": "cehuibaibaoxiang.GaussInverse.inverse_gauss",
    "سيهويبيباوكسيانج_دوانميانجيسوان": "cehuibaibaoxiang.duanmianjisuan",
    "سيهويبيباوكسيانج_دوانميانجيسوان_اقرأ_بروفيل_بيانات": "cehuibaibaoxiang.duanmianjisuan.read_profile_data",
    "سيهويبيباوكسيانج_دوانميانجيسوان_ديسبلي_ريسولتس": "cehuibaibaoxiang.duanmianjisuan.display_results",
    "سيهويبيباوكسيانج_دوانميانجيسوان_كالكولات_بيرينج": "cehuibaibaoxiang.duanmianjisuan.calculate_bearing",
    "سيهويبيباوكسيانج_دوانميانجيسوان_كالكولات_ترابيزويدال_اري": "cehuibaibaoxiang.duanmianjisuan.calculate_trapezoidal_area",
    "سيهويبيباوكسيانج_دوانميانجيسوان_كالكولات_ديستانك": "cehuibaibaoxiang.duanmianjisuan.calculate_distance",
    "سيهويبيباوكسيانج_دوانميانجيسوان_يدو_ينتيربولاتيون": "cehuibaibaoxiang.duanmianjisuan.idw_interpolation",
    "سيهويبيباوكسيانج_دوانميانجيسوان_ينتيربولات_بوينتس": "cehuibaibaoxiang.duanmianjisuan.interpolate_points",
    "سيهويبيباوكسيانج_دوانميانجيسوان_ينتيربولات_بيربينديكولار_سيكتيون": "cehuibaibaoxiang.duanmianjisuan.interpolate_perpendicular_section",
    "سيهويبيباوكسيانج_ديلاوني_تريانجولاتور": "cehuibaibaoxiang.DelaunayTriangulator",
    "سيهويبيباوكسيانج_ديلاوني_تريانجولاتور_تريانجولات": "cehuibaibaoxiang.DelaunayTriangulator.triangulate",
    "سيهويبيباوكسيانج_ديلاوني_تريانجولاتور_ديسبلي_تريانجولاتيون": "cehuibaibaoxiang.DelaunayTriangulator.display_triangulation",
    "سيهويبيباوكسيانج_دينويسينج": "cehuibaibaoxiang.Denoising",
    "سيهويبيباوكسيانج_دينويسينج_اقرأ_بوينت_كلاود_بيانات": "cehuibaibaoxiang.Denoising.read_point_cloud_data",
    "سيهويبيباوكسيانج_دينويسينج_ديسبلي_دينويسينج_ريسولتس": "cehuibaibaoxiang.Denoising.display_denoising_results",
    "سيهويبيباوكسيانج_دينويسينج_ستاتيستيكال_اوتلير_صفّي": "cehuibaibaoxiang.Denoising.statistical_outlier_filter",
    "سيهويبيباوكسيانج_رانساك": "cehuibaibaoxiang.RANSAC",
    "سيهويبيباوكسيانج_رانساك_اقرأ_رانساك_بيانات": "cehuibaibaoxiang.RANSAC.read_ransac_data",
    "سيهويبيباوكسيانج_رانساك_ديسبلي_رانساك_ريسولتس": "cehuibaibaoxiang.RANSAC.display_ransac_results",
    "سيهويبيباوكسيانج_رانساك_فيت": "cehuibaibaoxiang.RANSAC.fit",
    "سيهويبيباوكسيانج_ريلاتيف_ورينتاتيون": "cehuibaibaoxiang.RelativeOrientation",
    "سيهويبيباوكسيانج_ريلاتيف_ورينتاتيون_جلب_روتاتيون_ماتريكس": "cehuibaibaoxiang.RelativeOrientation.get_rotation_matrix",
    "سيهويبيباوكسيانج_ريلاتيف_ورينتاتيون_كالكولات_ريلاتيف_ورينتاتيون": "cehuibaibaoxiang.RelativeOrientation.calculate_relative_orientation",
    "سيهويبيباوكسيانج_سلوب_كالكولاتور": "cehuibaibaoxiang.SlopeCalculator",
    "سيهويبيباوكسيانج_سلوب_كالكولاتور_حمّل_ديم_بيانات": "cehuibaibaoxiang.SlopeCalculator.load_dem_data",
    "سيهويبيباوكسيانج_سلوب_كالكولاتور_كالكولات_سلوب": "cehuibaibaoxiang.SlopeCalculator.calculate_slope",
    "سيهويبيباوكسيانج_سيد_انجل_تقاطع": "cehuibaibaoxiang.SideAngleIntersection",
    "سيهويبيباوكسيانج_سيد_انجل_تقاطع_كالكولات": "cehuibaibaoxiang.SideAngleIntersection.calculate",
    "سيهويبيباوكسيانج_سيد_تقاطع": "cehuibaibaoxiang.SideIntersection",
    "سيهويبيباوكسيانج_سيد_تقاطع_كالكولات": "cehuibaibaoxiang.SideIntersection.calculate",
    "سيهويبيباوكسيانج_سيهويبيباوكسيانج": "cehuibaibaoxiang.cehuibaibaoxiang",
    "سيهويبيباوكسيانج_سيهويبيباوكسيانج_هيلب": "cehuibaibaoxiang.cehuibaibaoxiang.help",
    "سيهويبيباوكسيانج_طبّق_شيت_كالكولاتور": "cehuibaibaoxiang.MapSheetCalculator",
    "سيهويبيباوكسيانج_طبّق_شيت_كالكولاتور_اقرأ_مولتيبل_كورديناتيس": "cehuibaibaoxiang.MapSheetCalculator.read_multiple_coordinates",
    "سيهويبيباوكسيانج_طبّق_شيت_كالكولاتور_كالكولات_جديد_شيت_رقم": "cehuibaibaoxiang.MapSheetCalculator.calculate_new_sheet_number",
    "سيهويبيباوكسيانج_طبّق_شيت_كالكولاتور_كالكولات_مولتيبل_شيت_أرقام": "cehuibaibaoxiang.MapSheetCalculator.calculate_multiple_sheet_numbers",
    "سيهويبيباوكسيانج_طبّق_شيت_كالكولاتور_كالكولات_ولد_شيت_رقم": "cehuibaibaoxiang.MapSheetCalculator.calculate_old_sheet_number",
    "سيهويبيباوكسيانج_فوروارد_تقاطع": "cehuibaibaoxiang.ForwardIntersection",
    "سيهويبيباوكسيانج_فوروارد_تقاطع_كالكولات_فوروارد_تقاطع": "cehuibaibaoxiang.ForwardIntersection.calculate_forward_intersection",
    "سيهويبيباوكسيانج_فورونوي_دياجرام": "cehuibaibaoxiang.VoronoiDiagram",
    "سيهويبيباوكسيانج_فورونوي_دياجرام_اقرأ_فورونوي_بوينتس": "cehuibaibaoxiang.VoronoiDiagram.read_voronoi_points",
    "سيهويبيباوكسيانج_فورونوي_دياجرام_جينيرات_فورونوي": "cehuibaibaoxiang.VoronoiDiagram.generate_voronoi",
    "سيهويبيباوكسيانج_فورونوي_دياجرام_ديسبلي_فورونوي_دياجرام": "cehuibaibaoxiang.VoronoiDiagram.display_voronoi_diagram",
    "سيهويبيباوكسيانج_ماجنيتيك_فيلد_كالكولاتور": "cehuibaibaoxiang.MagneticFieldCalculator",
    "سيهويبيباوكسيانج_ماجنيتيك_فيلد_كالكولاتور_بلوت_B_أقصى_فس_N": "cehuibaibaoxiang.MagneticFieldCalculator.plot_B_max_vs_N",
    "سيهويبيباوكسيانج_ماجنيتيك_فيلد_كالكولاتور_بلوت_B_فس_كس": "cehuibaibaoxiang.MagneticFieldCalculator.plot_B_vs_x",
    "سيهويبيباوكسيانج_ماجنيتيك_فيلد_كالكولاتور_كالكولات_B": "cehuibaibaoxiang.MagneticFieldCalculator.calculate_B",
    "سيهويبيباوكسيانج_ماجنيتيك_فيلد_كالكولاتور_كالكولات_B_أقصى": "cehuibaibaoxiang.MagneticFieldCalculator.calculate_B_max",
    "سيهويبيباوكسيانج_نتيجة_اوتبوت": "cehuibaibaoxiang.ResultOutput",
    "سيهويبيباوكسيانج_نتيجة_اوتبوت_ساف_ريسولتس": "cehuibaibaoxiang.ResultOutput.save_results",
    "سيهويبيباوكسيانج_هاريس_كورنير_ديتيكتور": "cehuibaibaoxiang.HarrisCornerDetector",
    "سيهويبيباوكسيانج_هاريس_كورنير_ديتيكتور_بويلد_دوج_بيراميد": "cehuibaibaoxiang.HarrisCornerDetector.build_dog_pyramid",
    "سيهويبيباوكسيانج_هاريس_كورنير_ديتيكتور_ديتيكت": "cehuibaibaoxiang.HarrisCornerDetector.detect",
    "سيهويبيباوكسيانج_هاريس_كورنير_ديتيكتور_كورنير_ريسبونس": "cehuibaibaoxiang.HarrisCornerDetector.corner_response",
    "سيهويبيباوكسيانج_هاريس_كورنير_ديتيكتور_يكستراكت_كورنيرس": "cehuibaibaoxiang.HarrisCornerDetector.extract_corners",
    "سيهويبيباوكسيانج_هيستوجرام_كالكولاتور": "cehuibaibaoxiang.HistogramCalculator",
    "سيهويبيباوكسيانج_هيستوجرام_كالكولاتور_دراو_هيستوجرام": "cehuibaibaoxiang.HistogramCalculator.draw_histogram",
    "سيهويبيباوكسيانج_هيستوجرام_كالكولاتور_كالكولات_اند_دراو": "cehuibaibaoxiang.HistogramCalculator.calculate_and_draw",
    "سيهويبيباوكسيانج_هيستوجرام_كالكولاتور_كالكولات_هيستوجرام": "cehuibaibaoxiang.HistogramCalculator.calculate_histogram",
    "سيهويبيباوكسيانج_يغت_باراميتير_ترانسفورماتيون": "cehuibaibaoxiang.EightParameterTransformation",
    "سيهويبيباوكسيانج_يغت_باراميتير_ترانسفورماتيون_بلوت_ترانسفورميد_بوينتس": "cehuibaibaoxiang.EightParameterTransformation.plot_transformed_points",
    "سيهويبيباوكسيانج_يغت_باراميتير_ترانسفورماتيون_ترانسفورم_كورديناتيس": "cehuibaibaoxiang.EightParameterTransformation.transform_coordinates",
    "سيهويبيباوكسيانج_يغت_باراميتير_ترانسفورماتيون_تشيك": "cehuibaibaoxiang.EightParameterTransformation.check",
    "سيهويبيباوكسيانج_يغت_باراميتير_ترانسفورماتيون_جد_باراميتير": "cehuibaibaoxiang.EightParameterTransformation.find_parameter",
    "سيهويبيباوكسيانج_يغت_باراميتير_ترانسفورماتيون_جد_كوردينات": "cehuibaibaoxiang.EightParameterTransformation.find_Coordinate",
    "سيهويبيباوكسيانج_يغت_باراميتير_ترانسفورماتيون_حمّل_ماتريكس": "cehuibaibaoxiang.EightParameterTransformation.load_matrix",
    "سيهويبيباوكسيانج_يماج_ترانسفورمير": "cehuibaibaoxiang.ImageTransformer",
    "سيهويبيباوكسيانج_يماج_ترانسفورمير_بي_ترانسفورم": "cehuibaibaoxiang.ImageTransformer.py_transform",
    "سيهويبيباوكسيانج_يماج_ترانسفورمير_ترانسفورم": "cehuibaibaoxiang.ImageTransformer.transform",
    "سيهويبيباوكسيانج_يماج_ترانسفورمير_سف_ترانسفورم": "cehuibaibaoxiang.ImageTransformer.sf_transform",
    "سيهويبيباوكسيانج_يماج_ترانسفورمير_فس_ترانسفورم": "cehuibaibaoxiang.ImageTransformer.fs_transform",
    "سيهويبيباوكسيانج_يماج_ترانسفورمير_كسز_ترانسفورم": "cehuibaibaoxiang.ImageTransformer.xz_transform",
    "سيهويبيباوكسيانج_يماج_صفّي": "cehuibaibaoxiang.ImageFilter",
    "سيهويبيباوكسيانج_يماج_صفّي_ابلي_صفّي": "cehuibaibaoxiang.ImageFilter.apply_filter",
    "سيهويبيباوكسيانج_يماج_صفّي_جق_صفّي": "cehuibaibaoxiang.ImageFilter.jq_filter",
    "سيهويبيباوكسيانج_يماج_صفّي_جيز_صفّي": "cehuibaibaoxiang.ImageFilter.jyz_filter",
    "سيهويبيباوكسيانج_يماج_صفّي_ز_صفّي": "cehuibaibaoxiang.ImageFilter.zz_filter",
    "سيهويبيباوكسيانج_يماج_صفّي_كف_صفّي": "cehuibaibaoxiang.ImageFilter.cf_filter",
    "سيهويبيباوكسيانج_ينتيريور_ورينتاتيون": "cehuibaibaoxiang.InteriorOrientation",
    "سيهويبيباوكسيانج_ينتيريور_ورينتاتيون_بيكسيل_إلى_يماج": "cehuibaibaoxiang.InteriorOrientation.pixel_to_image",
    "سيهويبيباوكسيانج_ينتيريور_ورينتاتيون_كالكولات_ينتيريور_ورينتاتيون": "cehuibaibaoxiang.InteriorOrientation.calculate_interior_orientation",
}

CEHUIBAIBAOXIANG_NO_GDAL_VERSION_CONSTS = {
}

IMPORT_MODULES = ['cehuibaibaoxiang']
IMPORT_CHECK = r"(?<![\w.])(?:cehuibaibaoxiang)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CEHUIBAIBAOXIANG_NO_GDAL_VERSION_HELP = [
    "# cehuibaibaoxiang_no_gdal_version - مكتبة cehuibaibaoxiang للغة APL",
]

_CEHUIBAIBAOXIANG_NO_GDAL_VERSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cehuibaibaoxiang_no_gdal_version_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CEHUIBAIBAOXIANG_NO_GDAL_VERSION_CONSTS:
        return CEHUIBAIBAOXIANG_NO_GDAL_VERSION_CONSTS[word]
    if word in CEHUIBAIBAOXIANG_NO_GDAL_VERSION_FUNCS:
        return CEHUIBAIBAOXIANG_NO_GDAL_VERSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CEHUIBAIBAOXIANG_NO_GDAL_VERSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CEHUIBAIBAOXIANG_NO_GDAL_VERSION_TOKEN.sub(_cehuibaibaoxiang_no_gdal_version_replace, text)
