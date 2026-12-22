from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{web_name}}</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        html {
            scroll-behavior: smooth;
        }
        body {
            font-family: "Saraban", "Tahoma", sans-serif;
            color: #333;
            line-height: 1.6;
        }

        /* เมนูนำทาง */
        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background-color: #222;
            padding: 1rem 2rem;
            position: sticky;
            top: 0;
            z-index: 1000;
        }
        nav .logo {
            color: #fff;
            font-size: 1.2rem;
            font-weight: bold;
        }
        nav a {
            color: #d5d5d5;
            text-decoration: none;
            margin-left: 1rem;
        }
        nav a:hover {
            color: #f53d3d;
        }

        /* ส่วนหัวข้อใหญ่ */
        .hero {
            background: linear-gradient(135deg, #eba5e1, #374666);
            color: #fff;
            padding: 100px 20px;
            text-align: center;
        }
        .hero h1 {
            font-size: 2.5rem;
            margin-bottom: 10px;
        }
        .hero a {
            display: inline-block;
            margin-top: 24px;
            padding: 12px 28px;
            background-color: #fff;
            color: #115277;
            text-decoration: none;
            font-weight: bold;
            border-radius: 30px;
        }

        /* เนื้อหาแต่ละส่วน */
        section {
            max-width: 960px;
            margin: 0 auto;
            padding: 60px 20px;
        }
        section h2 {
            text-align: center;
            margin-bottom: 30px;
            color: #115277;
        }

        /* การ์ด */
        .cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 20px;
        }
        .card {
            background-color: #f4ecec;
            padding: 24px;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        .card h3 {
            margin-bottom: 8px;
            color: #115277;
        }

        /* ส่วนท้าย */
        footer {
            background-color: #814e4e;
            color: #fff;
            text-align: center;
            padding: 20px;
            margin-top: 24px;
        }
    </style>
</head>
<body>

<nav>
    <span class="logo">{{web_name}}</span>
    <div>
        <a href="#home">หน้าแรก</a>
        <a href="#about">เกี่ยวกับเรา</a>
        <a href="#services">บริการ</a>
        <a href="#contact">ติดต่อเรา</a>
    </div>
</nav>

<div class="hero" id="home">
    <h1>{{web_name}}</h1>
    <p>{{slogan}}</p>
    <a href="#services">ดูบริการ</a>
</div>

<section id="about">
    <h2>เกี่ยวกับเรา</h2>
    <p>ยินดีต้อนรับสู่ {{web_name}} พื้นที่รวมเรื่องเรียน โค้ด ของอร่อย และโมเมนต์สนุก ๆ ของแก๊งเรา</p>
</section>

<section id="services">
    <h2>บริการของเรา</h2>
    <div class="cards">
        {% for c in courses %}
        <div class="card">
            <h3>{{c.title}}</h3>
            <p>{{c.desc}}</p>
        </div>
        {% endfor %}
    </div>
</section>

<section id="contact">
    <h2>ติดต่อเรา</h2>
    <p>อีเมล: {{email}}</p>
</section>

<footer>
    <p>&copy; 2026 {{web_name}}. Papitchaya 68219100023.</p>
</footer>

</body>
</html>
"""

@app.route("/")
def index():
    courses = [
        {"title": "python เบื้องต้น", "desc": "เริ่มเขียนโค้ดแบบชิล ๆ เข้าใจง่าย ไม่ต้องกลัวเออเรอร์"},
        {"title": "พิกัดลาบ", "desc": "ชี้เป้าของแซ่บสายกิน เตรียมท้องว่างแล้วไปลุยลาบกับรุ้ง"},
        {"title": "อ้อมแอ้ม", "desc": "มุมน่ารักสายซัพพอร์ต อัปเดตความคลั่งรักสไตล์แอ้มอี้และจองกุก"},
        {"title": "น้ำน่าน", "desc": "ไฮไลต์ประจำแก๊งที่ต้องตามลุ้นกันทุกวันว่าน้ำน่านเป็นแฟนใคร"}
    ]

    return render_template_string(
        PAGE,
        web_name="เว็บของ น้ำสุดสวย",
        slogan="สวย เก่ง ครบเครื่อง เรื่องเรียนและของอร่อยสไตล์น้ำสุดสวย",
        courses=courses,
        email="Papitchaya@gmail.com"
    )

if __name__ == "__main__":
    app.run(debug=True)