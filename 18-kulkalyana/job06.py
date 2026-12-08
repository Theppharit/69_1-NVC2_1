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
            font-family: "Sarabun", "Tahoma", sans-serif;
            color: #333;
            line-height: 1.6;
        }

        /* เมนูด้านบน */
        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background-color: #f8f8f8;
            padding: 1rem 2rem;
            position: sticky;
            top: 0;
            z-index: 1000;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        }
        nav .logo {
            color: #338cc0;
            font-size: 1.2rem;
            font-weight: bold;
        }
        nav a {
            color: #a652eb;
            text-decoration: none;
            margin-left: 1rem;
        }
        nav a:hover {
            color: #aad482;
        }

        /* ส่วนหัวข้อใหญ่ */
        .hero {
            background: linear-gradient(135deg, #e6e47c, #c77ace);
            color: #0066ff;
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
            background-color: #5428ce;
            color: #ffffff;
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
            color: #0065fd;
        }

        /* การ์ด */
        .cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 20px;
        }
        .card {
            background-color: #86e78b;
            padding: 24px;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.15);
        }
        .card h3 {
            margin-bottom: 8px;
            color: #456596;
        }

        /* ส่วนท้าย */
        footer {
            background-color: #5428ce;
            color: #ffffff;
            text-align: center;
            padding: 24px;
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
        <h1>ยินดีต้อนรับสู่{{ web_name }}</h1>
        <p>{{ slogan }}</p>
        <a href="#services">ดูบริการของเรา</a>
    </div>

    <section id="about">
        <h2>เกี่ยวกับเรา</h2>
        <p style="text-align: center;">แหล่งรวมคอร์สเรียนเขียนโปรแกรมพื้นฐาน เข้าใจง่าย เริ่มต้นได้แม้ไม่มีพื้นฐานมาก่อน</p>
    </section>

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
        <p style="text-align: center;">อีเมล: {{ email }}</p>
    </section>

    <footer>
        <p>&copy; 2026 กุลกัลยาณ์ สงวนลิขสิทธิ์.</p>
    </footer>

</body>
</html>
"""

@app.route("/")
def index():
    courses = [
        {"title": "Python เบื้องต้น", "desc": "เรียนพื้นฐานไปด้วยกัน"},
        {"title": "PHP เบื้องต้น", "desc": "เรียนพื้นฐานไปด้วยกัน"},
        {"title": "JavaScript เบื้องต้น", "desc": "เรียนพื้นฐานไปด้วยกัน"},
    ]
    return render_template_string(
        PAGE,
        web_name="กุลกัลยาณ์",
        slogan="เรียนรู้การเขียนโปรแกรมจากศูนย์",
        courses=courses,
        email="wamie2552@gmail.com"
    )

if __name__ == "__main__":
    app.run(debug=True)