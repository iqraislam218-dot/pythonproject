from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html>
    <body style="background:#0a1628;color:white;font-family:Georgia;margin:0;padding:0">
    <nav style="background:#00bcd4;padding:15px 30px;display:flex;justify-content:space-between">
      <span style="font-size:24px;font-weight:bold;color:#0a1628">Iqra Flask App</span>
      <span style="color:#0a1628">Home | Routes | About</span>
    </nav>
    <div style="text-align:center;margin-top:60px">
      <h1 style="color:#00bcd4;font-size:50px">Iqra Python Flask App 🐍</h1>
      <p style="font-size:20px">Built with Python Flask | Running in Docker</p>
      <hr style="border:1px solid #00bcd4;width:50%">
    </div>
    <div style="display:flex;justify-content:center;gap:20px;margin-top:40px;flex-wrap:wrap">
      <div style="background:#0d2137;padding:25px;border-radius:10px;width:180px;border:1px solid #00bcd4;text-align:center">
        <h2 style="color:#00bcd4">🐍</h2>
        <h3 style="color:#00bcd4">Python 3.9</h3><p>Backend Language</p>
      </div>
      <div style="background:#0d2137;padding:25px;border-radius:10px;width:180px;border:1px solid #00bcd4;text-align:center">
        <h2 style="color:#00bcd4">🐳</h2>
        <h3 style="color:#00bcd4">Docker</h3><p>Containerized</p>
      </div>
    </div>
    <footer style="text-align:center;margin-top:60px;padding:20px;background:#00bcd4">
      <p style="color:#0a1628;margin:0">© 2024 Iqra Islam — All Rights Reserved</p>
    </footer>
    </body></html>'''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
