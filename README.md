# مكتبة sgfmill للغة APL

مكتبة sgfmill للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sgfmill`.

## التثبيت

```
عمار مكتبة تحميل sgfmill
```

أو من داخل مشروعك:

```apl
استورد sgfmill
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sgfmill`، فلازم تكون متسطبة:

```
pip install sgfmill
```

## الكلمات اللي بتضيفها

**129 عنصراً عربياً** (الدوال: 129، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سجفميل_اسي_بوردس_ريندير_بورد` | `sgfmill.ascii_boards.render_board` | دالة |
| `سجفميل_اسي_بوردس_ريندير_جريد` | `sgfmill.ascii_boards.render_grid` | دالة |
| `سجفميل_اسي_بوردس_ينتيربريت_دياجرام` | `sgfmill.ascii_boards.interpret_diagram` | دالة |
| `سجفميل_بوردس_بورد` | `sgfmill.boards.Board` | دالة |
| `سجفميل_بوردس_بورد_ابلي_سيتوب` | `sgfmill.boards.Board.apply_setup` | دالة |
| `سجفميل_بوردس_بورد_اري_سكور` | `sgfmill.boards.Board.area_score` | دالة |
| `سجفميل_بوردس_بورد_انسخ` | `sgfmill.boards.Board.copy` | دالة |
| `سجفميل_بوردس_بورد_بلي` | `sgfmill.boards.Board.play` | دالة |
| `سجفميل_بوردس_بورد_جلب` | `sgfmill.boards.Board.get` | دالة |
| `سجفميل_بوردس_بورد_قائمة_وكوبيد_بوينتس` | `sgfmill.boards.Board.list_occupied_points` | دالة |
| `سجفميل_بوردس_بورد_هل_يمبتي` | `sgfmill.boards.Board.is_empty` | دالة |
| `سجفميل_سجف_بروبيرتيس_بروبيرتي_نوع` | `sgfmill.sgf_properties.Property_type` | دالة |
| `سجفميل_سجف_بروبيرتيس_بريسينتير` | `sgfmill.sgf_properties.Presenter` | دالة |
| `سجفميل_سجف_بروبيرتيس_بريسينتير_جلب_بروبيرتي_نوع` | `sgfmill.sgf_properties.Presenter.get_property_type` | دالة |
| `سجفميل_سجف_بروبيرتيس_بريسينتير_ديريجيستير_بروبيرتي` | `sgfmill.sgf_properties.Presenter.deregister_property` | دالة |
| `سجفميل_سجف_بروبيرتيس_بريسينتير_ريجيستير_بروبيرتي` | `sgfmill.sgf_properties.Presenter.register_property` | دالة |
| `سجفميل_سجف_بروبيرتيس_بريسينتير_سيرياليس` | `sgfmill.sgf_properties.Presenter.serialise` | دالة |
| `سجفميل_سجف_بروبيرتيس_بريسينتير_سيرياليس_اس_نوع` | `sgfmill.sgf_properties.Presenter.serialise_as_type` | دالة |
| `سجفميل_سجف_بروبيرتيس_بريسينتير_ضبط_بريفات_بروبيرتي_نوع` | `sgfmill.sgf_properties.Presenter.set_private_property_type` | دالة |
| `سجفميل_سجف_بروبيرتيس_بريسينتير_ينتيربريت` | `sgfmill.sgf_properties.Presenter.interpret` | دالة |
| `سجفميل_سجف_بروبيرتيس_بريسينتير_ينتيربريت_اس_نوع` | `sgfmill.sgf_properties.Presenter.interpret_as_type` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_AP` | `sgfmill.sgf_properties.serialise_AP` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_ARLN_قائمة` | `sgfmill.sgf_properties.serialise_ARLN_list` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_FG` | `sgfmill.sgf_properties.serialise_FG` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_LB_قائمة` | `sgfmill.sgf_properties.serialise_LB_list` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_بوينت` | `sgfmill.sgf_properties.serialise_point` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_بوينت_قائمة` | `sgfmill.sgf_properties.serialise_point_list` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_جو_بوينت` | `sgfmill.sgf_properties.serialise_go_point` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_داوبل` | `sgfmill.sgf_properties.serialise_double` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_رقم` | `sgfmill.sgf_properties.serialise_number` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_ريل` | `sgfmill.sgf_properties.serialise_real` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_سيمبليتيكست` | `sgfmill.sgf_properties.serialise_simpletext` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_كولاور` | `sgfmill.sgf_properties.serialise_colour` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_لاشيء` | `sgfmill.sgf_properties.serialise_none` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_موف` | `sgfmill.sgf_properties.serialise_move` | دالة |
| `سجفميل_سجف_بروبيرتيس_سيرياليس_نص` | `sgfmill.sgf_properties.serialise_text` | دالة |
| `سجفميل_سجف_بروبيرتيس_نورماليس_تشارسيت_اسم` | `sgfmill.sgf_properties.normalise_charset_name` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_AP` | `sgfmill.sgf_properties.interpret_AP` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_ARLN_قائمة` | `sgfmill.sgf_properties.interpret_ARLN_list` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_FG` | `sgfmill.sgf_properties.interpret_FG` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_LB_قائمة` | `sgfmill.sgf_properties.interpret_LB_list` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_بوينت` | `sgfmill.sgf_properties.interpret_point` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_بوينت_قائمة` | `sgfmill.sgf_properties.interpret_point_list` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_جو_بوينت` | `sgfmill.sgf_properties.interpret_go_point` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_داوبل` | `sgfmill.sgf_properties.interpret_double` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_رقم` | `sgfmill.sgf_properties.interpret_number` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_ريل` | `sgfmill.sgf_properties.interpret_real` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_سيمبليتيكست` | `sgfmill.sgf_properties.interpret_simpletext` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_كولاور` | `sgfmill.sgf_properties.interpret_colour` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_لاشيء` | `sgfmill.sgf_properties.interpret_none` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_موف` | `sgfmill.sgf_properties.interpret_move` | دالة |
| `سجفميل_سجف_بروبيرتيس_ينتيربريت_نص` | `sgfmill.sgf_properties.interpret_text` | دالة |
| `سجفميل_سجف_بورد_ينتيرفاك_ينتيرفاك_فور_جلب_سيتوب_اند_موفيس` | `sgfmill.sgf_board_interface.Interface_for_get_setup_and_moves` | دالة |
| `سجفميل_سجف_بورد_ينتيرفاك_ينتيرفاك_فور_جلب_سيتوب_اند_موفيس_ابلي_سيتوب` | `sgfmill.sgf_board_interface.Interface_for_get_setup_and_moves.apply_setup` | دالة |
| `سجفميل_سجف_بورد_ينتيرفاك_ينتيرفاك_فور_جلب_سيتوب_اند_موفيس_هل_يمبتي` | `sgfmill.sgf_board_interface.Interface_for_get_setup_and_moves.is_empty` | دالة |
| `سجفميل_سجف_بورد_ينتيرفاك_ينتيرفاك_فور_ضبط_ينيتيال_بوسيتيون` | `sgfmill.sgf_board_interface.Interface_for_set_initial_position` | دالة |
| `سجفميل_سجف_بورد_ينتيرفاك_ينتيرفاك_فور_ضبط_ينيتيال_بوسيتيون_قائمة_وكوبيد_بوينتس` | `sgfmill.sgf_board_interface.Interface_for_set_initial_position.list_occupied_points` | دالة |
| `سجفميل_سجف_تري_نود` | `sgfmill.sgf.Tree_node` | دالة |
| `سجفميل_سجف_تري_نود_احذف` | `sgfmill.sgf.Tree_node.delete` | دالة |
| `سجفميل_سجف_تري_نود_جد` | `sgfmill.sgf.Tree_node.find` | دالة |
| `سجفميل_سجف_تري_نود_جد_بروبيرتي` | `sgfmill.sgf.Tree_node.find_property` | دالة |
| `سجفميل_سجف_تري_نود_جديد_تشيلد` | `sgfmill.sgf.Tree_node.new_child` | دالة |
| `سجفميل_سجف_تري_نود_ريبارينت` | `sgfmill.sgf.Tree_node.reparent` | دالة |
| `سجفميل_سجف_تري_نود_فهرس` | `sgfmill.sgf.Tree_node.index` | دالة |
| `سجفميل_سجف_جرامار_بارس_سجف_جام` | `sgfmill.sgf_grammar.parse_sgf_game` | دالة |
| `سجفميل_سجف_جرامار_بارس_سجف_كوليكتيون` | `sgfmill.sgf_grammar.parse_sgf_collection` | دالة |
| `سجفميل_سجف_جرامار_بارس_كومبوس` | `sgfmill.sgf_grammar.parse_compose` | دالة |
| `سجفميل_سجف_جرامار_بلوك_فورمات` | `sgfmill.sgf_grammar.block_format` | دالة |
| `سجفميل_سجف_جرامار_توكينيس` | `sgfmill.sgf_grammar.tokenise` | دالة |
| `سجفميل_سجف_جرامار_سيرياليس_جام_تري` | `sgfmill.sgf_grammar.serialise_game_tree` | دالة |
| `سجفميل_سجف_جرامار_سيمبليتيكست_قيمة` | `sgfmill.sgf_grammar.simpletext_value` | دالة |
| `سجفميل_سجف_جرامار_كورس_جام_تري` | `sgfmill.sgf_grammar.Coarse_game_tree` | دالة |
| `سجفميل_سجف_جرامار_كومبوس` | `sgfmill.sgf_grammar.compose` | دالة |
| `سجفميل_سجف_جرامار_ماك_تري` | `sgfmill.sgf_grammar.make_tree` | دالة |
| `سجفميل_سجف_جرامار_ماك_كورس_جام_تري` | `sgfmill.sgf_grammar.make_coarse_game_tree` | دالة |
| `سجفميل_سجف_جرامار_مين_تسلسل_تكرار` | `sgfmill.sgf_grammar.main_sequence_iter` | دالة |
| `سجفميل_سجف_جرامار_نص_قيمة` | `sgfmill.sgf_grammar.text_value` | دالة |
| `سجفميل_سجف_جرامار_هل_فاليد_بروبيرتي_قيمة` | `sgfmill.sgf_grammar.is_valid_property_value` | دالة |
| `سجفميل_سجف_جرامار_هل_فاليد_بروبيرتي_يدينتيفير` | `sgfmill.sgf_grammar.is_valid_property_identifier` | دالة |
| `سجفميل_سجف_جرامار_يسكاب_نص` | `sgfmill.sgf_grammar.escape_text` | دالة |
| `سجفميل_سجف_سجف_جام` | `sgfmill.sgf.Sgf_game` | دالة |
| `سجفميل_سجف_سجف_جام_جلب_آخر_نود` | `sgfmill.sgf.Sgf_game.get_last_node` | دالة |
| `سجفميل_سجف_سجف_جام_جلب_بروبيرتي_بريسينتير` | `sgfmill.sgf.Sgf_game.get_property_presenter` | دالة |
| `سجفميل_سجف_سجف_جام_جلب_بلير_اسم` | `sgfmill.sgf.Sgf_game.get_player_name` | دالة |
| `سجفميل_سجف_سجف_جام_جلب_تسلسل_ابوف` | `sgfmill.sgf.Sgf_game.get_sequence_above` | دالة |
| `سجفميل_سجف_سجف_جام_جلب_تشارسيت` | `sgfmill.sgf.Sgf_game.get_charset` | دالة |
| `سجفميل_سجف_سجف_جام_جلب_حجم` | `sgfmill.sgf.Sgf_game.get_size` | دالة |
| `سجفميل_سجف_سجف_جام_جلب_روت` | `sgfmill.sgf.Sgf_game.get_root` | دالة |
| `سجفميل_سجف_سجف_جام_جلب_كومي` | `sgfmill.sgf.Sgf_game.get_komi` | دالة |
| `سجفميل_سجف_سجف_جام_جلب_مين_تسلسل` | `sgfmill.sgf.Sgf_game.get_main_sequence` | دالة |
| `سجفميل_سجف_سجف_جام_جلب_مين_تسلسل_بيلو` | `sgfmill.sgf.Sgf_game.get_main_sequence_below` | دالة |
| `سجفميل_سجف_سجف_جام_جلب_هانديكاب` | `sgfmill.sgf.Sgf_game.get_handicap` | دالة |
| `سجفميل_سجف_سجف_جام_جلب_وينير` | `sgfmill.sgf.Sgf_game.get_winner` | دالة |
| `سجفميل_سجف_سجف_جام_سيرياليس` | `sgfmill.sgf.Sgf_game.serialise` | دالة |
| `سجفميل_سجف_سجف_جام_ضبط_تاريخ` | `sgfmill.sgf.Sgf_game.set_date` | دالة |
| `سجفميل_سجف_سجف_جام_فروم_بايتات` | `sgfmill.sgf.Sgf_game.from_bytes` | دالة |
| `سجفميل_سجف_سجف_جام_فروم_كورس_جام_تري` | `sgfmill.sgf.Sgf_game.from_coarse_game_tree` | دالة |
| `سجفميل_سجف_سجف_جام_فروم_نص` | `sgfmill.sgf.Sgf_game.from_string` | دالة |
| `سجفميل_سجف_سجف_جام_مدّد_مين_تسلسل` | `sgfmill.sgf.Sgf_game.extend_main_sequence` | دالة |
| `سجفميل_سجف_سجف_جام_مين_تسلسل_تكرار` | `sgfmill.sgf.Sgf_game.main_sequence_iter` | دالة |
| `سجفميل_سجف_موفيس_جلب_سيتوب_اند_موفيس` | `sgfmill.sgf_moves.get_setup_and_moves` | دالة |
| `سجفميل_سجف_موفيس_ضبط_ينيتيال_بوسيتيون` | `sgfmill.sgf_moves.set_initial_position` | دالة |
| `سجفميل_سجف_موفيس_ينديكات_أول_بلير` | `sgfmill.sgf_moves.indicate_first_player` | دالة |
| `سجفميل_سجف_نود` | `sgfmill.sgf.Node` | دالة |
| `سجفميل_سجف_نود_أضف_كومينت_نص` | `sgfmill.sgf.Node.add_comment_text` | دالة |
| `سجفميل_سجف_نود_بروبيرتيس` | `sgfmill.sgf.Node.properties` | دالة |
| `سجفميل_سجف_نود_جلب` | `sgfmill.sgf.Node.get` | دالة |
| `سجفميل_سجف_نود_جلب_بريسينتير` | `sgfmill.sgf.Node.get_presenter` | دالة |
| `سجفميل_سجف_نود_جلب_حجم` | `sgfmill.sgf.Node.get_size` | دالة |
| `سجفميل_سجف_نود_جلب_راو` | `sgfmill.sgf.Node.get_raw` | دالة |
| `سجفميل_سجف_نود_جلب_راو_بروبيرتي_طبّق` | `sgfmill.sgf.Node.get_raw_property_map` | دالة |
| `سجفميل_سجف_نود_جلب_راو_قائمة` | `sgfmill.sgf.Node.get_raw_list` | دالة |
| `سجفميل_سجف_نود_جلب_راو_موف` | `sgfmill.sgf.Node.get_raw_move` | دالة |
| `سجفميل_سجف_نود_جلب_سيتوب_ستونيس` | `sgfmill.sgf.Node.get_setup_stones` | دالة |
| `سجفميل_سجف_نود_جلب_موف` | `sgfmill.sgf.Node.get_move` | دالة |
| `سجفميل_سجف_نود_جلب_ينكودينج` | `sgfmill.sgf.Node.get_encoding` | دالة |
| `سجفميل_سجف_نود_ضبط` | `sgfmill.sgf.Node.set` | دالة |
| `سجفميل_سجف_نود_ضبط_راو` | `sgfmill.sgf.Node.set_raw` | دالة |
| `سجفميل_سجف_نود_ضبط_راو_قائمة` | `sgfmill.sgf.Node.set_raw_list` | دالة |
| `سجفميل_سجف_نود_ضبط_سيتوب_ستونيس` | `sgfmill.sgf.Node.set_setup_stones` | دالة |
| `سجفميل_سجف_نود_ضبط_موف` | `sgfmill.sgf.Node.set_move` | دالة |
| `سجفميل_سجف_نود_ونسيت` | `sgfmill.sgf.Node.unset` | دالة |
| `سجفميل_سجف_نود_يملك_بروبيرتي` | `sgfmill.sgf.Node.has_property` | دالة |
| `سجفميل_سجف_نود_يملك_سيتوب_ستونيس` | `sgfmill.sgf.Node.has_setup_stones` | دالة |
| `سجفميل_كومون_فورمات_فيرتيكس` | `sgfmill.common.format_vertex` | دالة |
| `سجفميل_كومون_فورمات_فيرتيكس_قائمة` | `sgfmill.common.format_vertex_list` | دالة |
| `سجفميل_كومون_كولاور_اسم` | `sgfmill.common.colour_name` | دالة |
| `سجفميل_كومون_موف_فروم_فيرتيكس` | `sgfmill.common.move_from_vertex` | دالة |
| `سجفميل_كومون_وبونينت_من` | `sgfmill.common.opponent_of` | دالة |
