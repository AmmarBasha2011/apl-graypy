# مكتبة graypy للغة APL

مكتبة graypy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `graypy`.

## التثبيت

```
عمار مكتبة تحميل graypy
```

أو من داخل مشروعك:

```apl
استورد graypy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `graypy`، فلازم تكون متسطبة:

```
pip install graypy
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 19، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جريبي_هاندلير_GELF_ترونكاتينج_تشونكير` | `graypy.handler.GELFTruncatingChunker` | دالة |
| `جريبي_هاندلير_GELF_ترونكاتينج_تشونكير_جين_مقطع_وفيرفلو_جيلف_سجل` | `graypy.handler.GELFTruncatingChunker.gen_chunk_overflow_gelf_log` | دالة |
| `جريبي_هاندلير_GELF_ترونكاتينج_تشونكير_مقطع_ميساج` | `graypy.handler.GELFTruncatingChunker.chunk_message` | دالة |
| `جريبي_هاندلير_GELF_ترونكاتيون_فيلور_وارنينج` | `graypy.handler.GELFTruncationFailureWarning` | دالة |
| `جريبي_هاندلير_GELF_مقطع_وفيرفلو_وارنينج` | `graypy.handler.GELFChunkOverflowWarning` | دالة |
| `جريبي_هاندلير_GELF_وارنينج_تشونكير` | `graypy.handler.GELFWarningChunker` | دالة |
| `جريبي_هاندلير_GELF_وارنينج_تشونكير_مقطع_ميساج` | `graypy.handler.GELFWarningChunker.chunk_message` | دالة |
| `جريبي_هاندلير_أساس_GELF_تشونكير` | `graypy.handler.BaseGELFChunker` | دالة |
| `جريبي_هاندلير_أساس_GELF_تشونكير_مقطع_ميساج` | `graypy.handler.BaseGELFChunker.chunk_message` | دالة |
| `جريبي_هاندلير_أساس_GELF_هاندلير` | `graypy.handler.BaseGELFHandler` | دالة |
| `جريبي_هاندلير_أساس_GELF_هاندلير_ماك_بيكل` | `graypy.handler.BaseGELFHandler.makePickle` | دالة |
| `جريبي_هاندلير_جيلفتكب_هاندلير` | `graypy.handler.GELFTCPHandler` | دالة |
| `جريبي_هاندلير_جيلفتكب_هاندلير_ماك_بيكل` | `graypy.handler.GELFTCPHandler.makePickle` | دالة |
| `جريبي_هاندلير_جيلفتلس_هاندلير` | `graypy.handler.GELFTLSHandler` | دالة |
| `جريبي_هاندلير_جيلفتلس_هاندلير_ماك_سوكيت` | `graypy.handler.GELFTLSHandler.makeSocket` | دالة |
| `جريبي_هاندلير_جيلفهتب_هاندلير` | `graypy.handler.GELFHTTPHandler` | دالة |
| `جريبي_هاندلير_جيلفهتب_هاندلير_يميت` | `graypy.handler.GELFHTTPHandler.emit` | دالة |
| `جريبي_هاندلير_جيلفودب_هاندلير` | `graypy.handler.GELFUDPHandler` | دالة |
| `جريبي_هاندلير_جيلفودب_هاندلير_سيند` | `graypy.handler.GELFUDPHandler.send` | دالة |
| `جريبي_LAN_CHUNK` | `graypy.LAN_CHUNK` | ثابت |
| `جريبي_WAN_CHUNK` | `graypy.WAN_CHUNK` | ثابت |
| `جريبي_هاندلير_GELF_MAX_CHUNK_رقم` | `graypy.handler.GELF_MAX_CHUNK_NUMBER` | ثابت |
| `جريبي_هاندلير_LAN_CHUNK` | `graypy.handler.LAN_CHUNK` | ثابت |
| `جريبي_هاندلير_WAN_CHUNK` | `graypy.handler.WAN_CHUNK` | ثابت |
