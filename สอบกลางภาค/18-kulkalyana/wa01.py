from flask import Flask, render_template_string

app = Flask(__name__)

# ตัวแปรข้อมูลธุรกิจ
shop_title = "KhaoKruaRe"
shop_slogan = "ร้านอาหารลดขยะอาหาร ปรุงสดตามยอดสั่ง ลดของเหลือทิ้ง"
shop_story = "คัดสรรวัตถุดิบใกล้บ้านและแปรรูปผักผลไม้ตามฤดูกาลให้คุ้มค่าทุกส่วน"

# ตัวแปรสถิติสิ่งแวดล้อม
summary_data = {
    "saved_food_kg": 285,
    "happy_customers": 240,
    "compost_kg": 95
}

# ตัวแปรรายการเมนู
menu_items = [
    {"name": "ข้าวกล่องลดขยะไก่ย่างสมุนไพร", "price": 65, "detail": "บรรจุภัณฑ์ชานอ้อย ย่อยสลายง่าย", "qty": 18, "tag": "เมนูหลัก"},
    {"name": "สลัดผักอินทรีย์ตามฤดูกาล", "price": 55, "detail": "เลือกผักสดตามผลผลิตที่เข้าครัววันนั้น", "qty": 12, "tag": "ลดของเหลือ"},
    {"name": "น้ำสมุนไพรโฮมเมดขวดแก้วคืนได้", "price": 35, "detail": "คืนขวดล้างสะอาด ลดขวดพลาสติกใช้ครั้งเดียว", "qty": 25, "tag": "คืนขวดได้"}
]

# ตัวแปรกิจกรรมในร้าน
actions = [
    "เปิดรับจองล่วงหน้าเพื่อคำนวณวัตถุดิบให้พอดีต่อวัน",
    "เศษผักเปลือกผลไม้แยกหมักทำปุ๋ยหมักส่งต่อให้เกษตรกรในพื้นที่"
]

# ส่วนของ HTML + CSS รวมอยู่ในไฟล์เดียว
PAGE_TEMPLATE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ shop_title }}</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { font-family: "Sarabun", "Noto Sans Thai", sans-serif; background: #f5f7f2; color: #222b22; line-height: 1.6; }
        .wrap { max-width: 980px; margin: 0 auto; padding: 0 18px; }
        .banner { background: #2e5a36; color: #fff; padding: 44px 0; text-align: center; }
        .label { display: inline-block; background: rgba(255,255,255,0.18); padding: 3px 12px; border-radius: 20px; font-size: 0.85rem; margin-bottom: 10px; }
        .banner h1 { font-size: 2.1rem; margin-bottom: 8px; }
        .slogan { font-size: 1.05rem; margin-bottom: 6px; }
        .story { font-size: 0.92rem; opacity: 0.9; }
        .box-sec { margin: 32px 0; }
        .box-sec h2 { font-size: 1.35rem; color: #2e5a36; margin-bottom: 14px; padding-left: 10px; border-left: 4px solid #4c8c57; }
        .grid-3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px; }
        .stat-box, .item-card { background: #fff; border: 1px solid #dce4d8; border-radius: 8px; padding: 18px; }
        .stat-box { text-align: center; }
        .stat-box h3 { font-size: 1.6rem; color: #2e5a36; margin-bottom: 4px; }
        .item-card { display: flex; flex-direction: column; justify-content: space-between; }
        .item-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; font-size: 0.82rem; }
        .tag { background: #e6f0e6; color: #2e5a36; padding: 2px 8px; border-radius: 4px; font-weight: bold; }
        .left { color: #5d6b5d; }
        .item-card h3 { font-size: 1.1rem; margin-bottom: 6px; }
        .desc { font-size: 0.92rem; color: #485448; margin-bottom: 14px; }
        .item-foot { display: flex; justify-content: space-between; align-items: center; }
        .cost { color: #2e5a36; font-size: 1.05rem; }
        button { background: #2e5a36; color: #fff; border: none; padding: 7px 13px; border-radius: 5px; cursor: pointer; }
        button:hover { background: #1f3f25; }
        .picked-info { margin-top: 14px; padding: 12px 14px; background: #e6f0e6; border: 1px solid #9ec4a3; border-radius: 6px; color: #1f3f25; }
        .list-box { background: #fff; border: 1px solid #dce4d8; border-radius: 8px; padding: 16px 16px 16px 34px; }
        .list-box li { margin-bottom: 6px; }
        .foot { background: #222b22; color: #d4ddd4; text-align: center; padding: 16px 0; margin-top: 36px; font-size: 0.88rem; }
    </style>
</head>
<body>
    <header class="banner">
        <div class="wrap">
            <span class="label">Food Waste Reduction</span>
            <h1>{{ shop_title }}</h1>
            <p class="slogan">{{ shop_slogan }}</p>
            <p class="story">{{ shop_story }}</p>
        </div>
    </header>

    <main class="wrap">
        <section class="box-sec">
            <h2>ผลลัพธ์ด้านสิ่งแวดล้อม</h2>
            <div class="grid-3">
                <div class="stat-box">
                    <h3>{{ summary_data["saved_food_kg"] }} กก.</h3>
                    <p>อาหารส่วนเกินที่ช่วยลดการสูญเสีย</p>
                </div>
                <div class="stat-box">
                    <h3>{{ summary_data["happy_customers"] }} คน</h3>
                    <p>ลูกค้าที่ร่วมสนับสนุนมื้อรักษ์โลก</p>
                </div>
                <div class="stat-box">
                    <h3>{{ summary_data["compost_kg"] }} กก.</h3>
                    <p>เศษอินทรีย์ที่นำไปหมักทำปุ๋ย</p>
                </div>
            </div>
        </section>

        <section class="box-sec">
            <h2>รายการอาหารและเครื่องดื่ม</h2>
            <div class="grid-3">
                {% for m in menu_items %}
                <div class="item-card">
                    <div class="item-head">
                        <span class="tag">{{ m["tag"] }}</span>
                        <span class="left">เหลือ {{ m["qty"] }} ชุด</span>
                    </div>
                    <h3>{{ m["name"] }}</h3>
                    <p class="desc">{{ m["detail"] }}</p>
                    <div class="item-foot">
                        <strong class="cost">{{ m["price"] }} บาท</strong>
                        <button type="button" class="pick-btn" data-name="{{ m['name'] }}" data-price="{{ m['price'] }}">เลือกเมนู</button>
                    </div>
                </div>
                {% endfor %}
            </div>
            <div id="picked-info" class="picked-info" style="display: none;"></div>
        </section>

        <section class="box-sec">
            <h2>กิจกรรมลดขยะอาหารในร้าน</h2>
            <ul class="list-box">
                {% for act in actions %}
                <li>{{ act }}</li>
                {% endfor %}
            </ul>
        </section>
    </main>

    <footer class="foot">
        <div class="wrap">
            <p>{{ shop_title }} - พัฒนาด้วย HTML, CSS และ Python Flask</p>
        </div>
    </footer>

    <script>
        const buttons = document.querySelectorAll(".pick-btn");
        const infoBox = document.getElementById("picked-info");
        buttons.forEach(function(btn) {
            btn.addEventListener("click", function() {
                const name = this.getAttribute("data-name");
                const price = this.getAttribute("data-price");
                infoBox.style.display = "block";
                infoBox.innerHTML = "รายการที่เลือก: <strong>" + name + "</strong> ราคา " + price + " บาท";
            });
        });
    </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        PAGE_TEMPLATE,
        shop_title=shop_title,
        shop_slogan=shop_slogan,
        shop_story=shop_story,
        summary_data=summary_data,
        menu_items=menu_items,
        actions=actions
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)