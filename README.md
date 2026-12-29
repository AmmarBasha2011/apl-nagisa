Last updated: 2026-12-05

# مكتبة nagisa للغة APL

مكتبة nagisa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nagisa`.

## التثبيت

```
عمار مكتبة تحميل nagisa
```

أو من داخل مشروعك:

```apl
استورد nagisa
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nagisa`، فلازم تكون متسطبة:

```
pip install nagisa
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 23، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ناجيسا_بريبرو_إنشاء_فوكابس_فروم_ترينسيت` | `nagisa.prepro.create_vocabs_from_trainset` | دالة |
| `ناجيسا_بريبرو_حدّث_قاموس` | `nagisa.prepro.update_dict` | دالة |
| `ناجيسا_بريبرو_فروم_ملف` | `nagisa.prepro.from_file` | دالة |
| `ناجيسا_بريبرو_كوت_حسب_ثريشولد` | `nagisa.prepro.cut_by_threshold` | دالة |
| `ناجيسا_بريبرو_يمبيدينج_لودير` | `nagisa.prepro.embedding_loader` | دالة |
| `ناجيسا_ترين_فيت` | `nagisa.train.fit` | دالة |
| `ناجيسا_دينيت_لودير_حمّل_دينيت_نص_موديل` | `nagisa.dynet_loader.load_dynet_text_model` | دالة |
| `ناجيسا_دينيت_لودير_طبّق_ناجيسا_بارامس` | `nagisa.dynet_loader.map_nagisa_params` | دالة |
| `ناجيسا_موديل_موديل` | `nagisa.model.Model` | دالة |
| `ناجيسا_موديل_موديل_PO_ستاجينج` | `nagisa.model.Model.POStagging` | دالة |
| `ناجيسا_موديل_موديل_جلب_PO_ستاجينج_لوس` | `nagisa.model.Model.get_POStagging_loss` | دالة |
| `ناجيسا_موديل_موديل_سكور_سينتينك` | `nagisa.model.Model.score_sentence` | دالة |
| `ناجيسا_موديل_موديل_فوروارد` | `nagisa.model.Model.forward` | دالة |
| `ناجيسا_موديل_موديل_ينكود_بت` | `nagisa.model.Model.encode_pt` | دالة |
| `ناجيسا_موديل_موديل_ينكود_وس` | `nagisa.model.Model.encode_ws` | دالة |
| `ناجيسا_ميكاب_سيستيم_يفال_اقرأ_ملف` | `nagisa.mecab_system_eval.readFile` | دالة |
| `ناجيسا_ميكاب_سيستيم_يفال_برينت_يفال` | `nagisa.mecab_system_eval.print_eval` | دالة |
| `ناجيسا_ميكاب_سيستيم_يفال_كالكولات_فالويس` | `nagisa.mecab_system_eval.calculate_fvalues` | دالة |
| `ناجيسا_ميكاب_سيستيم_يفال_ميكاب_يفال` | `nagisa.mecab_system_eval.mecab_eval` | دالة |
| `ناجيسا_نب_موديل_موديل` | `nagisa.np_model.Model` | دالة |
| `ناجيسا_نب_موديل_موديل_PO_ستاجينج` | `nagisa.np_model.Model.POStagging` | دالة |
| `ناجيسا_نب_موديل_موديل_ينكود_بت` | `nagisa.np_model.Model.encode_pt` | دالة |
| `ناجيسا_نب_موديل_موديل_ينكود_وس` | `nagisa.np_model.Model.encode_ws` | دالة |
| `ناجيسا_بريبرو_OOV` | `nagisa.prepro.OOV` | ثابت |
| `ناجيسا_بريبرو_PAD` | `nagisa.prepro.PAD` | ثابت |
| `ناجيسا_ميكاب_سيستيم_يفال_PY_3` | `nagisa.mecab_system_eval.PY_3` | ثابت |
