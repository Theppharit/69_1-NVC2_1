
from flask import Flask, render_template_string

app = Flask(__name__)

# =========================
# รูปแบบเว็บไซต์และ CSS
# =========================

PAGE = """
<!DOCTYPE html>
<html lang="th">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Green Tree</title>

    <style>

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Tahoma, sans-serif;
            background-color: #f1f8e9;
            color: #333;
        }

        header {
            background-color: #2e7d32;
            color: white;
            padding: 30px 15px;
            text-align: center;
        }

        header h1 {
            font-size: 35px;
            margin-bottom: 8px;
        }

        nav {
            background-color: #1b5e20;
            padding: 18px;
            text-align: center;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin: 10px 12px;
            font-size: 16px;
            display: inline-block;
            transition: 0.3s;
        }

        nav a:hover {
            color: #c5e1a5;
            transform: translateY(-2px);
        }

        main {
            padding: 30px 20px;
            text-align: center;
            min-height: 350px;
        }

        h2 {
            color: #2e7d32;
            margin-bottom: 15px;
        }

        .banner {
            background-color: #dcedc8;
            padding: 45px 20px;
            border-radius: 15px;
            margin: 20px auto 35px;
            max-width: 900px;
        }

        .banner p {
            line-height: 1.8;
        }

        .container {
            display: flex;
            justify-content: center;
            flex-wrap: wrap;
            gap: 22px;
            margin: 25px auto;
            max-width: 1100px;
        }

        .card {
            background-color: white;
            width: 230px;
            padding: 25px 20px;
            border-radius: 15px;
            box-shadow: 0 3px 10px #cccccc;
            transition: 0.3s;
        }

        .card:hover {
            transform: translateY(-7px);
            box-shadow: 0 6px 15px #aaaaaa;
        }

        .card h3 {
            color: #2e7d32;
            margin-bottom: 12px;
        }

        .card p {
            line-height: 1.7;
            margin-bottom: 8px;
        }

        .btn {
            display: inline-block;
            background-color: #2e7d32;
            color: white;
            padding: 12px 25px;
            text-decoration: none;
            border-radius: 8px;
            margin-top: 18px;
            transition: 0.3s;
        }

        .btn:hover {
            background-color: #1b5e20;
        }

        .info {
            background-color: white;
            padding: 30px;
            border-radius: 15px;
            max-width: 700px;
            margin: 20px auto;
            line-height: 1.9;
            box-shadow: 0 3px 10px #cccccc;
        }

        .info h3 {
            color: #2e7d32;
            margin: 15px 0;
        }

        footer {
            background-color: #1b5e20;
            color: white;
            text-align: center;
            padding: 20px;
            margin-top: 20px;
        }

        /* รองรับหน้าจอมือถือ */

        @media screen and (max-width: 600px) {

            header h1 {
                font-size: 28px;
            }

            nav {
                padding: 12px 5px;
            }

            nav a {
                margin: 8px;
                font-size: 14px;
            }

            main {
                padding: 20px 12px;
            }

            .card {
                width: 100%;
                max-width: 320px;
            }

            .info {
                padding: 20px;
            }
        }

    </style>
</head>

<body>

<header>
    <h1>🌳 Green Tree</h1>
    <p>ร้านขายต้นไม้และบริการปลูกต้นไม้</p>
</header>

<nav>
    <a href="/">หน้าแรก</a>
    <a href="/products">ต้นไม้ของเรา</a>
    <a href="/services">บริการของเรา</a>
    <a href="/about">เกี่ยวกับเรา</a>
    <a href="/contact">ติดต่อเรา</a>
</nav>

<main>
    {{ content | safe }}
</main>

<footer>
    <p>Green Tree | เติมเต็มพื้นที่สีเขียวให้กับคุณ</p>
</footer>

</body>
</html>
"""


# =========================
# หน้าแรก
# =========================

@app.route("/")
def home():

    content = """
    <div class="banner">

        <h2>ยินดีต้อนรับสู่ Green Tree</h2>

        <p>เติมเต็มพื้นที่สีเขียว ด้วยต้นไม้ที่คุณชื่นชอบ</p>

        <p>เลือกต้นไม้ที่ใช่ เพิ่มความสดชื่นให้กับบ้านของคุณ</p>

        <a href="/products" class="btn">เลือกชมต้นไม้</a>

    </div>

    <h2>🌱 ทำไมต้องเลือก Green Tree</h2>

    <div class="container">

        <div class="card">
            <h3>🌳 ต้นไม้คุณภาพ</h3>
            <p>คัดสรรต้นไม้ที่มีคุณภาพ เหมาะสำหรับบ้านและสวน</p>
        </div>

        <div class="card">
            <h3>🌿 ดูแลง่าย</h3>
            <p>มีต้นไม้หลากหลายชนิดให้เลือกตามความต้องการ</p>
        </div>

        <div class="card">
            <h3>🏡 บริการปลูกต้นไม้</h3>
            <p>ให้บริการปลูกต้นไม้และจัดสวนเพื่อเพิ่มพื้นที่สีเขียว</p>
        </div>

    </div>
    """

    return render_template_string(PAGE, content=content)


# =========================
# หน้าต้นไม้ของเรา
# =========================

@app.route("/products")
def products():

    content = """
    <h2>🌳 ต้นไม้ของเรา</h2>

    <p>เลือกชมต้นไม้ที่เหมาะกับบ้านและสวนของคุณ</p>

    <div class="container">

        <div class="card">
            <h3>🌵 กระบองเพชร</h3>
            <p>ต้นไม้ขนาดเล็ก ดูแลง่าย ใช้พื้นที่ไม่มาก</p>
            <p><b>ราคา 50 บาท</b></p>
        </div>

        <div class="card">
            <h3>🌿 มอนสเตอร่า</h3>
            <p>ไม้ประดับใบสวย เหมาะสำหรับตกแต่งบ้าน</p>
            <p><b>ราคา 150 บาท</b></p>
        </div>

        <div class="card">
            <h3>🪴 พลูด่าง</h3>
            <p>ไม้เลื้อยปลูกง่าย เหมาะสำหรับตกแต่งภายใน</p>
            <p><b>ราคา 80 บาท</b></p>
        </div>

        <div class="card">
            <h3>🌱 ลิ้นมังกร</h3>
            <p>ไม้ประดับที่ทนทานและดูแลไม่ยาก</p>
            <p><b>ราคา 120 บาท</b></p>
        </div>

    </div>
    """

    return render_template_string(PAGE, content=content)


# =========================
# หน้าบริการของเรา
# =========================

@app.route("/services")
def services():

    content = """
    <h2>🌿 บริการของเรา</h2>

    <p>บริการเกี่ยวกับต้นไม้และการจัดพื้นที่สีเขียว</p>

    <div class="container">

        <div class="card">
            <h3>🌳 บริการปลูกต้นไม้</h3>
            <p>ช่วยปลูกต้นไม้ตามพื้นที่บ้านและสวน</p>
        </div>

        <div class="card">
            <h3>🏡 บริการจัดสวน</h3>
            <p>ออกแบบและจัดสวนให้เหมาะกับพื้นที่</p>
        </div>

        <div class="card">
            <h3>🪴 คำแนะนำการดูแล</h3>
            <p>แนะนำวิธีรดน้ำและดูแลต้นไม้ให้เติบโต</p>
        </div>

    </div>
    """

    return render_template_string(PAGE, content=content)


# =========================
# หน้าเกี่ยวกับเรา
# =========================

@app.route("/about")
def about():

    content = """
    <h2>🌱 เกี่ยวกับเรา</h2>

    <div class="info">

        <h3>Green Tree คืออะไร?</h3>

        <p>
            Green Tree เป็นธุรกิจจำหน่ายต้นไม้และให้บริการปลูกต้นไม้
            มีเป้าหมายในการเพิ่มพื้นที่สีเขียวให้กับบ้านและชุมชน
        </p>

        <p>
            เราให้ความสำคัญกับธรรมชาติและสิ่งแวดล้อม
            พร้อมส่งเสริมให้ทุกคนหันมาปลูกต้นไม้
            เพื่อสร้างบรรยากาศที่สดชื่นและน่าอยู่
        </p>

        <h3>วิสัยทัศน์ของเรา</h3>

        <p>
            มุ่งมั่นสร้างสังคมสีเขียว
            และส่งเสริมการใช้ชีวิตที่เป็นมิตรกับสิ่งแวดล้อม
        </p>

    </div>
    """

    return render_template_string(PAGE, content=content)


# =========================
# หน้าติดต่อเรา
# =========================

@app.route("/contact")
def contact():

    content = """
    <h2>📞 ติดต่อเรา</h2>

    <div class="info">

        <h3>Green Tree</h3>

        <p>ร้านขายต้นไม้และบริการปลูกต้นไม้</p>

        <p>📍 ที่อยู่: สามารถติดต่อสอบถามที่ร้าน</p>

        <p>📞 โทรศัพท์: 000-000-0000</p>

        <p>📧 อีเมล: greentree@email.com</p>

        <p>🌿 ยินดีให้คำปรึกษาเกี่ยวกับต้นไม้</p>
        
        <hr style="margin: 20px 0;">
        
        <h3>👨‍💻 ผู้จัดทำ</h3>
        
        <p>นาย รุ่งหิรัณย์ บูญเรือง<p/>

    </div>
    """

    return render_template_string(PAGE, content=content)


# =========================
# เริ่มต้นเว็บไซต์
# =========================

if __name__ == "__main__":
    app.run(debug=True)
