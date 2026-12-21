from flask import Flask, request, render_template_string, g
import sqlite3, os

app = Flask(__name__)
DB = os.path.join(os.path.dirname(__file__), 'app.db')

BLOCKED = [' ', '--', '#', 'union', 'or', 'and']

def get_db():
    db = getattr(g, '_db', None)
    if db is None:
        db = g._db = sqlite3.connect(DB)
    return db

@app.teardown_appcontext
def close_db(exc):
    db = getattr(g, '_db', None)
    if db is not None:
        db.close()

def is_blocked(s):
    low = s.lower()
    for b in BLOCKED:
        if b in low:
            return b
    return None

TPL = """
<!doctype html><html><head><meta charset="utf-8"><title>Katalog Toko</title>
<style>body{font-family:Arial,sans-serif;max-width:760px;margin:40px auto;padding:0 16px;background:#fafafa}
.card{background:#fff;border:1px solid #ddd;border-radius:8px;padding:20px;margin:16px 0}
input{padding:8px;width:70%}button{padding:8px 14px}
.muted{color:#666}</style></head><body>
<h1>Katalog Toko Sekolah</h1>
<div class="card">
  <form method="GET" action="/item">
    <input name="id" placeholder="Masukkan ID barang (contoh: 1)" value="{{qid}}">
    <button type="submit">Cari</button>
  </form>
</div>
<div class="card">{{content|safe}}</div>
<p class="muted">Endpoint API juga tersedia di <code>/item?id=...</code></p>
</body></html>
"""

@app.route('/')
def index():
    return render_template_string(TPL, qid='', content='<p>Silakan cari barang berdasarkan ID.</p>')

@app.route('/item')
def item():
    qid = request.args.get('id','')
    bad = is_blocked(qid)
    if bad:
        return render_template_string(TPL, qid=qid, content='<p style="color:#b00">Input ditolak oleh filter keamanan.</p>'), 400
    query = f"SELECT name, price FROM items WHERE id='{qid}'"
    try:
        cur = get_db().execute(query)
        row = cur.fetchone()
        if row:
            return render_template_string(TPL, qid=qid, content=f'<h3>Hasil</h3><p>Nama: <b>{row[0]}</b><br>Harga: Rp{row[1]}</p>')
        else:
            return render_template_string(TPL, qid=qid, content='<p>Barang tidak ditemukan.</p>')
    except Exception:
        return render_template_string(TPL, qid=qid, content='<p>Terjadi kesalahan pada query.</p>'), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
