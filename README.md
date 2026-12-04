# مكتبة pandoc للغة APL

مكتبة pandoc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pandoc`.

## التثبيت

```
عمار مكتبة تحميل pandoc
```

أو من داخل مشروعك:

```apl
استورد pandoc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pandoc`، فلازم تكون متسطبة:

```
pip install pandoc
```

## الكلمات اللي بتضيفها

**141 عنصراً عربياً** (الدوال: 141، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باندوك_أنواع_اتر` | `pandoc.types.Attr` | دالة |
| `باندوك_أنواع_افتراضي_ديليم` | `pandoc.types.DefaultDelim` | دالة |
| `باندوك_أنواع_افتراضي_ستيل` | `pandoc.types.DefaultStyle` | دالة |
| `باندوك_أنواع_اليجن_افتراضي` | `pandoc.types.AlignDefault` | دالة |
| `باندوك_أنواع_اليجن_سينتير` | `pandoc.types.AlignCenter` | دالة |
| `باندوك_أنواع_اليجن_يسار` | `pandoc.types.AlignLeft` | دالة |
| `باندوك_أنواع_اليجن_يمين` | `pandoc.types.AlignRight` | دالة |
| `باندوك_أنواع_اليجنمينت` | `pandoc.types.Alignment` | دالة |
| `باندوك_أنواع_امسح_أنواع` | `pandoc.types.clear_types` | دالة |
| `باندوك_أنواع_اوثور_ين_نص` | `pandoc.types.AuthorInText` | دالة |
| `باندوك_أنواع_بارا` | `pandoc.types.Para` | دالة |
| `باندوك_أنواع_باندوك` | `pandoc.types.Pandoc` | دالة |
| `باندوك_أنواع_بلوك` | `pandoc.types.Block` | دالة |
| `باندوك_أنواع_بلوك_كوت` | `pandoc.types.BlockQuote` | دالة |
| `باندوك_أنواع_بلين` | `pandoc.types.Plain` | دالة |
| `باندوك_أنواع_بوليت_قائمة` | `pandoc.types.BulletList` | دالة |
| `باندوك_أنواع_بيانات` | `pandoc.types.Data` | دالة |
| `باندوك_أنواع_بيريود` | `pandoc.types.Period` | دالة |
| `باندوك_أنواع_تابل` | `pandoc.types.Table` | دالة |
| `باندوك_أنواع_تابل_سيل` | `pandoc.types.TableCell` | دالة |
| `باندوك_أنواع_تارجيت` | `pandoc.types.Target` | دالة |
| `باندوك_أنواع_تو_بارينس` | `pandoc.types.TwoParens` | دالة |
| `باندوك_أنواع_داوبل_كوت` | `pandoc.types.DoubleQuote` | دالة |
| `باندوك_أنواع_ديسبلي_ماث` | `pandoc.types.DisplayMath` | دالة |
| `باندوك_أنواع_ديسيمال` | `pandoc.types.Decimal` | دالة |
| `باندوك_أنواع_ديف` | `pandoc.types.Div` | دالة |
| `باندوك_أنواع_ديفينيتيون_قائمة` | `pandoc.types.DefinitionList` | دالة |
| `باندوك_أنواع_راو_بلوك` | `pandoc.types.RawBlock` | دالة |
| `باندوك_أنواع_راو_ينلين` | `pandoc.types.RawInline` | دالة |
| `باندوك_أنواع_سباك` | `pandoc.types.Space` | دالة |
| `باندوك_أنواع_سبان` | `pandoc.types.Span` | دالة |
| `باندوك_أنواع_سترونج` | `pandoc.types.Strong` | دالة |
| `باندوك_أنواع_ستريكياوت` | `pandoc.types.Strikeout` | دالة |
| `باندوك_أنواع_سطر_بريك` | `pandoc.types.LineBreak` | دالة |
| `باندوك_أنواع_سطر_بلوك` | `pandoc.types.LineBlock` | دالة |
| `باندوك_أنواع_سمال_كابس` | `pandoc.types.SmallCaps` | دالة |
| `باندوك_أنواع_سوبريس_اوثور` | `pandoc.types.SuppressAuthor` | دالة |
| `باندوك_أنواع_سوبسكريبت` | `pandoc.types.Subscript` | دالة |
| `باندوك_أنواع_سوبيرسكريبت` | `pandoc.types.Superscript` | دالة |
| `باندوك_أنواع_سوفت_بريك` | `pandoc.types.SoftBreak` | دالة |
| `باندوك_أنواع_سيت` | `pandoc.types.Cite` | دالة |
| `باندوك_أنواع_سيتاتيون` | `pandoc.types.Citation` | دالة |
| `باندوك_أنواع_سيتاتيون_نمط` | `pandoc.types.CitationMode` | دالة |
| `باندوك_أنواع_سينجل_كوت` | `pandoc.types.SingleQuote` | دالة |
| `باندوك_أنواع_فورمات` | `pandoc.types.Format` | دالة |
| `باندوك_أنواع_قائمة_اتريبوتيس` | `pandoc.types.ListAttributes` | دالة |
| `باندوك_أنواع_قائمة_رقم_ديليم` | `pandoc.types.ListNumberDelim` | دالة |
| `باندوك_أنواع_قائمة_رقم_ستيل` | `pandoc.types.ListNumberStyle` | دالة |
| `باندوك_أنواع_كوت_نوع` | `pandoc.types.QuoteType` | دالة |
| `باندوك_أنواع_كوتيد` | `pandoc.types.Quoted` | دالة |
| `باندوك_أنواع_كود` | `pandoc.types.Code` | دالة |
| `باندوك_أنواع_كود_بلوك` | `pandoc.types.CodeBlock` | دالة |
| `باندوك_أنواع_كونستروكتور` | `pandoc.types.Constructor` | دالة |
| `باندوك_أنواع_لوير_الفا` | `pandoc.types.LowerAlpha` | دالة |
| `باندوك_أنواع_لوير_رومان` | `pandoc.types.LowerRoman` | دالة |
| `باندوك_أنواع_لينك` | `pandoc.types.Link` | دالة |
| `باندوك_أنواع_ماث` | `pandoc.types.Math` | دالة |
| `باندوك_أنواع_ماث_نوع` | `pandoc.types.MathType` | دالة |
| `باندوك_أنواع_ماك_أنواع` | `pandoc.types.make_types` | دالة |
| `باندوك_أنواع_ميتا` | `pandoc.types.Meta` | دالة |
| `باندوك_أنواع_ميتا_بلوكس` | `pandoc.types.MetaBlocks` | دالة |
| `باندوك_أنواع_ميتا_طبّق` | `pandoc.types.MetaMap` | دالة |
| `باندوك_أنواع_ميتا_قائمة` | `pandoc.types.MetaList` | دالة |
| `باندوك_أنواع_ميتا_قيمة` | `pandoc.types.MetaValue` | دالة |
| `باندوك_أنواع_ميتا_منطقي` | `pandoc.types.MetaBool` | دالة |
| `باندوك_أنواع_ميتا_نص` | `pandoc.types.MetaString` | دالة |
| `باندوك_أنواع_ميتا_نوع` | `pandoc.types.MetaType` | دالة |
| `باندوك_أنواع_ميتا_ينلينيس` | `pandoc.types.MetaInlines` | دالة |
| `باندوك_أنواع_نص` | `pandoc.types.Str` | دالة |
| `باندوك_أنواع_نوت` | `pandoc.types.Note` | دالة |
| `باندوك_أنواع_نورمال_سيتاتيون` | `pandoc.types.NormalCitation` | دالة |
| `باندوك_أنواع_نوع` | `pandoc.types.Type` | دالة |
| `باندوك_أنواع_نوع_ديف` | `pandoc.types.TypeDef` | دالة |
| `باندوك_أنواع_نول` | `pandoc.types.Null` | دالة |
| `باندوك_أنواع_هوريزونتال_رول` | `pandoc.types.HorizontalRule` | دالة |
| `باندوك_أنواع_هيدير` | `pandoc.types.Header` | دالة |
| `باندوك_أنواع_واحد_بارين` | `pandoc.types.OneParen` | دالة |
| `باندوك_أنواع_وبير_الفا` | `pandoc.types.UpperAlpha` | دالة |
| `باندوك_أنواع_وبير_رومان` | `pandoc.types.UpperRoman` | دالة |
| `باندوك_أنواع_ورديريد_قائمة` | `pandoc.types.OrderedList` | دالة |
| `باندوك_أنواع_يكسامبل` | `pandoc.types.Example` | دالة |
| `باندوك_أنواع_يماج` | `pandoc.types.Image` | دالة |
| `باندوك_أنواع_يمف` | `pandoc.types.Emph` | دالة |
| `باندوك_أنواع_ينابل_باتيرن_ماتشينج` | `pandoc.types.enable_pattern_matching` | دالة |
| `باندوك_أنواع_ينلين` | `pandoc.types.Inline` | دالة |
| `باندوك_أنواع_ينلين_ماث` | `pandoc.types.InlineMath` | دالة |
| `باندوك_ابلي` | `pandoc.apply` | دالة |
| `باندوك_اقرأ` | `pandoc.read` | دالة |
| `باندوك_اقرأ_جسون_ف_1` | `pandoc.read_json_v1` | دالة |
| `باندوك_اقرأ_جسون_ف_2` | `pandoc.read_json_v2` | دالة |
| `باندوك_اكتب` | `pandoc.write` | دالة |
| `باندوك_اكتب_جسون_ف_1` | `pandoc.write_json_v1` | دالة |
| `باندوك_اكتب_جسون_ف_2` | `pandoc.write_json_v2` | دالة |
| `باندوك_تكرار` | `pandoc.iter` | دالة |
| `باندوك_رمتري` | `pandoc.rmtree` | دالة |
| `باندوك_فورمات_فروم_فيلينام` | `pandoc.format_from_filename` | دالة |
| `باندوك_كونفيجور` | `pandoc.configure` | دالة |
| `باندوك_لابس_إلى_فونكتيون` | `pandoc.labs.to_function` | دالة |
| `باندوك_لابس_كويري` | `pandoc.labs.Query` | دالة |
| `باندوك_لابس_كويري_2` | `pandoc.labs.query` | دالة |
| `باندوك_لابس_كويري_جد` | `pandoc.labs.Query.find` | دالة |
| `باندوك_لابس_كويري_جلب_التالي` | `pandoc.labs.Query.get_next` | دالة |
| `باندوك_لابس_كويري_جلب_التالي_سيبلينج` | `pandoc.labs.Query.get_next_sibling` | دالة |
| `باندوك_لابس_كويري_جلب_بارينت` | `pandoc.labs.Query.get_parent` | دالة |
| `باندوك_لابس_كويري_جلب_بريفياوس` | `pandoc.labs.Query.get_previous` | دالة |
| `باندوك_لابس_كويري_جلب_بريفياوس_سيبلينج` | `pandoc.labs.Query.get_previous_sibling` | دالة |
| `باندوك_لابس_كويري_جلب_تشيلد` | `pandoc.labs.Query.get_child` | دالة |
| `باندوك_لابس_كويري_جلب_تشيلدرين` | `pandoc.labs.Query.get_children` | دالة |
| `باندوك_لابس_كويري_صفّي` | `pandoc.labs.Query.filter` | دالة |
| `باندوك_لابس_نوت` | `pandoc.labs.not_` | دالة |
| `باندوك_مين` | `pandoc.main` | دالة |
| `باندوك_وتيلس_ب_أنواع` | `pandoc.utils.p_types` | دالة |
| `باندوك_وتيلس_ب_اسيجنمينت` | `pandoc.utils.p_assignment` | دالة |
| `باندوك_وتيلس_ب_اسيجنمينتس` | `pandoc.utils.p_assignments` | دالة |
| `باندوك_وتيلس_ب_تيبيتيبيديكل` | `pandoc.utils.p_typetypedecl` | دالة |
| `باندوك_وتيلس_ب_تيبيديكل` | `pandoc.utils.p_typedecl` | دالة |
| `باندوك_وتيلس_ب_خطأ` | `pandoc.utils.p_error` | دالة |
| `باندوك_وتيلس_ب_داتاتيبيديكل` | `pandoc.utils.p_datatypedecl` | دالة |
| `باندوك_وتيلس_ب_ريكورد` | `pandoc.utils.p_record` | دالة |
| `باندوك_وتيلس_ب_فاصلة_سيباراتيد_أنواع_2` | `pandoc.utils.p_comma_separated_types_2` | دالة |
| `باندوك_وتيلس_ب_فاصلة_سيباراتيد_أنواع_مور` | `pandoc.utils.p_comma_separated_types_more` | دالة |
| `باندوك_وتيلس_ب_كونستروكتور` | `pandoc.utils.p_constructor` | دالة |
| `باندوك_وتيلس_ب_كونستروكتورس` | `pandoc.utils.p_constructors` | دالة |
| `باندوك_وتيلس_ب_نوع_بارين` | `pandoc.utils.p_type_paren` | دالة |
| `باندوك_وتيلس_ب_نوع_صف` | `pandoc.utils.p_type_tuple` | دالة |
| `باندوك_وتيلس_ب_نوع_طبّق` | `pandoc.utils.p_type_map` | دالة |
| `باندوك_وتيلس_ب_نوع_قائمة` | `pandoc.utils.p_type_list` | دالة |
| `باندوك_وتيلس_ب_نوع_كونيد` | `pandoc.utils.p_type_conid` | دالة |
| `باندوك_وتيلس_ب_نوع_ميب` | `pandoc.utils.p_type_maybe` | دالة |
| `باندوك_وتيلس_ب_نوع_يكسكلاماتيون` | `pandoc.utils.p_type_exclamation` | دالة |
| `باندوك_وتيلس_ب_نيوتيبيديكل` | `pandoc.utils.p_newtypedecl` | دالة |
| `باندوك_وتيلس_بارس` | `pandoc.utils.parse` | دالة |
| `باندوك_وتيلس_ت_CONID` | `pandoc.utils.t_CONID` | دالة |
| `باندوك_وتيلس_ت_VARID` | `pandoc.utils.t_VARID` | دالة |
| `باندوك_وتيلس_ت_خطأ` | `pandoc.utils.t_error` | دالة |
| `باندوك_وتيلس_دوكسترينج` | `pandoc.utils.docstring` | دالة |
| `باندوك_وتيلس_ريسولف` | `pandoc.utils.resolve` | دالة |
| `باندوك_وتيلس_طابق` | `pandoc.utils.match` | دالة |
| `باندوك_وتيلس_فيرسيون_مفتاح` | `pandoc.utils.version_key` | دالة |
| `باندوك_وتيلس_قسّم` | `pandoc.utils.split` | دالة |
| `باندوك_يمبورت_أنواع` | `pandoc.import_types` | دالة |
