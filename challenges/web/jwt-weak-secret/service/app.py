from flask import Flask, request, make_response, redirect, render_template_string
import jwt, datetime, os

app = Flask(__name__)
# SECRET is loaded from environment in production
SECRET = os.environ.get('JWT_SECRET', 'CHANGE_ME_IN_PROD')

FLAG = os.environ.get('FLAG', 'flag{INI_CONTOH_JANGAN_DISUBMIT}')

TPL = """
<!doctype html>
<html><head><meta charset="utf-8"><title>Portal Guru</title>
<style>body{font-family:Arial,sans-serif;max-width:760px;margin:40px auto;padding:0 16px;background:#f5f7fb;color:#222}
.card{background:#fff;border:1px solid #ddd;border-radius:8px;padding:20px;margin:16px 0}
input{padding:8px;margin:4px 0;width:100%;box-sizing:border-box}
button{padding:10px 16px;background:#1f6feb;color:#fff;border:0;border-radius:6px;cursor:pointer}
.muted{color:#666;font-size:14px} code{background:#eee;padding:2px 5px;border-radius:4px}</style></head>
<body>
<h1>Portal Guru</h1>
<p class="muted">Sistem informasi nilai internal. Login sebagai guru untuk melihat dashboard.</p>
<div class="card">{{content|safe}}</div>
</body></html>
"""

@app.route('/')
def index():
    token = request.cookies.get('session','')
    user = None
    role = None
    if token:
        try:
            data = jwt.decode(token, SECRET, algorithms=['HS256'])
            user = data.get('user')
            role = data.get('role')
        except Exception:
            pass
    if not user:
        body = """
        <h2>Login</h2>
        <form method="POST" action="/login">
          <label>Username</label><input name="username" placeholder="nama pengguna">
          <label>Password</label><input name="password" type="password" placeholder="password">
          <p><button type="submit">Masuk</button></p>
        </form>
        <p class="muted">Akun demo: <code>siswa</code> / <code>siswa123</code></p>
        """
        return render_template_string(TPL, content=body)
    if role == 'admin':
        body = f"<h2>Dashboard Admin</h2><p>Selamat datang, {user}.</p><p>Flag: <code>{FLAG}</code></p><p><a href='/logout'>Logout</a></p>"
    else:
        body = f"<h2>Dashboard Siswa</h2><p>Halo, {user}. Kamu login sebagai <b>{role}</b>.</p><p>Belum ada nilai yang bisa ditampilkan.</p><p><a href='/logout'>Logout</a></p>"
    return render_template_string(TPL, content=body)

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username','')
    password = request.form.get('password','')
    if username == 'siswa' and password == 'siswa123':
        token = jwt.encode({'user':'siswa','role':'student'}, SECRET, algorithm='HS256')
        resp = make_response(redirect('/'))
        resp.set_cookie('session', token)
        return resp
    return render_template_string(TPL, content='<h2>Login gagal</h2><p>Username/password salah.</p><p><a href="/">Kembali</a></p>'), 401

@app.route('/logout')
def logout():
    resp = make_response(redirect('/'))
    resp.set_cookie('session','',expires=0)
    return resp

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
