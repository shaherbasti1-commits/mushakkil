from flask import Flask, render_template, request, jsonify
import mishkal.tashkeel

app = Flask(__name__)
vocalizer = mishkal.tashkeel.TashkeelClass()

@app.get('/')
def home():
    return render_template('index.html')

@app.post('/api/tashkeel')
def tashkeel():
    data = request.get_json(silent=True) or {}
    text = (data.get('text') or '').strip()
    if not text:
        return jsonify(ok=False, error='يرجى إدخال نص عربي.'), 400
    if len(text) > 20000:
        return jsonify(ok=False, error='النص طويل جدًا. الحد الأقصى 20,000 حرف.'), 400
    try:
        return jsonify(ok=True, result=vocalizer.tashkeel(text))
    except Exception as exc:
        return jsonify(ok=False, error=f'حدث خطأ أثناء التشكيل: {exc}'), 500

@app.get('/health')
def health():
    return jsonify(status='ok')

if __name__ == '__main__':
    import os
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
