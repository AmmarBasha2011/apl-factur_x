# مكتبة factur_x للغة APL

مكتبة facturx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `facturx`.

## التثبيت

```
عمار مكتبة تحميل factur_x
```

أو من داخل مشروعك:

```apl
استورد facturx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `facturx`، فلازم تكون متسطبة:

```
pip install factur-x
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 35، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاكتوركس_بارس_كسمل_بارس_وبل_سي_كسمل` | `facturx.parse_xml.parse_ubl_cii_xml` | دالة |
| `فاكتوركس_بارس_كسمل_بيانات_قاموس_إلى_جسون` | `facturx.parse_xml.data_dict_to_json` | دالة |
| `فاكتوركس_سكريبتس_بدفجين_بدفجين` | `facturx.scripts.pdfgen.pdfgen` | دالة |
| `فاكتوركس_سكريبتس_بدفجين_شغّل` | `facturx.scripts.pdfgen.run` | دالة |
| `فاكتوركس_سكريبتس_بدفجين_مين` | `facturx.scripts.pdfgen.main` | دالة |
| `فاكتوركس_سكريبتس_بدفيكستراكتكسمل_بدفيكستراكتكسمل` | `facturx.scripts.pdfextractxml.pdfextractxml` | دالة |
| `فاكتوركس_سكريبتس_بدفيكستراكتكسمل_شغّل` | `facturx.scripts.pdfextractxml.run` | دالة |
| `فاكتوركس_سكريبتس_بدفيكستراكتكسمل_مين` | `facturx.scripts.pdfextractxml.main` | دالة |
| `فاكتوركس_سكريبتس_كسملتشيك_شغّل` | `facturx.scripts.xmlcheck.run` | دالة |
| `فاكتوركس_سكريبتس_كسملتشيك_كسملتشيك` | `facturx.scripts.xmlcheck.xmlcheck` | دالة |
| `فاكتوركس_سكريبتس_كسملتشيك_مين` | `facturx.scripts.xmlcheck.main` | دالة |
| `فاكتوركس_سكريبتس_كونفيرت_شغّل` | `facturx.scripts.convert.run` | دالة |
| `فاكتوركس_سكريبتس_كونفيرت_كونفيرت` | `facturx.scripts.convert.convert` | دالة |
| `فاكتوركس_سكريبتس_كونفيرت_مين` | `facturx.scripts.convert.main` | دالة |
| `فاكتوركس_سكريبتس_ويبسيرفيك_جينيرات_فاكتوركس` | `facturx.scripts.webservice.generate_facturx` | دالة |
| `فاكتوركس_سكريبتس_ويبسيرفيك_شغّل` | `facturx.scripts.webservice.run` | دالة |
| `فاكتوركس_سكريبتس_ويبسيرفيك_مين` | `facturx.scripts.webservice.main` | دالة |
| `فاكتوركس_فاكتوركس_جلب_فاكتوركس_كسمل_فروم_بدف` | `facturx.facturx.get_facturx_xml_from_pdf` | دالة |
| `فاكتوركس_فاكتوركس_جلب_فاكتوركس_ليفيل` | `facturx.facturx.get_facturx_level` | دالة |
| `فاكتوركس_فاكتوركس_جلب_فلافور` | `facturx.facturx.get_flavor` | دالة |
| `فاكتوركس_فاكتوركس_جلب_كسمل_فروم_بدف` | `facturx.facturx.get_xml_from_pdf` | دالة |
| `فاكتوركس_فاكتوركس_جلب_كسمل_ناميسباسيس` | `facturx.facturx.get_xml_namespaces` | دالة |
| `فاكتوركس_فاكتوركس_جلب_ليفيل` | `facturx.facturx.get_level` | دالة |
| `فاكتوركس_فاكتوركس_جلب_ورديركس_كسمل_فروم_بدف` | `facturx.facturx.get_orderx_xml_from_pdf` | دالة |
| `فاكتوركس_فاكتوركس_جلب_ورديركس_نوع` | `facturx.facturx.get_orderx_type` | دالة |
| `فاكتوركس_فاكتوركس_جينيرات_فروم_بيناري` | `facturx.facturx.generate_from_binary` | دالة |
| `فاكتوركس_فاكتوركس_جينيرات_فروم_ملف` | `facturx.facturx.generate_from_file` | دالة |
| `فاكتوركس_فاكتوركس_جينيرات_كسمب_بايتات` | `facturx.facturx.generate_xmp_bytes` | دالة |
| `فاكتوركس_فاكتوركس_جينيرات_كسمب_وبجيكت` | `facturx.facturx.generate_xmp_object` | دالة |
| `فاكتوركس_فاكتوركس_فاكتوركس_ستشيماترون_جلب_كوديدب_كسمل_ملف` | `facturx.facturx.facturx_schematron_get_codedb_xml_file` | دالة |
| `فاكتوركس_فاكتوركس_كسمل_تشيك_ستشيماترون` | `facturx.facturx.xml_check_schematron` | دالة |
| `فاكتوركس_فاكتوركس_كسمل_تشيك_كسد` | `facturx.facturx.xml_check_xsd` | دالة |
| `فاكتوركس_كونفيجور_سكريبت_تسجيل` | `facturx.configure_script_logging` | دالة |
| `فاكتوركس_ونتديد_ونتديد_4461_إلى_نص_كود` | `facturx.untdid.untdid4461_to_text_code` | دالة |
| `فاكتوركس_ونتديد_ونتديد_جلب_لابيل` | `facturx.untdid.untdid_get_label` | دالة |
| `فاكتوركس_بارس_كسمل_UBL_DATE_فورمات` | `facturx.parse_xml.UBL_DATE_FORMAT` | ثابت |
| `فاكتوركس_بارس_كسمل_فاكتوركس_DATE_فورمات` | `facturx.parse_xml.FACTURX_DATE_FORMAT` | ثابت |
| `فاكتوركس_سكريبتس_ويبسيرفيك_MAX_اتاتشمينتس` | `facturx.scripts.webservice.MAX_ATTACHMENTS` | ثابت |
| `فاكتوركس_فاكتوركس_SAXON_سيرفير_افتراضي_URL` | `facturx.facturx.SAXON_SERVER_DEFAULT_URL` | ثابت |
| `فاكتوركس_فاكتوركس_SAXON_سيرفير_مهلة` | `facturx.facturx.SAXON_SERVER_TIMEOUT` | ثابت |
| `فاكتوركس_فاكتوركس_زوجفيرد_فيلينام` | `facturx.facturx.ZUGFERD_FILENAME` | ثابت |
| `فاكتوركس_فاكتوركس_فاكتوركس_فيلينام` | `facturx.facturx.FACTURX_FILENAME` | ثابت |
| `فاكتوركس_فاكتوركس_فيرسيون` | `facturx.facturx.VERSION` | ثابت |
| `فاكتوركس_فاكتوركس_كريتور` | `facturx.facturx.CREATOR` | ثابت |
| `فاكتوركس_فاكتوركس_ورديركس_فيلينام` | `facturx.facturx.ORDERX_FILENAME` | ثابت |
