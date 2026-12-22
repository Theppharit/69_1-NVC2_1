from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="th">
    <head>
        <meta charset="UTF-8">
        <title>คาเฟ่ ชาลิณี</title>
        <style>
            body {
                margin: 0;
                font-family: Arial;
                background: #fff8ef;
                color: #594333;
                text-align: center;
            }
            header {
                background: #9b7653;
                color: white;
                padding: 25px;
            }
            h1 { margin: 5px; }
            .banner {
                padding: 40px;
                background: #ead8c3;
            }
            .menu {
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 20px;
                padding: 25px;
            }
            .card {
                background: white;
                width: 200px;
                padding: 20px;
                border-radius: 15px;
                box-shadow: 0 3px 10px #ddd;
            }
            .emoji { font-size: 45px; }
            button {
                background: #9b7653;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 20px;
                cursor: pointer;
            }
            footer {
                background: #9b7653;
                color: white;
                padding: 20px;
            }
        </style>
    </head>
    <body>

    <header>
        <h1>☕ คาเฟ่ ชาลิณี</h1>
        <p>พักผ่อน จิบกาแฟ ชมบรรยากาศดี ๆ</p>
    </header>

    <div class="banner">
        <h2>ยินดีต้อนรับสู่คาเฟ่ ชาลิณี 🌷</h2>
        <p>กาแฟหอม ๆ และขนมแสนอร่อย รอคุณอยู่</p>
    </div>

    <h2>🍰 เมนูแนะนำ</h2>

    <div class="menu">
        <div class="card">
            <div class="emoji">☕</div>
            <h3>ลาเต้</h3>
            <p>กาแฟนมหอมละมุน</p>
            <h3>55 บาท</h3>
            <button onclick="alert('ขอบคุณที่สนใจลาเต้')">เลือกเมนู</button>
        </div>

        <div class="card">
            <div class="emoji">🧋</div>
            <h3>ชาไทย</h3>
            <p>ชาไทยเข้มข้น หวานมัน</p>
            <h3>45 บาท</h3>
            <button onclick="alert('ขอบคุณที่สนใจชาไทย')">เลือกเมนู</button>
        </div>

        <div class="card">
            <div class="emoji">🍰</div>
            <h3>เค้กสตรอว์เบอร์รี</h3>
            <p>เค้กเนื้อนุ่ม หอมหวาน</p>
            <h3>65 บาท</h3>
            <button onclick="alert('ขอบคุณที่สนใจเค้ก')">เลือกเมนู</button>
        </div>

        <div class="card">
            <div class="emoji">🥐</div>
            <h3>ครัวซองต์</h3>
            <p>กรอบนอก นุ่มใน</p>
            <h3>40 บาท</h3>
            <button onclick="alert('ขอบคุณที่สนใจครัวซองต์')">เลือกเมนู</button>
        </div>
    </div>

    <div class="banner">
        <h2>เกี่ยวกับร้าน</h2>
        <p>คาเฟ่ ชาลิณี เป็นร้านกาแฟบรรยากาศอบอุ่น</p>
        <p>เหมาะสำหรับการพักผ่อนและพบปะเพื่อน ๆ</p>
    </div>

    <footer>
        <h3>ติดต่อ คาเฟ่ ชาลิณี</h3>
        <p>เปิดบริการทุกวัน เวลา 08.00 - 18.00 น.</p>
        <p>ขอบคุณที่มาใช้บริการ ❤️</p>
    </footer>

    </body>
    </html>
    """)

if __name__ == "__main__":
    app.run(debug=True, port=5001)