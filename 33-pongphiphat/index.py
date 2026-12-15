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
    <title>{{ shop.name }}</title>
    <style>
        /* โทนมินิมอลเทา: #374151 / #111827 / #6b7280 / #047857 / #e5e7eb / #F9FAFB */

        /* รีเซ็ต + พื้นฐาน */
        * { margin: 0; padding: 0; box-sizing: border-box; }
        html { scroll-behavior: smooth; scroll-padding-top: 70px; }
        body { font-family: Tahoma, sans-serif; background: #F9FAFB; color: #1f2937; line-height: 1.6; }

        /* เมนูด้านบน */
        nav { display: flex; justify-content: space-between; align-items: center;
              background: #374151; padding: 1rem 2rem;
              position: sticky; top: 0; z-index: 1000; }
        nav .logo { color: #fff; font-weight: bold; font-size: 1.2rem; }
        nav a { color: #fff; text-decoration: none; margin-left: 1rem; }
        nav a:hover { color: #e5e7eb; }

        /* ส่วนต้อนรับ */
        .hero { background: linear-gradient(135deg, #6b7280, #111827);
                color: #fff; padding: 100px 20px; text-align: center; }
        .hero h1 { font-size: 2.5rem; margin-bottom: 10px; }
        .hero a { display: inline-block; margin-top: 24px; padding: 10px 24px;
                  background: #fff; color: #111827; text-decoration: none;
                  font-weight: bold; border-radius: 30px; }

        /* เนื้อหาแต่ละส่วน */
        section { max-width: 900px; margin: 40px auto; padding: 20px; }
        section h2 { text-align: center; margin-bottom: 24px; color: #111827; }

        /* การ์ดทุกแบบใช้ร่วมกัน */
        .cards { display: grid;
                 grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                 gap: 20px; }
        .card { background: #fff; padding: 20px; border-radius: 12px; border: 1px solid #e5e7eb;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.06); text-align: center; }
        .card h3 { margin-bottom: 8px; color: #374151; }
        .card .price { display: block; margin-top: 10px; font-size: 1.2rem;
                       font-weight: bold; color: #047857; }
        .card .saved { display: inline-block; margin-top: 8px; padding: 2px 10px;
                       background: #e5e7eb; color: #111827; border-radius: 20px;
                       font-size: 0.85rem; }
        .card.hot { border: 3px solid #047857; background: #f0fdf4; }
        .number { font-size: 2.2rem; font-weight: bold; color: #374151; }

        /* ส่วนท้าย */
        footer { background: #111827; color: #fff; text-align: center; padding: 20px 0; }
    </style>
</head>
<body>

    <nav>
        <span class="logo">{{ shop.name }}</span>
        <div>
            <a href="#home">หน้าแรก</a>
            <a href="#how">แนวคิดของเรา</a>
            <a href="#menu">เมนู</a>
            <a href="#contact">ติดต่อเรา</a>
        </div>
    </nav>

    <div class="hero" id="home">
        <h1>{{ shop.name }}</h1>
        <p>{{ shop.slogan }}</p>
        <a href="#menu">ดูเมนูของเรา</a>
    </div>

    <section id="impact">
        <h2>ผลลัพธ์ที่เราสร้างร่วมกัน</h2>
        <div class="cards">
            {% for s in stats %}
            <div class="card">
                <div class="number">{{ s.number }}</div>
                <p>{{ s.label }}</p>
            </div>
            {% endfor %}
        </div>
    </section>

    <section id="how">
        <h2>เราลดขยะอาหารอย่างไร</h2>
        <div class="cards">
            {% for st in steps %}
            <div class="card">
                <h3>{{ loop.index }}. {{ st.title }}</h3>
                <p>{{ st.detail }}</p>
            </div>
            {% endfor %}
        </div>
    </section>

    <section id="menu">
        <h2>เมนูแนะนำ</h2>
        <div class="cards">
            {% for m in menus %}
            <div class="card {% if m.highlight %}hot{% endif %}">
                <h3>{{ m.title }}</h3>
                <p>{{ m.detail }}</p>
                <span class="saved">ช่วยลดขยะอาหาร {{ m.saved }} กรัม</span>
                <span class="price">{{ m.price }} บาท</span>
            </div>
            {% endfor %}
        </div>
    </section>

    <section id="contact">
        <h2>ติดต่อเรา</h2>
        <p style="text-align:center">อีเมล: {{ shop.email }}</p>
        <p style="text-align:center">เวลาเปิด: {{ shop.hours }}</p>
    </section>

    <footer>
        <p>&copy; 2026 {{ shop.name }} pongphiphat 68219100033</p>
    </footer>

</body>
</html>
"""


# ===== ขั้นที่ 3: route + ข้อมูลที่เก็บในตัวแปร =====
@app.route("/")
def index():
    shop = {
        "name": "อิ่มไม่เหลือ คาเฟ่",
        "slogan": "อิ่มอร่อย ไม่เหลือทิ้ง ช่วยโลกได้ทุกมื้อ",
        "email": "pongphiphatyy@gmail.com",
        "hours": "เปิดทุกวัน 08.00 - 18.00 น.",
    }
    stats = [
        {"number": "1,250", "label": "กิโลกรัมอาหารที่ช่วยไว้จากการถูกทิ้ง"},
        {"number": "4,800", "label": "มื้ออาหารที่เสิร์ฟจากวัตถุดิบตกไซซ์"},
        {"number": "320", "label": "กิโลกรัมเศษอาหารที่ส่งทำปุ๋ย"},
    ]
    steps = [
        {"title": "รับวัตถุดิบตกไซซ์", "detail": "ซื้อผักผลไม้รูปทรงไม่สวยจากตลาดและเกษตรกรในราคาเป็นธรรม"},
        {"title": "ปรุงเป็นเมนูใหม่", "detail": "สร้างสรรค์เมนูอร่อยจากวัตถุดิบที่ยังคุณภาพดี"},
        {"title": "ขายในราคาย่อมเยา", "detail": "ลูกค้าอิ่มคุ้ม ร้านมีรายได้ ขยะอาหารลดลง"},
    ]
    menus = [
        {"title": "ข้าวผัดผักรวมมิตร", "detail": "ใช้ผักตกไซซ์จากตลาดเช้า", "price": 59, "saved": 250, "highlight": False},
        {"title": "ขนมปังเนยกระเทียม", "detail": "ทำจากขนมปังเมื่อวานที่ยังอร่อย", "price": 45, "saved": 120, "highlight": False},
        {"title": "สมูทตี้ผลไม้สุกงอม", "detail": "กล้วยและมะม่วงสุกที่ขายไม่ทัน", "price": 55, "saved": 300, "highlight": False},
        {"title": "เค้กกล้วยหอม", "detail": "กล้วยหอมสุกเกินไปก็อร่อยได้", "price": 49, "saved": 200, "highlight": False},
        {"title": "Surprise Box กล่องสุ่มปิดร้าน", "detail": "อาหารพร้อมทานก่อนปิดร้าน ลดราคา 50%", "price": 69, "saved": 500, "highlight": True},
        {"title": "ไข่เจียวผักเหลือใช้", "detail": "ใช้เศษผักสดจากครัวที่ยังสะอาดและกินได้", "price": 49, "saved": 150, "highlight": False},
        {"title": "ซุปครีมฟักทอง", "detail": "ฟักทองลูกเบี้ยวที่ขายไม่ออกแต่หวานอร่อย", "price": 55, "saved": 280, "highlight": False},
        {"title": "สลัดผักรวมตกไซซ์", "detail": "ผักรูปทรงไม่สวยแต่สดกรอบเหมือนเดิม", "price": 65, "saved": 220, "highlight": False},
        {"title": "ต้มจืดเต้าหู้ผักรวม", "detail": "ปรุงจากผักที่เหลือจากเมนูอื่นในวันเดียวกัน", "price": 50, "saved": 260, "highlight": False},
        {"title": "เฟรนช์โทสต์ขนมปังเมื่อวาน", "detail": "ขนมปังแข็งเล็กน้อยทำเฟรนช์โทสต์ได้นุ่มอร่อย", "price": 55, "saved": 140, "highlight": False},
        {"title": "น้ำส้มคั้นสด", "detail": "ส้มลูกเล็กที่ตลาดไม่รับซื้อ รสชาติไม่ต่างกัน", "price": 45, "saved": 350, "highlight": False},
        {"title": "พายแอปเปิ้ลลูกช้ำ", "detail": "ตัดส่วนช้ำออกแล้วนำส่วนดีมาอบเป็นพาย", "price": 59, "saved": 180, "highlight": False},
        {"title": "น้ำมะนาวโซดา", "detail": "มะนาวลูกเล็กและผิวไม่สวยจากเกษตรกรท้องถิ่น", "price": 35, "saved": 100, "highlight": False},
    ]
    return render_template_string(PAGE, shop=shop, stats=stats, steps=steps, menus=menus)


# ===== ขั้นที่ 4: รันเซิร์ฟเวอร์ =====
if __name__ == "__main__":
    app.run(debug=True)