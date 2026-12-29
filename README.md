Last updated: 2026-12-08

# مكتبة colander للغة APL

مكتبة colander للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `colander`.

## التثبيت

```
عمار مكتبة تحميل colander
```

أو من داخل مشروعك:

```apl
استورد colander
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `colander`، فلازم تكون متسطبة:

```
pip install colander
```

## الكلمات اللي بتضيفها

**105 عنصراً عربياً** (الدوال: 100، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كولاندير_أي` | `colander.Any` | دالة |
| `كولاندير_بوسيتيونال` | `colander.Positional` | دالة |
| `كولاندير_بولين` | `colander.Boolean` | دالة |
| `كولاندير_بولين_ديسيرياليز` | `colander.Boolean.deserialize` | دالة |
| `كولاندير_بولين_سيرياليز` | `colander.Boolean.serialize` | دالة |
| `كولاندير_بيانات_URL` | `colander.DataURL` | دالة |
| `كولاندير_تاريخ` | `colander.Date` | دالة |
| `كولاندير_تاريخ_ديسيرياليز` | `colander.Date.deserialize` | دالة |
| `كولاندير_تاريخ_سيرياليز` | `colander.Date.serialize` | دالة |
| `كولاندير_تاريخ_ووقت` | `colander.DateTime` | دالة |
| `كولاندير_تاريخ_ووقت_ديسيرياليز` | `colander.DateTime.deserialize` | دالة |
| `كولاندير_تاريخ_ووقت_سيرياليز` | `colander.DateTime.serialize` | دالة |
| `كولاندير_تسلسل` | `colander.Sequence` | دالة |
| `كولاندير_تسلسل_جلب_قيمة` | `colander.Sequence.get_value` | دالة |
| `كولاندير_تسلسل_ديسيرياليز` | `colander.Sequence.deserialize` | دالة |
| `كولاندير_تسلسل_ستشيما` | `colander.SequenceSchema` | دالة |
| `كولاندير_تسلسل_ستشيما_كلون` | `colander.SequenceSchema.clone` | دالة |
| `كولاندير_تسلسل_سطّح` | `colander.Sequence.flatten` | دالة |
| `كولاندير_تسلسل_سيرياليز` | `colander.Sequence.serialize` | دالة |
| `كولاندير_تسلسل_ضبط_قيمة` | `colander.Sequence.set_value` | دالة |
| `كولاندير_تسلسل_عناصر` | `colander.SequenceItems` | دالة |
| `كولاندير_تسلسل_كستروكت_تشيلدرين` | `colander.Sequence.cstruct_children` | دالة |
| `كولاندير_تسلسل_ونفلاتين` | `colander.Sequence.unflatten` | دالة |
| `كولاندير_جلوبال_وبجيكت` | `colander.GlobalObject` | دالة |
| `كولاندير_جلوبال_وبجيكت_ديسيرياليز` | `colander.GlobalObject.deserialize` | دالة |
| `كولاندير_جلوبال_وبجيكت_سيرياليز` | `colander.GlobalObject.serialize` | دالة |
| `كولاندير_ديسيمال` | `colander.Decimal` | دالة |
| `كولاندير_ديسيمال_نوم` | `colander.Decimal.num` | دالة |
| `كولاندير_ديفيريد` | `colander.deferred` | دالة |
| `كولاندير_رقم` | `colander.Number` | دالة |
| `كولاندير_رقم_ديسيرياليز` | `colander.Number.deserialize` | دالة |
| `كولاندير_رقم_سيرياليز` | `colander.Number.serialize` | دالة |
| `كولاندير_ريجيكس` | `colander.Regex` | دالة |
| `كولاندير_ستشيما` | `colander.Schema` | دالة |
| `كولاندير_ستشيما_نود` | `colander.SchemaNode` | دالة |
| `كولاندير_ستشيما_نوع` | `colander.SchemaType` | دالة |
| `كولاندير_ستشيما_نوع_جلب_قيمة` | `colander.SchemaType.get_value` | دالة |
| `كولاندير_ستشيما_نوع_سطّح` | `colander.SchemaType.flatten` | دالة |
| `كولاندير_ستشيما_نوع_ضبط_قيمة` | `colander.SchemaType.set_value` | دالة |
| `كولاندير_ستشيما_نوع_كستروكت_تشيلدرين` | `colander.SchemaType.cstruct_children` | دالة |
| `كولاندير_ستشيما_نوع_ونفلاتين` | `colander.SchemaType.unflatten` | دالة |
| `كولاندير_صف` | `colander.Tuple` | دالة |
| `كولاندير_صف_جلب_قيمة` | `colander.Tuple.get_value` | دالة |
| `كولاندير_صف_ديسيرياليز` | `colander.Tuple.deserialize` | دالة |
| `كولاندير_صف_ستشيما` | `colander.TupleSchema` | دالة |
| `كولاندير_صف_سطّح` | `colander.Tuple.flatten` | دالة |
| `كولاندير_صف_سيرياليز` | `colander.Tuple.serialize` | دالة |
| `كولاندير_صف_ضبط_قيمة` | `colander.Tuple.set_value` | دالة |
| `كولاندير_صف_كستروكت_تشيلدرين` | `colander.Tuple.cstruct_children` | دالة |
| `كولاندير_صف_ونفلاتين` | `colander.Tuple.unflatten` | دالة |
| `كولاندير_ضبط` | `colander.Set` | دالة |
| `كولاندير_ضبط_ديسيرياليز` | `colander.Set.deserialize` | دالة |
| `كولاندير_ضبط_سيرياليز` | `colander.Set.serialize` | دالة |
| `كولاندير_طول` | `colander.Length` | دالة |
| `كولاندير_عشري` | `colander.Float` | دالة |
| `كولاندير_فونكتيون` | `colander.Function` | دالة |
| `كولاندير_قائمة` | `colander.List` | دالة |
| `كولاندير_قائمة_ديسيرياليز` | `colander.List.deserialize` | دالة |
| `كولاندير_قائمة_سيرياليز` | `colander.List.serialize` | دالة |
| `كولاندير_كل` | `colander.All` | دالة |
| `كولاندير_لاشيء_من` | `colander.NoneOf` | دالة |
| `كولاندير_لوهنوك` | `colander.luhnok` | دالة |
| `كولاندير_مابينج` | `colander.Mapping` | دالة |
| `كولاندير_مابينج_جلب_قيمة` | `colander.Mapping.get_value` | دالة |
| `كولاندير_مابينج_ديسيرياليز` | `colander.Mapping.deserialize` | دالة |
| `كولاندير_مابينج_سطّح` | `colander.Mapping.flatten` | دالة |
| `كولاندير_مابينج_سيرياليز` | `colander.Mapping.serialize` | دالة |
| `كولاندير_مابينج_ضبط_قيمة` | `colander.Mapping.set_value` | دالة |
| `كولاندير_مابينج_كستروكت_تشيلدرين` | `colander.Mapping.cstruct_children` | دالة |
| `كولاندير_مابينج_ونفلاتين` | `colander.Mapping.unflatten` | دالة |
| `كولاندير_مدى` | `colander.Range` | دالة |
| `كولاندير_موني` | `colander.Money` | دالة |
| `كولاندير_نص` | `colander.String` | دالة |
| `كولاندير_نص_ديسيرياليز` | `colander.String.deserialize` | دالة |
| `كولاندير_نص_سيرياليز` | `colander.String.serialize` | دالة |
| `كولاندير_هل_نونستر_تكرار` | `colander.is_nonstr_iter` | دالة |
| `كولاندير_واحد_من` | `colander.OneOf` | دالة |
| `كولاندير_وقت` | `colander.Time` | دالة |
| `كولاندير_وقت_ديسيرياليز` | `colander.Time.deserialize` | دالة |
| `كولاندير_وقت_سيرياليز` | `colander.Time.serialize` | دالة |
| `كولاندير_ونباوند_ديفيريد_خطأ` | `colander.UnboundDeferredError` | دالة |
| `كولاندير_ونسوبورتيد_فيلدس` | `colander.UnsupportedFields` | دالة |
| `كولاندير_يحتوي_فقط` | `colander.ContainsOnly` | دالة |
| `كولاندير_يميل` | `colander.Email` | دالة |
| `كولاندير_ينتيجير` | `colander.Integer` | دالة |
| `كولاندير_ينتيربولات` | `colander.interpolate` | دالة |
| `كولاندير_ينتيرفاسيس_بريبارير` | `colander.interfaces.Preparer` | دالة |
| `كولاندير_ينتيرفاسيس_فاليداتور` | `colander.interfaces.Validator` | دالة |
| `كولاندير_ينتيرفاسيس_نوع` | `colander.interfaces.Type` | دالة |
| `كولاندير_ينتيرفاسيس_نوع_ديسيرياليز` | `colander.interfaces.Type.deserialize` | دالة |
| `كولاندير_ينتيرفاسيس_نوع_سيرياليز` | `colander.interfaces.Type.serialize` | دالة |
| `كولاندير_ينستانتيات` | `colander.instantiate` | دالة |
| `كولاندير_ينفاليد` | `colander.Invalid` | دالة |
| `كولاندير_ينفاليد_أضف` | `colander.Invalid.add` | دالة |
| `كولاندير_ينفاليد_اسديكت` | `colander.Invalid.asdict` | دالة |
| `كولاندير_ينفاليد_باثس` | `colander.Invalid.paths` | دالة |
| `كولاندير_ينفاليد_ميساجيس` | `colander.Invalid.messages` | دالة |
| `كولاندير_ينوم` | `colander.Enum` | دالة |
| `كولاندير_ينوم_ديسيرياليز` | `colander.Enum.deserialize` | دالة |
| `كولاندير_ينوم_سيرياليز` | `colander.Enum.serialize` | دالة |
| `كولاندير_DATA_URL_REGEX` | `colander.DATA_URL_REGEX` | ثابت |
| `كولاندير_EMAIL_RE` | `colander.EMAIL_RE` | ثابت |
| `كولاندير_URI_REGEX` | `colander.URI_REGEX` | ثابت |
| `كولاندير_URL_REGEX` | `colander.URL_REGEX` | ثابت |
| `كولاندير_UUID_REGEX` | `colander.UUID_REGEX` | ثابت |
