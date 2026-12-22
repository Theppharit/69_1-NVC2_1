from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="th">
    <head>
        <meta charset="UTF-8">
        <title>Flower Garden</title>
        <style>
            body {
                margin: 0;
                font-family: Arial;
                background: #fff5f7;
                color: #754b5b;
                text-align: center;
            }
            header {
                background: #d98da8;
                color: white;
                padding: 25px;
            }
            .banner {
                background: #f9dce6;
                padding: 45px;
            }
            .products {
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 20px;
                padding: 30px;
            }
            .card {
                background: white;
                width: 190px;
                padding: 20px;
                border-radius: 15px;
                box-shadow: 0 3px 10px #e8cbd5;
            }
            .emoji {
                font-size: 50px;
            }
            button {
                background: #d98da8;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 20px;
                cursor: pointer;
            }
            footer {
                background: #d98da8;
                color: white;
                padding: 20px;
            }
        </style>
    </head>
    <body>

    <header>
        <h1>🌷 Flower กัญญ์วรา</h1>
        <p>ร้านดอกไม้แห่งความสุข</p>
    </header>

    <div class="banner">
        <h2>ยินดีต้อนรับสู่ Flower กัญญ์วรา 💐</h2>
        <p>ส่งต่อความรักและความรู้สึกดี ๆ ผ่านดอกไม้</p>
    </div>

    <h2>💗 สินค้าของเรา</h2>

    <div class="products">

        <div class="card">
            <div class="emoji">🌹</div>
            <h3>ช่อกุหลาบแดง</h3>
            <p>ดอกไม้แทนความรัก</p>
            <h3>350 บาท</h3>
            <button onclick="alert('ขอบคุณที่สนใจช่อกุหลาบแดง')">
                สั่งซื้อ
            </button>
        </div>

        <div class="card">
            <div class="emoji">🌻</div>
            <h3>ช่อทานตะวัน</h3>
            <p>เติมความสดใส</p>
            <h3>250 บาท</h3>
            <button onclick="alert('ขอบคุณที่สนใจช่อทานตะวัน')">
                สั่งซื้อ
            </button>
        </div>

        <div class="card">
            <div class="emoji">🌷</div>
            <h3>ช่อดอกทิวลิป</h3>
            <p>ความสวยงามและอบอุ่น</p>
            <h3>450 บาท</h3>
            <button onclick="alert('ขอบคุณที่สนใจช่อทิวลิป')">
                สั่งซื้อ
            </button>
        </div>

        <div class="card">
            <div class="emoji">💐</div>
            <h3>ช่อดอกไม้รวม</h3>
            <p>รวมดอกไม้หลากสี</p>
            <h3>500 บาท</h3>
            <button onclick="alert('ขอบคุณที่สนใจช่อดอกไม้รวม')">
                สั่งซื้อ
            </button>
        </div>

    </div>

    <div class="banner">
        <h2>เกี่ยวกับร้าน Flower Garden</h2>
        <p>เราจำหน่ายดอกไม้สดและช่อดอกไม้สำหรับทุกโอกาส</p>
    </div>

    <footer>
        <h3>ติดต่อ Flower Garden</h3>
        <p>เปิดบริการทุกวัน เวลา 08.00 - 18.00 น.</p>
        <p>ขอบคุณที่เลือกใช้บริการ 💗</p>
    </footer>

    </body>
    </html>
    """)

if __name__ == "__main__":
    app.run(debug=True, port=5002)