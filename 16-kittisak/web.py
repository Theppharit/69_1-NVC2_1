from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """


<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{web_name}}</title>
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
            font-family: 'Sarabun', Tahoma, sans-serif;
            color: #2F3E46;
            background-color: #F6F4EF;
            line-height: 1.6;
        }
        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background-color: #2F3E46;
            padding: 1rem 2rem;
            position: sticky;
            top: 0;
            z-index: 1000;
            box-shadow: 0 2px 8px rgba(47, 62, 70, 0.12);
        }
        nav .logo {
            color: #F6F4EF;
            font-size: 1.2rem;
            font-weight: bold;
            letter-spacing: 0.5px;
        }
        nav a {
            color: #E8ECE7;
            text-decoration: none;
            margin-left: 1.25rem;
            transition: color 0.2s ease;
        }
        nav a:hover {
            color: #A3C1AD;
        }

        /* ส่วนหัวข้อใหญ่ */
        .hero {
            background: linear-gradient(135deg, #E2E8DF 0%, #B7CBBF 100%);
            color: #2F3E46;
            padding: 96px 20px;
            text-align: center;
        }
        .hero h1 {
            font-size: 2.5rem;
            margin-bottom: 12px;
            color: #233138;
        }
        .hero p {
            max-width: 680px;
            margin: 0 auto;
            color: #3E5259;
        }
        .hero a {
            display: inline-block;
            margin-top: 26px;
            padding: 12px 30px;
            background-color: #354F52;
            color: #FFFFFF;
            text-decoration: none;
            font-weight: bold;
            border-radius: 30px;
            transition: background-color 0.2s ease, transform 0.2s ease;
        }
        .hero a:hover {
            background-color: #52796F;
            transform: translateY(-2px);
        }

        /* เนื้อหาแต่ละส่วน */
        section {
            max-width: 960px;
            margin: 0 auto;
            padding: 60px 20px;
        }
        section h2 {
            margin-bottom: 28px;
            color: #354F52;
            text-align: center;
            font-size: 1.8rem;
        }
        section > p {
            text-align: center;
            color: #4A5D63;
            max-width: 720px;
            margin: 0 auto;
        }

        /* การ์ด */
        .cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 20px;
        }
        .card {
            background-color: #FFFFFF;
            padding: 24px;
            border-radius: 12px;
            border: 1px solid #E3E7E1;
            box-shadow: 0 4px 12px rgba(47, 62, 70, 0.06);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .card:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(47, 62, 70, 0.1);
        }
        .card h3 {
            margin-bottom: 8px;
            color: #354F52;
        }
        .card p {
            color: #52646A;
        }

        /* ส่วนท้าย */
        footer {
            background-color: #2F3E46;
            color: #E8ECE7;
            text-align: center;
            padding: 24px;
            margin-top: 20px;
        }
    </style>
</head>

<body>

<nav>
    <span class="logo">{{webname}}</span>
    <div>
        <a href="#home">หน้าแรก</a>
        <a href="#about">เกี่ยวกับเรา</a>
        <a href="#service">บริการ</a>
        <a href="#contact">ติดต่อเรา</a>
    </div>
</nav>

<div class="hero" id="home">
    <h1>ยินดีต้อนรับสู่ {{webname}}</h1>
    <p>Lorem, ipsum dolor sit amet consectetur adipisicing elit. Maiores officiis nostrum corrupti iste beatae nihil et distinctio facere deserunt ab sint non, facilis vero a eius numquam dicta ducimus sunt?</p>
    <a href="#service">ดูบริการของเรา</a>
</div>

<section id="about">
    <h2>เกี่ยวกับเรา</h2>
    <p>Bangkas Shop มุ่งมั่นให้บริการและสินค้าคุณภาพดีในราคาที่เป็นกันเอง พร้อมดูแลลูกค้าทุกท่านอย่างใส่ใจ</p>
</section>

<section id="service">
    <h2>บริการของเรา</h2>
    <div class="cards">
    
    {}
        <div class="card">
            <h3>ข้อความต้อนรับ</h3>
            <p class="lorem">Lorem ipsum dolor sit amet consectetur adipisicing elit. Quisquam, voluptatum.</p>
        </div>
    </div>
</section>

<section id="contact">
    <h2>ติดต่อเรา</h2>
    <p>อีเมล</p>
</section>

<footer>
    <p>&copy; 2026 Bangkas Shop สงวนสิทธิ์</p>
</footer>

</body>
</html>
"""

@app.route('/')
def index():
    courses = [
        {
            "title": "Python เบื้องต้น",
            "desc": "เรียนพื้นฐานไปด้วยกัน"
        }
    ]
    return render_template_string(
        PAGE,
        webname="ห้องเรียนโค้ดดิ้ง",
        slogan="เรียนรู้การสร้างเว็บไซต์ตั้งแต่ 0 ",
        courses=courses,
        email="fokas060@gmail.com"
    )

if __name__ == "__main__":
    app.run(debug=True)
        