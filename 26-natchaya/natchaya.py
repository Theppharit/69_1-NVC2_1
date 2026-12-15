from flask import Flask, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ shop.name }}</title>
    <style>
        * {
            box-sizing: border-box;
        }
        body {
            margin: 0;
            font-family: Tahoma, sans-serif;
            background-color: #f6f8f5;
            color: #222;
            line-height: 1.5;
        }
        .container {
            max-width: 960px;
            margin: 0 auto;
            padding: 0 16px;
        }
        .hero {
            background-color: #2e6b43;
            color: #ffffff;
            text-align: center;
            padding: 34px 16px;
        }
        .tag {
            display: inline-block;
            background: rgba(255, 255, 255, 0.18);
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 13px;
            margin-bottom: 8px;
        }
        .hero h1 {
            margin: 0 0 6px 0;
            font-size: 28px;
        }
        .slogan {
            margin: 0 0 8px 0;
            font-size: 15px;
        }
        .owner {
            margin: 0;
            font-size: 13px;
            opacity: 0.92;
        }
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 14px;
            margin-top: -18px;
            margin-bottom: 28px;
        }
        .stat-card {
            background: #ffffff;
            border: 1px solid #dce5dd;
            border-top: 4px solid #2e6b43;
            border-radius: 8px;
            padding: 16px;
            text-align: center;
        }
        .stat-card h2 {
            margin: 0 0 4px 0;
            font-size: 22px;
            color: #2e6b43;
        }
        .stat-card p {
            margin: 0;
            font-size: 13px;
            color: #555;
        }
        .section-head {
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 10px;
            margin-bottom: 14px;
        }
        h2 {
            font-size: 20px;
            color: #245435;
            margin: 0;
        }
        .filter-btns {
            display: flex;
            gap: 6px;
            flex-wrap: wrap;
        }
        .filter-btn {
            border: 1px solid #2e6b43;
            background: #fff;
            color: #2e6b43;
            padding: 6px 12px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 13px;
            font-family: Tahoma, sans-serif;
        }
        .filter-btn.active,
        .filter-btn:hover {
            background: #2e6b43;
            color: #fff;
        }
        .product-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 14px;
            margin-bottom: 28px;
        }
        .card {
            background: #ffffff;
            border: 1px solid #dce5dd;
            border-radius: 8px;
            padding: 16px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }
        .card-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 6px;
            margin-bottom: 8px;
        }
        .cat {
            background: #e7f2ea;
            color: #245435;
            font-size: 12px;
            padding: 3px 8px;
            border-radius: 5px;
        }
        .stock {
            background: #fff0d6;
            color: #9a5b00;
            font-size: 12px;
            padding: 3px 8px;
            border-radius: 5px;
        }
        .card h3 {
            margin: 0 0 6px 0;
            font-size: 16px;
        }
        .detail {
            margin: 0 0 8px 0;
            font-size: 13px;
            color: #555;
        }
        .pickup {
            margin: 0 0 12px 0;
            font-size: 12px;
            color: #777;
        }
        .price-row {
            display: flex;
            align-items: baseline;
            gap: 8px;
            margin-bottom: 10px;
        }
        .price {
            font-size: 18px;
            font-weight: bold;
            color: #2e6b43;
        }
        .old-price {
            font-size: 13px;
            color: #888;
            text-decoration: line-through;
        }
        .reserve-btn {
            width: 100%;
            padding: 8px 12px;
            border: none;
            border-radius: 6px;
            background: #2e6b43;
            color: #fff;
            font-size: 13px;
            font-family: Tahoma, sans-serif;
            cursor: pointer;
        }
        .reserve-btn:hover {
            background: #225132;
        }
        .bottom-grid {
            display: grid;
            grid-template-columns: 1.2fr 1fr;
            gap: 16px;
            margin-bottom: 28px;
        }
        .box {
            background: #ffffff;
            border: 1px solid #dce5dd;
            border-radius: 8px;
            padding: 18px;
        }
        .box h2 {
            margin-bottom: 12px;
        }
        .form-group {
            margin-bottom: 12px;
        }
        .form-group label {
            display: block;
            font-size: 13px;
            margin-bottom: 4px;
        }
        .form-group input,
        .form-group select {
            width: 100%;
            padding: 8px 10px;
            border: 1px solid #ccc;
            border-radius: 6px;
            font-family: Tahoma, sans-serif;
            font-size: 14px;
        }
        .submit-btn {
            background: #245435;
            color: #fff;
            border: none;
            padding: 9px 16px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 14px;
            font-family: Tahoma, sans-serif;
        }
        .submit-btn:hover {
            background: #1b4128;
        }
        .msg-box {
            margin-top: 10px;
            padding: 10px 12px;
            border-radius: 6px;
            background: #e8f5e9;
            color: #1b5e20;
            font-size: 13px;
            display: none;
        }
        .info-box p {
            margin: 0 0 8px 0;
            font-size: 14px;
        }
        footer {
            text-align: center;
            padding: 18px;
            background-color: #e8efe9;
            color: #555;
            font-size: 13px;
        }
        @media (max-width: 820px) {
            .product-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            .bottom-grid {
                grid-template-columns: 1fr;
            }
        }
        @media (max-width: 560px) {
            .stats-grid,
            .product-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <header class="hero">
        <div class="container">
            <span class="tag">Eco-Business | Food Waste Reduction</span>
            <h1>{{ shop.name }}</h1>
            <p class="slogan">{{ shop.slogan }}</p>
            <p class="owner">ผู้ก่อตั้ง / ผู้พัฒนา: {{ shop.owner }}</p>
        </div>
    </header>

    <main class="container">
        <section class="stats-grid">
            <div class="stat-card">
                <h2>{{ eco_stats.saved_boxes }} กล่อง</h2>
                <p>ชุดลดขยะที่จำหน่ายแล้ว</p>
            </div>
            <div class="stat-card">
                <h2>{{ eco_stats.saved_food_kg }} กก.</h2>
                <p>ลดปริมาณอาหารเหลือทิ้ง</p>
            </div>
            <div class="stat-card">
                <h2>{{ eco_stats.reduced_co2_kg }} กก.</h2>
                <p>ลดการปล่อยก๊าซคาร์บอน</p>
            </div>
        </section>

        <div class="section-head">
            <h2>รายการชุดลดขยะอาหารวันนี้ ({{ products|length }} รายการ)</h2>
            <div class="filter-btns">
                <button type="button" class="filter-btn active" onclick="filterMenu('ทั้งหมด', this)">ทั้งหมด</button>
                <button type="button" class="filter-btn" onclick="filterMenu('เบเกอรี่', this)">เบเกอรี่</button>
                <button type="button" class="filter-btn" onclick="filterMenu('อาหารจานเดียว', this)">อาหารจานเดียว</button>
                <button type="button" class="filter-btn" onclick="filterMenu('เครื่องดื่มและของว่าง', this)">เครื่องดื่มและของว่าง</button>
            </div>
        </div>

        <section class="product-grid">
            {% for item in products %}
            <div class="card" data-category="{{ item.category }}">
                <div>
                    <div class="card-top">
                        <span class="cat">{{ item.category }}</span>
                        <span class="stock">เหลือ {{ item.stock }} ชุด</span>
                    </div>
                    <h3>{{ item.name }}</h3>
                    <p class="detail">{{ item.detail }}</p>
                    <p class="pickup">{{ item.pickup }}</p>
                </div>
                <div>
                    <div class="price-row">
                        <span class="price">{{ item.price }} บาท</span>
                        <span class="old-price">จาก {{ item.full_price }} บาท</span>
                    </div>
                    <button type="button" class="reserve-btn" onclick="selectItem({{ item.name|tojson }})">เลือกจองชุดนี้</button>
                </div>
            </div>
            {% endfor %}
        </section>

        <div class="bottom-grid">
            <section class="box" id="reserveSection">
                <h2>จองชุดลดขยะล่วงหน้า</h2>
                <form onsubmit="submitReserve(event)">
                    <div class="form-group">
                        <label for="customerName">ชื่อผู้จอง</label>
                        <input type="text" id="customerName" placeholder="กรอกชื่อของคุณ" required>
                    </div>
                    <div class="form-group">
                        <label for="productSelect">เลือกชุดลดขยะ</label>
                        <select id="productSelect" required>
                            <option value="">-- เลือกรายการ --</option>
                            {% for item in products %}
                            <option value="{{ item.name }}">{{ item.name }} ({{ item.price }} บาท)</option>
                            {% endfor %}
                        </select>
                    </div>
                    <div class="form-group">
                        <label for="quantityInput">จำนวนชุด</label>
                        <input type="number" id="quantityInput" min="1" max="10" value="1" required>
                    </div>
                    <button type="submit" class="submit-btn">ยืนยันการจอง</button>
                </form>
                <div class="msg-box" id="reserveMsg"></div>
            </section>

            <section class="box info-box">
                <h2>ข้อมูลการรับชุดอาหาร</h2>
                <p><strong>จุดรับของ:</strong> {{ shop.location }}</p>
                <p><strong>ช่วงเวลารับของ:</strong> {{ shop.pickup_time }}</p>
                <p><strong>คำแนะนำ:</strong> กรุณานำถุงผ้าหรือภาชนะส่วนตัวมาด้วยเพื่อช่วยลดขยะบรรจุภัณฑ์เพิ่มเติม</p>
            </section>
        </div>
    </main>

    <footer>
        {{ shop.name }} — ร่วมกันลด Food Waste เพื่อสิ่งแวดล้อมที่ดีขึ้น
    </footer>

    <script>
        function filterMenu(category, btn) {
            document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            document.querySelectorAll('.product-grid .card').forEach(card => {
                const match = category === 'ทั้งหมด' || card.dataset.category === category;
                card.style.display = match ? 'flex' : 'none';
            });
        }

        function selectItem(itemName) {
            const select = document.getElementById('productSelect');
            select.value = itemName;
            document.getElementById('reserveSection').scrollIntoView({ behavior: 'smooth' });
        }

        function submitReserve(event) {
            event.preventDefault();
            const name = document.getElementById('customerName').value.trim();
            const product = document.getElementById('productSelect').value;
            const qty = document.getElementById('quantityInput').value;
            const msgBox = document.getElementById('reserveMsg');

            if (!name || !product) return;

            msgBox.style.display = 'block';
            msgBox.textContent = `บันทึกคำจองของ "${name}" สำหรับ "${product}" จำนวน ${qty} ชุดเรียบร้อยแล้ว`;
            event.target.reset();
            document.getElementById('productSelect').value = product;
        }
    </script>
</body>
</html>
"""


@app.route("/")
def index():
    shop = {
        "name": "GreenBite Box",
        "slogan": "อร่อยคุ้มค่า ลดขยะอาหารในชุมชนทุกวัน",
        "owner": "ทีมนักพัฒนาเพื่อสิ่งแวดล้อม",
        "location": "อาคารกิจกรรมนักศึกษา ชั้น 1",
        "pickup_time": "17.30 - 19.00 น.",
    }
    eco_stats = {
        "saved_boxes": 240,
        "saved_food_kg": 118,
        "reduced_co2_kg": 295,
    }
    products = [
        {
            "name": "กล่องเบเกอรี่รวมรส",
            "category": "เบเกอรี่",
            "detail": "ขนมปัง ขนมเค้ก หรือมัฟฟินที่ทำสดใหม่ภายในวัน",
            "pickup": "รับได้ 17.30 - 19.00 น.",
            "price": 45,
            "full_price": 90,
            "stock": 5,
        },
        {
            "name": "ชุดข้าวกล่องมื้อเย็น",
            "category": "อาหารจานเดียว",
            "detail": "เมนูข้าวกล่องปรุงสดจากร้านค้าที่ร่วมโครงการ",
            "pickup": "รับได้ 18.00 - 19.00 น.",
            "price": 35,
            "full_price": 65,
            "stock": 4,
        },
        {
            "name": "เซตเครื่องดื่มและของว่าง",
            "category": "เครื่องดื่มและของว่าง",
            "detail": "เครื่องดื่มพร้อมเบเกอรี่ชิ้นเล็กหรือของว่างประจำวัน",
            "pickup": "รับได้ 17.30 - 18.45 น.",
            "price": 30,
            "full_price": 55,
            "stock": 6,
        },
    ]
    return render_template_string(
        HTML_PAGE,
        shop=shop,
        eco_stats=eco_stats,
        products=products,
    )


if __name__ == "__main__":
    app.run(debug=True)