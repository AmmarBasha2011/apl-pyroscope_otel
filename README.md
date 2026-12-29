Last updated: 2026-12-04

# مكتبة pyroscope_otel للغة APL

مكتبة pyroscope للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyroscope`.

## التثبيت

```
عمار مكتبة تحميل pyroscope_otel
```

أو من داخل مشروعك:

```apl
استورد pyroscope
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyroscope`، فلازم تكون متسطبة:

```
pip install pyroscope-otel
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 19، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيروسكوب_أضف_ثريد_تاج` | `pyroscope.add_thread_tag` | دالة |
| `بيروسكوب_إيقاف` | `pyroscope.stop` | دالة |
| `بيروسكوب_احذف_تاجس` | `pyroscope.remove_tags` | دالة |
| `بيروسكوب_احذف_ثريد_تاج` | `pyroscope.remove_thread_tag` | دالة |
| `بيروسكوب_بويلد_سوماري` | `pyroscope.build_summary` | دالة |
| `بيروسكوب_تاج` | `pyroscope.tag` | دالة |
| `بيروسكوب_تاج_غلاف` | `pyroscope.tag_wrapper` | دالة |
| `بيروسكوب_تشانج_اسم` | `pyroscope.change_name` | دالة |
| `بيروسكوب_تيست_لوجير` | `pyroscope.test_logger` | دالة |
| `بيروسكوب_رونتيم_اسم` | `pyroscope.runtime_name` | دالة |
| `بيروسكوب_رونتيم_فيرسيون` | `pyroscope.runtime_version` | دالة |
| `بيروسكوب_شوتدون` | `pyroscope.shutdown` | دالة |
| `بيروسكوب_كونفيجور` | `pyroscope.configure` | دالة |
| `بيروسكوب_كونفيجور_يكسبيريمينتال_ستاك_بروفيلير` | `pyroscope.configure_experimental_stack_profiler` | دالة |
| `بيروسكوب_وتيل_بيروسكوب_سبان_بروسيسور` | `pyroscope.otel.PyroscopeSpanProcessor` | دالة |
| `بيروسكوب_وتيل_بيروسكوب_سبان_بروسيسور_شوتدون` | `pyroscope.otel.PyroscopeSpanProcessor.shutdown` | دالة |
| `بيروسكوب_وتيل_بيروسكوب_سبان_بروسيسور_عند_بدء` | `pyroscope.otel.PyroscopeSpanProcessor.on_start` | دالة |
| `بيروسكوب_وتيل_بيروسكوب_سبان_بروسيسور_عند_نهاية` | `pyroscope.otel.PyroscopeSpanProcessor.on_end` | دالة |
| `بيروسكوب_وتيل_بيروسكوب_سبان_بروسيسور_فورك_فلوش` | `pyroscope.otel.PyroscopeSpanProcessor.force_flush` | دالة |
| `بيروسكوب_وتيل_SPAN_NAME_بيروسكوب_TAG_KEY` | `pyroscope.otel.SPAN_NAME_PYROSCOPE_TAG_KEY` | ثابت |
| `بيروسكوب_وتيل_TRACE_ID_بيروسكوب_TAG_KEY` | `pyroscope.otel.TRACE_ID_PYROSCOPE_TAG_KEY` | ثابت |
| `بيروسكوب_وتيل_بروفيل_ID_SPAN_اتريبوت_KEY` | `pyroscope.otel.PROFILE_ID_SPAN_ATTRIBUTE_KEY` | ثابت |
| `بيروسكوب_وتيل_بروفيل_ID_بيروسكوب_TAG_KEY` | `pyroscope.otel.PROFILE_ID_PYROSCOPE_TAG_KEY` | ثابت |
