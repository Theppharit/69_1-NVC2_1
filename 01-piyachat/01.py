
import http.server
import webbrowser
import threading

html = """
<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<title>Green Day</title>
<style>
body {
    margin: 0;
    font-family: Arial;
    background: #f4f8ef;
    color: #315b3b;
    text-align: center;
}
header {
    background: #39734b;
    color: white;
    padding: 25px;
}
nav {
    background: #dcebd4;
    padding: 18px;
}
nav a {
    color: #315b3b;
    text-decoration: none;
    margin: 15px;
}
section {
    padding: 30px;
}
.products {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 20px;
}
.card {
    background: white;
    width: 200px;
    padding: 20px;
    border-radius: 15px;
}
button {
    background: #39734b;
    color: white;
    padding: 10px;
    border: none;
    border-radius: 10px;
}
footer {
    background: #315b3b;
    color: white;
    padding: 20px;
}
</style>
</head>
<body>

<header>
<h1>Green Day</h1>
<p>ร้านค้าสินค้ารักษ์โลก</p>
</header>

<nav>
<a href="#home">หน้าแรก</a>
<a href="#about">เกี่ยวกับเรา</a>
<a href="#product">สินค้า</a>
<a href="#contact">ติดต่อเรา</a>
</nav>

<section id="home">
<h2>ยินดีต้อนรับสู่ Green Day</h2>
<p>เริ่มต้นดูแลโลกได้จากสิ่งเล็ก ๆ</p>
<p>ลดขยะ ลดพลาสติก เพื่อโลกที่น่าอยู่</p>
</section>

<section id="about">
<h2>เกี่ยวกับเรา</h2>
<p>ร้านจำหน่ายสินค้าที่เป็นมิตรต่อสิ่งแวดล้อม</p>
</section>

<section id="product">
<h2>สินค้าแนะนำ</h2>
<div class="products">

<div class="card">
<h2>👜</h2>
<h3>ถุงผ้ารักษ์โลก</h3>
<p>ราคา 59 บาท</p>
<button onclick="alert('คุณเลือกถุงผ้า')">เลือกสินค้า</button>
</div>

<div class="card">
<h2>🥤</h2>
<h3>แก้วน้ำใช้ซ้ำ</h3>
<p>ราคา 89 บาท</p>
<button onclick="alert('คุณเลือกแก้วน้ำ')">เลือกสินค้า</button>
</div>

<div class="card">
<h2>🍱</h2>
<h3>กล่องอาหาร</h3>
<p>ราคา 79 บาท</p>
<button onclick="alert('คุณเลือกกล่องอาหาร')">เลือกสินค้า</button>
</div>

</div>
</section>

<section id="contact">
<h2>ติดต่อเรา</h2>
<p>ผู้จัดทำ: ปิยฉัตร เคยพุดซา</p>
<p>วิทยาลัยอาชีวศึกษานครราชสีมา</p>
</section>

<footer>
<p>Green Day © 2026</p>
</footer>

</body>
</html>
"""

class Website(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

def open_browser():
    webbrowser.open("http://127.0.0.1:8000")

server = http.server.HTTPServer(("127.0.0.1", 8000), Website)

print("Green Day Website is running!")
print("http://127.0.0.1:8000")

threading.Timer(1, open_browser).start()
server.serve_forever()
