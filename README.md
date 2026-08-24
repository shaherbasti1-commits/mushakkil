# مُشَكِّل — Arabic Diacritization Web App

تطبيق ويب عربي بسيط لتشكيل النصوص باستخدام Flask وMishkal.

## تشغيل محليًا
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python app.py

ثم افتح http://127.0.0.1:5000

## Render
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app

Python: 3.11
