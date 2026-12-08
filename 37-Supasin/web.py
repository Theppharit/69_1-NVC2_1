from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ web_name }}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Sarabun:wght@400;600;700&display=swap" rel="stylesheet">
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
            background-color: #FAF8F5;
            color: #1F242D;
            line-height: 1.7;
        }

        /* เมนูด้านบน */
        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background-color: #111827;
            border-bottom: 1px solid rgba(212, 175, 55, 0.25);
            padding: 1rem 2.5rem;
            position: sticky;
            top: 0;
            z-index: 1000;
            box-shadow: 0 4px 16px rgba(15, 23, 42, 0.18);
        }
        nav .logo {
            font-size: 1.4rem;
            font-weight: 700;
            color: #D4AF37;
            letter-spacing: 0.8px;
        }
        nav a {
            color: #E5E7EB;
            text-decoration: none;
            margin-left: 1.5rem;
            font-weight: 600;
            transition: color 0.25s ease;
        }
        nav a:hover {
            color: #E5C158;
        }

        /* ส่วนหัว */
        .hero {
            background: linear-gradient(135deg, #0F172A 0%, #1E293B 60%, #273449 100%);
            color: #FAF8F5;
            text-align: center;
            padding: 110px 20px;
            border-bottom: 2px solid rgba(212, 175, 55, 0.35);
        }
        .hero h1 {
            font-size: 2.6rem;
            margin-bottom: 14px;
            letter-spacing: 0.5px;
        }
        .hero p {
            color: #CBD5E1;
            font-size: 1.15rem;
            max-width: 640px;
            margin: 0 auto;
        }
        .hero a {
            display: inline-block;
            margin-top: 28px;
            padding: 12px 34px;
            background: linear-gradient(135deg, #D4AF37, #B89128);
            color: #0F172A;
            text-decoration: none;
            border-radius: 30px;
            font-weight: 700;
            box-shadow: 0 6px 20px rgba(212, 175, 55, 0.3);
            transition: transform 0.2s ease, box-shadow 0.2s ease, filter 0.2s ease;
        }
        .hero a:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 24px rgba(212, 175, 55, 0.42);
            filter: brightness(1.06);
        }

        /* เนื้อหาแต่ละส่วน */
        section {
            max-width: 980px;
            margin: 0 auto;
            padding: 68px 20px;
        }
        section h2 {
            text-align: center;
            font-size: 1.9rem;
            margin-bottom: 32px;
            color: #0F172A;
            position: relative;
        }
        section h2::after {
            content: "";
            display: block;
            width: 56px;
            height: 3px;
            background: linear-gradient(90deg, #D4AF37, #E5C158);
            margin: 10px auto 0;
            border-radius: 2px;
        }
        #about p,
        #contact p {
            text-align: center;
            color: #4B5563;
            font-size: 1.05rem;
        }

        /* การ์ด */
        .cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 24px;
        }
        .card {
            background-color: #FFFFFF;
            padding: 28px 24px;
            border-radius: 14px;
            border: 1px solid #EAE5DC;
            border-top: 3px solid #D4AF37;
            box-shadow: 0 6px 20px rgba(15, 23, 42, 0.06);
            transition: transform 0.25s ease, box-shadow 0.25s ease;
        }
        .card:hover {
            transform: translateY(-4px);
            box-shadow: 0 12px 28px rgba(15, 23, 42, 0.12);
        }
        .card h3 {
            margin-bottom: 10px;
            color: #1E293B;
            font-size: 1.2rem;
        }
        .card p {
            color: #4B5563;
        }

        /* ส่วนท้าย */
        footer {
            background-color: #111827;
            color: #CBD5E1;
            text-align: center;
            padding: 28px 20px;
            border-top: 1px solid rgba(212, 175, 55, 0.25);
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
    <p>&copy; 2026 {{ web_name }} Thanphisit 68219100027.</p>
</footer>

</body>
</html>

"""

@app.route("/")
def index():
    courses = [
        {"title": "Python เบื้องต้น", "desc": "ค้าขายไปด้วยกัน"},
        {"title": "JavaScript เบื้องต้น", "desc": "ค้าขายไปด้วยกัน"},
        {"title": "HTML & CSS เบื้องต้น", "desc": "ค้าขายไปด้วยกัน"},
    ]
    return render_template_string(
        PAGE,
        web_name="Bang KAS SHop",
        slogan="ค้าขายจากศูนย์ไปด้วยกัน",
        courses=courses,
        email="KASZAHA@GMAIL.COM"
    )

if __name__ == "__main__":
    app.run(debug=True)