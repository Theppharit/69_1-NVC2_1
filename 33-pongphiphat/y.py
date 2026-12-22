# ===== ขั้นที่ 1: import และสร้างแอป =====
from flask import Flask, render_template_string

app = Flask(__name__)

# ===== ขั้นที่ 2: เทมเพลต HTML (HTML + CSS + Jinja2) =====
PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ web_name }}</title>
    <style>
        /* 2.1 รีเซ็ต + พื้นฐาน */
        * { margin: 0; padding: 0; box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        body { font-family: Tahoma, sans-serif; background: #F6F4EF; color: #2F3E46; }

        /* 2.2 เมนู */
        nav { display: flex; justify-content: space-between; align-items: center;
              background: #155ecc; padding: 1rem 2rem;
              position: sticky; top: 0; z-index: 1000; }
        nav .logo { color: #fff; font-weight: bold; font-size: 1.2rem; }
        nav a { color: #fff; text-decoration: none; margin-left: 1rem; }

        /* 2.3 ส่วนต้อนรับ */
        .hero { background: linear-gradient(135deg, #28dd7a, #a46fd4);
                color: #fff; padding: 100px 20px; text-align: center; }
        .hero h1 { font-size: 2.5rem; margin-bottom: 20px; }
        .hero a { display: inline-block; margin-top: 20px; padding: 10px 20px;
                  background: #fff; color: #000; text-decoration: none;
                  font-weight: bold; border-radius: 5px; }

        /* 2.4 เนื้อหาแต่ละส่วน */
        section { max-width: 800px; margin: 50px auto; padding: 20px; }
        section h2 { text-align: center; margin-bottom: 20px; color: #0d47a1; }

        /* 2.5 การ์ด */
        .cards { display: grid;
                 grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                 gap: 20px; }
        .card { background: #0d9c9c; padding: 20px; border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1); }
        .card h3 { margin-bottom: 10px; }

        /* 2.6 ส่วนท้าย */
        footer { background: #005be4; color: #fff; text-align: center; padding: 20px 0; }
    </style>
</head>
<body>

    <nav>
        <span class="logo">{{ web_name }}</span>
        <div>
            <a href="#home">หน้าแรก</a>
            <a href="#service">บริการ</a>
            <a href="#contact">ติดต่อเรา</a>
        </div>
    </nav>

    <div class="hero" id="home">
        <h1>ยินดีต้อนรับสู่ {{ web_name }}</h1>
        <p>{{ slogan }}</p>
        <a href="#service">ดูบริการของเรา</a>
    </div>

    <section id="service">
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
        <p style="text-align:center">อีเมล: {{ email }}</p>
    </section>

    <footer>
        <p>&copy; 2026 {{ web_name }} pongphiphat 68219100033</p>
    </footer>

</body>
</html>
"""


# ===== ขั้นที่ 3: route + ข้อมูล + ส่งเข้าเทมเพลต =====
@app.route("/")
def index():
    courses = [
        {"title": "Python เบื้องต้น", "desc": "เรียนพื้นฐานไปด้วยกัน"},
        {"title": "JavaScript เบื้องต้น", "desc": "มาเรียนด้วยกัน"},
        {"title": "C# เบื้องต้น", "desc": "มาเรียนด้วยกัน"},
    ]
    return render_template_string(
        PAGE,
        web_name="ห้องเรียนของนาย เบิร์ด",
        slogan="เรียนรู้การเขียนโปรแกรมจากศูนย์",
        courses=courses,
        email="pongphiphatyy@gmail.com",
    )


# ===== ขั้นที่ 4: รันเซิร์ฟเวอร์ =====
if __name__ == "__main__":
    app.run(debug=True)