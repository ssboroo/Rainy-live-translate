# RAINY LIVE TRANSLATE

TA-LiveSub (MIT) дээр суурилсан Windows хадмал орчуулгын төсөл. Дэлгэцийн дүрс, OCR, дууны оролт, хадмал харуулах цонх болон орчуулгын модулиуд [talivesub](talivesub) хавтсанд бий. Орчуулгын заавар монгол кирилл бичвэрийг зорилтот хэлээр сонгодог.

## Ажиллуулах

Windows дээр Python 3.11 ашиглан төслийн үндсэн хавтсанд ажиллуулна.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run.py
```

## Англиас монгол руу дотоод загвараар турших

Нэмэлт [CTranslate2 модуль](talivesub/mongolian_ct2.py) ашиглахдаа тохирох загварын хавтсанд `model.bin`, `config.json`, `source.model`, `target.model` файлыг бэлтгэнэ. Модуль загварыг автоматаар татахгүй.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-mongolian.txt
.\.venv\Scripts\python.exe -m scripts.benchmark_mongolian C:\models\en-mn
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Хэмжилтийн скрипт загвар ачаалах хугацаа болон таван өгүүлбэрийн үр дүнг гаргана. Хоёр автомат тест нь программын нэр, орчуулгын зааврыг шалгадаг. Бодит ярианы хоцролт, орчуулгын чанар болон Windows дээрх бүтэн ажиллагааг тусад нь туршина.

[Эх төслийн MIT лиценз](LICENSE)
