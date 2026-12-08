from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ web_name }}</title>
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
            color: #111111;
            line-height: 1.6;
        }

        /* เมนูด้านบน */
        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background-color: #ff9696;
            padding: 1rem 2rem;
            position: sticky;
            top: 0;
            z-index: 1000;
        }
        nav .logo {
            font-size: 1.5rem;
            font-weight: bold;
            color: #6200ff;
        }
        nav a {
            color: #203015;
            text-decoration: none;
            margin-left: 1rem;
            font-weight: 500;
        }
        nav a:hover {
            color: #d60a0a;
        }

        /* ส่วนหัว */
        .hero {
            background: linear-gradient(135deg, #3d0af5, #00fad0);
            color: #ffffff;
            text-align: center;
            padding: 100px 20px;
        }
        .hero h1 {
            font-size: 2.5rem;
            margin-bottom: 10px;
        }
        .hero a {
            display: inline-block;
            margin-top: 20px;
            padding: 12px 30px;
            background-color: #ffffff;
            color: #6200ff;
            text-decoration: none;
            border-radius: 30px;
            font-weight: bold;
        }
        .hero a:hover {
            background-color: #f0eaff;
        }

        /* เนื้อหาแต่ละส่วน */
        section {
            max-width: 960px;
            margin: 0 auto;
            padding: 60px 20px;
        }
        section h2 {
            text-align: center;
            font-size: 1.8rem;
            margin-bottom: 24px;
            color: #6200ff;
        }
        #about p,
        #contact p {
            text-align: center;
        }

        /* การ์ด */
        .cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 20px;
        }
        .card {
            background-color: #f5f5f5;
            padding: 24px;
            border-radius: 12px;
            box-shadow: 0 4px 8px rgba(10, 30, 214, 0.1);
        }
        .card h3 {
            margin-bottom: 10px;
            color: #1c78ad;
        }

        /* ส่วนท้าย */
        footer {
            background-color: #4c0edb;
            color: #ffffff;
            text-align: center;
            padding: 24px 16px;
        }
    </style>
</head>
<body>

<nav>
    <span class="logo">{{ web_name }}</span>
    <div>
        <a href="#home">หน้าแรก</a>
        <a href="#about">เกี่ยวกับเรา</a>
        <a href="#services">บริการ</a>
        <a href="#contact">ติดต่อเรา</a>
    </div>
</nav>

<div class="hero" id="home">
    <h1>ยินดีต้อนรับสู่ {{ web_name }}</h1>
    <p>{{ slogan }}</p>
    <a href="#services">ดูบริการของเรา</a>
</div>

<section id="about">
    <h2>เกี่ยวกับเรา</h2>
    <p>{{ about_text }}</p>
</section>

<section id="services">
    <h2>บริการของเรา</h2>
    <div class="cards">
        {% for c in courses %}
            <div class="card">
                <h3>{{ c.title }}</h3>
                <p>{{ c.desc }}</p>
            </div>
        {% endfor %}
    </div>
</section>

<section id="contact">
    <h2>ติดต่อเรา</h2>
    <p>อีเมล: {{ email }}</p>
</section>

<footer>
    <p>&copy; 2026 {{ web_name }} | ketsiree 68219100082</p>
</footer>

</body>
</html>
"""


@app.route("/")
def index():
    courses = [
        {"title": "Python เบื้องต้น", "desc": "เรียนรู้พื้นฐานการเขียนโปรแกรม ตัวแปร เงื่อนไข และการสร้างเว็บด้วย Flask"},
        {"title": "JavaScript เบื้องต้น", "desc": "เพิ่มการโต้ตอบให้หน้าเว็บ ใช้งาน DOM และพื้นฐานตรรกะการเขียนโค้ด"},
        {"title": "HTML & CSS เบื้องต้น", "desc": "ออกแบบโครงสร้างเว็บ จัดเลย์เอาต์ และตกแต่งหน้าเว็บให้สวยงาม"},
    ]
    return render_template_string(
        PAGE,
        web_name="Ketsiree Learn",
        slogan="เริ่มต้นเขียนโค้ดและสร้างเว็บไซต์ได้ง่าย ๆ จากศูนย์",
        about_text="แพลตฟอร์มรวบรวมบทเรียนและคอร์สพื้นฐานด้านการพัฒนาเว็บไซต์สำหรับผู้เริ่มต้น",
        courses=courses,
        email="ketsiree.16040@gmail.com",
    )


if __name__ == "__main__":
    app.run(debug=True)