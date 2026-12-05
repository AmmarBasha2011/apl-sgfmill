"""مولّد تلقائياً — مكتبة sgfmill لـ APL.

مكتبة sgfmill للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sgfmill، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SGFMILL_FUNCS = {
    "سجفميل_اسي_بوردس_ريندير_بورد": "sgfmill.ascii_boards.render_board",
    "سجفميل_اسي_بوردس_ريندير_جريد": "sgfmill.ascii_boards.render_grid",
    "سجفميل_اسي_بوردس_ينتيربريت_دياجرام": "sgfmill.ascii_boards.interpret_diagram",
    "سجفميل_بوردس_بورد": "sgfmill.boards.Board",
    "سجفميل_بوردس_بورد_ابلي_سيتوب": "sgfmill.boards.Board.apply_setup",
    "سجفميل_بوردس_بورد_اري_سكور": "sgfmill.boards.Board.area_score",
    "سجفميل_بوردس_بورد_انسخ": "sgfmill.boards.Board.copy",
    "سجفميل_بوردس_بورد_بلي": "sgfmill.boards.Board.play",
    "سجفميل_بوردس_بورد_جلب": "sgfmill.boards.Board.get",
    "سجفميل_بوردس_بورد_قائمة_وكوبيد_بوينتس": "sgfmill.boards.Board.list_occupied_points",
    "سجفميل_بوردس_بورد_هل_يمبتي": "sgfmill.boards.Board.is_empty",
    "سجفميل_سجف_بروبيرتيس_بروبيرتي_نوع": "sgfmill.sgf_properties.Property_type",
    "سجفميل_سجف_بروبيرتيس_بريسينتير": "sgfmill.sgf_properties.Presenter",
    "سجفميل_سجف_بروبيرتيس_بريسينتير_جلب_بروبيرتي_نوع": "sgfmill.sgf_properties.Presenter.get_property_type",
    "سجفميل_سجف_بروبيرتيس_بريسينتير_ديريجيستير_بروبيرتي": "sgfmill.sgf_properties.Presenter.deregister_property",
    "سجفميل_سجف_بروبيرتيس_بريسينتير_ريجيستير_بروبيرتي": "sgfmill.sgf_properties.Presenter.register_property",
    "سجفميل_سجف_بروبيرتيس_بريسينتير_سيرياليس": "sgfmill.sgf_properties.Presenter.serialise",
    "سجفميل_سجف_بروبيرتيس_بريسينتير_سيرياليس_اس_نوع": "sgfmill.sgf_properties.Presenter.serialise_as_type",
    "سجفميل_سجف_بروبيرتيس_بريسينتير_ضبط_بريفات_بروبيرتي_نوع": "sgfmill.sgf_properties.Presenter.set_private_property_type",
    "سجفميل_سجف_بروبيرتيس_بريسينتير_ينتيربريت": "sgfmill.sgf_properties.Presenter.interpret",
    "سجفميل_سجف_بروبيرتيس_بريسينتير_ينتيربريت_اس_نوع": "sgfmill.sgf_properties.Presenter.interpret_as_type",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_AP": "sgfmill.sgf_properties.serialise_AP",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_ARLN_قائمة": "sgfmill.sgf_properties.serialise_ARLN_list",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_FG": "sgfmill.sgf_properties.serialise_FG",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_LB_قائمة": "sgfmill.sgf_properties.serialise_LB_list",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_بوينت": "sgfmill.sgf_properties.serialise_point",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_بوينت_قائمة": "sgfmill.sgf_properties.serialise_point_list",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_جو_بوينت": "sgfmill.sgf_properties.serialise_go_point",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_داوبل": "sgfmill.sgf_properties.serialise_double",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_رقم": "sgfmill.sgf_properties.serialise_number",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_ريل": "sgfmill.sgf_properties.serialise_real",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_سيمبليتيكست": "sgfmill.sgf_properties.serialise_simpletext",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_كولاور": "sgfmill.sgf_properties.serialise_colour",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_لاشيء": "sgfmill.sgf_properties.serialise_none",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_موف": "sgfmill.sgf_properties.serialise_move",
    "سجفميل_سجف_بروبيرتيس_سيرياليس_نص": "sgfmill.sgf_properties.serialise_text",
    "سجفميل_سجف_بروبيرتيس_نورماليس_تشارسيت_اسم": "sgfmill.sgf_properties.normalise_charset_name",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_AP": "sgfmill.sgf_properties.interpret_AP",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_ARLN_قائمة": "sgfmill.sgf_properties.interpret_ARLN_list",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_FG": "sgfmill.sgf_properties.interpret_FG",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_LB_قائمة": "sgfmill.sgf_properties.interpret_LB_list",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_بوينت": "sgfmill.sgf_properties.interpret_point",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_بوينت_قائمة": "sgfmill.sgf_properties.interpret_point_list",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_جو_بوينت": "sgfmill.sgf_properties.interpret_go_point",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_داوبل": "sgfmill.sgf_properties.interpret_double",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_رقم": "sgfmill.sgf_properties.interpret_number",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_ريل": "sgfmill.sgf_properties.interpret_real",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_سيمبليتيكست": "sgfmill.sgf_properties.interpret_simpletext",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_كولاور": "sgfmill.sgf_properties.interpret_colour",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_لاشيء": "sgfmill.sgf_properties.interpret_none",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_موف": "sgfmill.sgf_properties.interpret_move",
    "سجفميل_سجف_بروبيرتيس_ينتيربريت_نص": "sgfmill.sgf_properties.interpret_text",
    "سجفميل_سجف_بورد_ينتيرفاك_ينتيرفاك_فور_جلب_سيتوب_اند_موفيس": "sgfmill.sgf_board_interface.Interface_for_get_setup_and_moves",
    "سجفميل_سجف_بورد_ينتيرفاك_ينتيرفاك_فور_جلب_سيتوب_اند_موفيس_ابلي_سيتوب": "sgfmill.sgf_board_interface.Interface_for_get_setup_and_moves.apply_setup",
    "سجفميل_سجف_بورد_ينتيرفاك_ينتيرفاك_فور_جلب_سيتوب_اند_موفيس_هل_يمبتي": "sgfmill.sgf_board_interface.Interface_for_get_setup_and_moves.is_empty",
    "سجفميل_سجف_بورد_ينتيرفاك_ينتيرفاك_فور_ضبط_ينيتيال_بوسيتيون": "sgfmill.sgf_board_interface.Interface_for_set_initial_position",
    "سجفميل_سجف_بورد_ينتيرفاك_ينتيرفاك_فور_ضبط_ينيتيال_بوسيتيون_قائمة_وكوبيد_بوينتس": "sgfmill.sgf_board_interface.Interface_for_set_initial_position.list_occupied_points",
    "سجفميل_سجف_تري_نود": "sgfmill.sgf.Tree_node",
    "سجفميل_سجف_تري_نود_احذف": "sgfmill.sgf.Tree_node.delete",
    "سجفميل_سجف_تري_نود_جد": "sgfmill.sgf.Tree_node.find",
    "سجفميل_سجف_تري_نود_جد_بروبيرتي": "sgfmill.sgf.Tree_node.find_property",
    "سجفميل_سجف_تري_نود_جديد_تشيلد": "sgfmill.sgf.Tree_node.new_child",
    "سجفميل_سجف_تري_نود_ريبارينت": "sgfmill.sgf.Tree_node.reparent",
    "سجفميل_سجف_تري_نود_فهرس": "sgfmill.sgf.Tree_node.index",
    "سجفميل_سجف_جرامار_بارس_سجف_جام": "sgfmill.sgf_grammar.parse_sgf_game",
    "سجفميل_سجف_جرامار_بارس_سجف_كوليكتيون": "sgfmill.sgf_grammar.parse_sgf_collection",
    "سجفميل_سجف_جرامار_بارس_كومبوس": "sgfmill.sgf_grammar.parse_compose",
    "سجفميل_سجف_جرامار_بلوك_فورمات": "sgfmill.sgf_grammar.block_format",
    "سجفميل_سجف_جرامار_توكينيس": "sgfmill.sgf_grammar.tokenise",
    "سجفميل_سجف_جرامار_سيرياليس_جام_تري": "sgfmill.sgf_grammar.serialise_game_tree",
    "سجفميل_سجف_جرامار_سيمبليتيكست_قيمة": "sgfmill.sgf_grammar.simpletext_value",
    "سجفميل_سجف_جرامار_كورس_جام_تري": "sgfmill.sgf_grammar.Coarse_game_tree",
    "سجفميل_سجف_جرامار_كومبوس": "sgfmill.sgf_grammar.compose",
    "سجفميل_سجف_جرامار_ماك_تري": "sgfmill.sgf_grammar.make_tree",
    "سجفميل_سجف_جرامار_ماك_كورس_جام_تري": "sgfmill.sgf_grammar.make_coarse_game_tree",
    "سجفميل_سجف_جرامار_مين_تسلسل_تكرار": "sgfmill.sgf_grammar.main_sequence_iter",
    "سجفميل_سجف_جرامار_نص_قيمة": "sgfmill.sgf_grammar.text_value",
    "سجفميل_سجف_جرامار_هل_فاليد_بروبيرتي_قيمة": "sgfmill.sgf_grammar.is_valid_property_value",
    "سجفميل_سجف_جرامار_هل_فاليد_بروبيرتي_يدينتيفير": "sgfmill.sgf_grammar.is_valid_property_identifier",
    "سجفميل_سجف_جرامار_يسكاب_نص": "sgfmill.sgf_grammar.escape_text",
    "سجفميل_سجف_سجف_جام": "sgfmill.sgf.Sgf_game",
    "سجفميل_سجف_سجف_جام_جلب_آخر_نود": "sgfmill.sgf.Sgf_game.get_last_node",
    "سجفميل_سجف_سجف_جام_جلب_بروبيرتي_بريسينتير": "sgfmill.sgf.Sgf_game.get_property_presenter",
    "سجفميل_سجف_سجف_جام_جلب_بلير_اسم": "sgfmill.sgf.Sgf_game.get_player_name",
    "سجفميل_سجف_سجف_جام_جلب_تسلسل_ابوف": "sgfmill.sgf.Sgf_game.get_sequence_above",
    "سجفميل_سجف_سجف_جام_جلب_تشارسيت": "sgfmill.sgf.Sgf_game.get_charset",
    "سجفميل_سجف_سجف_جام_جلب_حجم": "sgfmill.sgf.Sgf_game.get_size",
    "سجفميل_سجف_سجف_جام_جلب_روت": "sgfmill.sgf.Sgf_game.get_root",
    "سجفميل_سجف_سجف_جام_جلب_كومي": "sgfmill.sgf.Sgf_game.get_komi",
    "سجفميل_سجف_سجف_جام_جلب_مين_تسلسل": "sgfmill.sgf.Sgf_game.get_main_sequence",
    "سجفميل_سجف_سجف_جام_جلب_مين_تسلسل_بيلو": "sgfmill.sgf.Sgf_game.get_main_sequence_below",
    "سجفميل_سجف_سجف_جام_جلب_هانديكاب": "sgfmill.sgf.Sgf_game.get_handicap",
    "سجفميل_سجف_سجف_جام_جلب_وينير": "sgfmill.sgf.Sgf_game.get_winner",
    "سجفميل_سجف_سجف_جام_سيرياليس": "sgfmill.sgf.Sgf_game.serialise",
    "سجفميل_سجف_سجف_جام_ضبط_تاريخ": "sgfmill.sgf.Sgf_game.set_date",
    "سجفميل_سجف_سجف_جام_فروم_بايتات": "sgfmill.sgf.Sgf_game.from_bytes",
    "سجفميل_سجف_سجف_جام_فروم_كورس_جام_تري": "sgfmill.sgf.Sgf_game.from_coarse_game_tree",
    "سجفميل_سجف_سجف_جام_فروم_نص": "sgfmill.sgf.Sgf_game.from_string",
    "سجفميل_سجف_سجف_جام_مدّد_مين_تسلسل": "sgfmill.sgf.Sgf_game.extend_main_sequence",
    "سجفميل_سجف_سجف_جام_مين_تسلسل_تكرار": "sgfmill.sgf.Sgf_game.main_sequence_iter",
    "سجفميل_سجف_موفيس_جلب_سيتوب_اند_موفيس": "sgfmill.sgf_moves.get_setup_and_moves",
    "سجفميل_سجف_موفيس_ضبط_ينيتيال_بوسيتيون": "sgfmill.sgf_moves.set_initial_position",
    "سجفميل_سجف_موفيس_ينديكات_أول_بلير": "sgfmill.sgf_moves.indicate_first_player",
    "سجفميل_سجف_نود": "sgfmill.sgf.Node",
    "سجفميل_سجف_نود_أضف_كومينت_نص": "sgfmill.sgf.Node.add_comment_text",
    "سجفميل_سجف_نود_بروبيرتيس": "sgfmill.sgf.Node.properties",
    "سجفميل_سجف_نود_جلب": "sgfmill.sgf.Node.get",
    "سجفميل_سجف_نود_جلب_بريسينتير": "sgfmill.sgf.Node.get_presenter",
    "سجفميل_سجف_نود_جلب_حجم": "sgfmill.sgf.Node.get_size",
    "سجفميل_سجف_نود_جلب_راو": "sgfmill.sgf.Node.get_raw",
    "سجفميل_سجف_نود_جلب_راو_بروبيرتي_طبّق": "sgfmill.sgf.Node.get_raw_property_map",
    "سجفميل_سجف_نود_جلب_راو_قائمة": "sgfmill.sgf.Node.get_raw_list",
    "سجفميل_سجف_نود_جلب_راو_موف": "sgfmill.sgf.Node.get_raw_move",
    "سجفميل_سجف_نود_جلب_سيتوب_ستونيس": "sgfmill.sgf.Node.get_setup_stones",
    "سجفميل_سجف_نود_جلب_موف": "sgfmill.sgf.Node.get_move",
    "سجفميل_سجف_نود_جلب_ينكودينج": "sgfmill.sgf.Node.get_encoding",
    "سجفميل_سجف_نود_ضبط": "sgfmill.sgf.Node.set",
    "سجفميل_سجف_نود_ضبط_راو": "sgfmill.sgf.Node.set_raw",
    "سجفميل_سجف_نود_ضبط_راو_قائمة": "sgfmill.sgf.Node.set_raw_list",
    "سجفميل_سجف_نود_ضبط_سيتوب_ستونيس": "sgfmill.sgf.Node.set_setup_stones",
    "سجفميل_سجف_نود_ضبط_موف": "sgfmill.sgf.Node.set_move",
    "سجفميل_سجف_نود_ونسيت": "sgfmill.sgf.Node.unset",
    "سجفميل_سجف_نود_يملك_بروبيرتي": "sgfmill.sgf.Node.has_property",
    "سجفميل_سجف_نود_يملك_سيتوب_ستونيس": "sgfmill.sgf.Node.has_setup_stones",
    "سجفميل_كومون_فورمات_فيرتيكس": "sgfmill.common.format_vertex",
    "سجفميل_كومون_فورمات_فيرتيكس_قائمة": "sgfmill.common.format_vertex_list",
    "سجفميل_كومون_كولاور_اسم": "sgfmill.common.colour_name",
    "سجفميل_كومون_موف_فروم_فيرتيكس": "sgfmill.common.move_from_vertex",
    "سجفميل_كومون_وبونينت_من": "sgfmill.common.opponent_of",
}

SGFMILL_CONSTS = {
}

IMPORT_MODULES = ['sgfmill', 'sgfmill.ascii_boards', 'sgfmill.boards', 'sgfmill.common', 'sgfmill.sgf', 'sgfmill.sgf_board_interface', 'sgfmill.sgf_grammar', 'sgfmill.sgf_moves', 'sgfmill.sgf_properties']
IMPORT_CHECK = r"(?<![\w.])(?:sgfmill)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SGFMILL_HELP = [
    "# sgfmill - مكتبة sgfmill للغة APL",
]

_SGFMILL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sgfmill_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SGFMILL_CONSTS:
        return SGFMILL_CONSTS[word]
    if word in SGFMILL_FUNCS:
        return SGFMILL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SGFMILL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SGFMILL_TOKEN.sub(_sgfmill_replace, text)
