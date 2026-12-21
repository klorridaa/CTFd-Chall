from flask import Flask, request, render_template_string, abort
import base64

app = Flask(__name__)

NOTES = {
    1001: {'title':'Jadwal Piket', 'body':'Senin: Andi, Budi. Selasa: Citra, Dewi. Jangan lupa bawa sapu.'},
    1002: {'title':'Pengumuman Rapat', 'body':'Rapat OSIS Jumat pukul 15.00 di ruang multimedia.'},
    1003: {'title':'Menu Kantin', 'body':'Nasi goreng 15k, es teh 5k, mie ayam 12k.'},
    1007: {'title':'Catatan Admin', 'body':'Server backup dijadwalkan tiap malam pukul 23.00.'},
    1015: {'title':'Daftar Inventaris', 'body':'Proyektor 2 unit, kabel HDMI 5 buah, speaker 1 unit.'},
    1042: {'title':'Catatan Rahasia', 'body': 'Jangan bagikan ini: flag{1d0r_b4s364_3num3r4t3_h3u0d}'},
}

def enc_id(n): return base64.urlsafe_b64encode(str(n).encode()).decode()
def dec_id(s):
    try:
        return int(base64.urlsafe_b64decode(s.encode()).decode())
    except Exception:
        return None

TPL = """
<!doctype html>
<html><head><meta charset="utf-8"><title>Portal Catatan Kelas</title>
<style>
body{font-family:Arial,sans-serif;max-width:760px;margin:40px auto;padding:0 16px;background:#f7f7f7;color:#222}
.card{background:#fff;border:1px solid #ddd;border-radius:8px;padding:20px;margin:16px 0}
a{color:#0a58ca;text-decoration:none}
ul li{margin:8px 0}
.muted{color:#666;font-size:14px}
</style></head>
<body>
<h1>Portal Catatan Kelas</h1>
<p class="muted">Aplikasi catatan internal kelas. Pilih catatan yang tersedia.</p>
<div class="card">
  {{content|safe}}
</div>
</body></html>
"""

@app.route('/')
def index():
    items = []
    for nid in [1001,1002,1003,1007,1015]:
        n = NOTES[nid]
        items.append(f"<li><a href='/note?id={enc_id(nid)}'>{n['title']}</a></li>")
    body = '<h2>Daftar Catatan</h2><ul>' + ''.join(items) + '</ul>'
    return render_template_string(TPL, content=body)

@app.route('/note')
def note():
    raw = request.args.get('id','')
    nid = dec_id(raw)
    if nid is None or nid not in NOTES:
        return render_template_string(TPL, content='<h2>Catatan tidak ditemukan</h2><p>ID tidak valid.</p>'), 404
    n = NOTES[nid]
    body = f"<h2>{n['title']}</h2><p>{n['body']}</p><p><a href='/'>Kembali</a></p>"
    return render_template_string(TPL, content=body)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
