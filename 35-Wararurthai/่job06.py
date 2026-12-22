from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ wed_name }}</title>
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
            line-height: 1.6;
            color: #333;
        }

        /* เมนูด้านบน */
        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background-color: #5aa2cc;
            padding: 1rem 2rem;
            position: sticky;
            top: 0;
            z-index: 1000;
        }

        nav .logo {
            font-size: 1.5rem;
            font-weight: bold;
            color: #ffffff;
        }

        nav a {
            text-decoration: none;
            color: #e7e40b;
            margin-left: 1rem;
            transition: color 0.3s ease;
        }

        nav a:hover {
            color: #ffffff;
        }

        /* ส่วนหัวข้อ */
        .hero {
            background: linear-gradient(135deg, #237f3a, #641294);
            color: #c08810;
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
            background-color: #7981c5;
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
            background-color: #d67e9c;
            padding: 24px;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(172, 51, 51, 0.1);
        }

        .card h3 {
            margin-bottom: 8px;
            color: #5f7785;
        }

        /* ส่วนท้าย */
        footer {
            background-color: #9c2fa1;
            color: #ffffff;
            text-align: center;
            padding: 24px;
        }
    </style>
</head>
<body>

<nav>
    <span class="logo">{{ wed_name }}</span>
    <div>
        <a href="#home">หน้าแรก</a>
        <a href="#about">เกี่ยวกับ</a>
        <a href="#services">บริการ</a>
        <a href="#contact">ติดต่อ</a>
    </div>
</nav>

<div class="hero" id="home">
    <h1>ยินดีต้อนรับสู่ {{ wed_name }}</h1>
    <p>{{ slogan }}</p>
    <a href="#services">ดูบริการ</a>
</div>

<section id="services">
    <h2>บริการของเรา</h2>
    <div class="cards">
        {% for course in courses %}
            <div class="card">
                <h3>{{ course.title }}</h3>
                <p>{{ course.desc }}</p>
            </div>
        {% endfor %}
    </div>
</section>

<section id="contact">
    <h2>ติดต่อเรา</h2>
    <p>อีเมล: {{ email }}</p>
</section>

<footer>
    <p>&copy; 2026 {{ wed_name }}. สงวนลิขสิทธิ์.</p>
</footer>

</body>
</html>
"""


@app.route("/")
def home():
    courses = [
        {"title": "Python เบื้องต้น", "desc": "เรียนรู้พื้นฐานการเขียนโปรแกรม Python ตั้งแต่เริ่มต้น"},
        {"title": "Python ระดับกลาง", "desc": "ฝึกเขียนโปรแกรมด้วยเงื่อนไข ลูป และฟังก์ชัน"},
        {"title": "HTML & CSS", "desc": "เรียนรู้การสร้างและตกแต่งเว็บไซต์ให้สวยงาม"}
    ]
    return render_template_string(
        PAGE,
        wed_name="ห้องเรียนฉัน",
        slogan="เรียนรู้การเขียนโปรแกรมจากศูนย์",
        courses=courses,
        email="song@gmail.com",
    )


if __name__ == "__main__":
    app.run(debug=True)
    