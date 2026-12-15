from flask import Flask, render_template_string

app = Flask(__name__)

PAGE_HTML = """<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ shop_name }}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Mali:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        body {
            font-family: 'Mali', Tahoma, sans-serif;
            margin: 0;
            background-color: #fff5f8;
            color: #3b2630;
        }
        button, input, select {
            font-family: 'Mali', Tahoma, sans-serif;
        }
        .header {
            background-color: #e06d9b;
            color: white;
            text-align: center;
            padding: 25px 15px;
        }
        .header h1 {
            margin: 0 0 8px 0;
            font-weight: 700;
        }
        .header p {
            margin: 0;
            color: #ffeef4;
        }
        .container {
            max-width: 900px;
            margin: 25px auto;
            padding: 0 15px;
        }
        h2 {
            color: #c94b7d;
            margin-bottom: 12px;
            font-size: 20px;
            font-weight: 700;
        }
        .stat-box {
            display: flex;
            gap: 12px;
            margin-bottom: 30px;
            flex-wrap: wrap;
        }
        .stat {
            flex: 1;
            min-width: 180px;
            background: white;
            border: 1px solid #f5c6d8;
            border-radius: 14px;
            padding: 15px;
            text-align: center;
        }
        .stat b {
            display: block;
            font-size: 22px;
            color: #d65387;
            font-weight: 700;
        }
        .menu-list {
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
        }
        .card {
            flex: 1;
            min-width: 240px;
            background: white;
            border: 1px solid #f5c6d8;
            border-radius: 14px;
            padding: 15px;
        }
        .type {
            font-size: 13px;
            color: #b84a76;
            margin: 0 0 6px 0;
            font-weight: 600;
        }
        .card h3 {
            margin: 0 0 6px 0;
            font-size: 17px;
            color: #3b2630;
            font-weight: 700;
        }
        .detail {
            font-size: 14px;
            color: #5c434e;
            margin: 0 0 10px 0;
        }
        .price {
            margin: 0 0 12px 0;
        }
        .old {
            text-decoration: line-through;
            color: #9e8892;
            margin-right: 8px;
        }
        .new {
            font-weight: 700;
            color: #d65387;
            font-size: 17px;
        }
        button {
            width: 100%;
            padding: 9px;
            background-color: #e06d9b;
            color: white;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
        }
        button:hover {
            background-color: #c85282;
        }
        .footer {
            text-align: center;
            padding: 15px;
            margin-top: 30px;
            background-color: #fce2ec;
            color: #5c3746;
            font-size: 14px;
        }
    </style>
</head>
<body>

    <div class="header">
        <h1>{{ cat_icon }} {{ shop_name }}</h1>
        <p>{{ cat_note }} • เวลารับของ {{ pickup_time }}</p>
    </div>

    <div class="container">
        <h2>{{ cat_icon }} ผลลัพธ์การช่วยลดขยะอาหาร</h2>
        <div class="stat-box">
            <div class="stat">
                <b>{{ saved_meals }} มื้อ</b>
                <span>อาหารที่ช่วยไว้ได้</span>
            </div>
            <div class="stat">
                <b>{{ reduced_kg }} กก.</b>
                <span>ขยะอาหารที่ลดลง</span>
            </div>
            <div class="stat">
                <b>{{ co2_kg }} กก.</b>
                <span>ลดคาร์บอน (CO2)</span>
            </div>
        </div>

        <h2>{{ cat_icon }} รายการอาหารลดราคาวันนี้</h2>
        <div class="menu-list">
            {% for food in menu_items %}
            <div class="card">
                <p class="type">{{ food.category }} | เหลือ {{ food.left }} ชุด</p>
                <h3>{{ food.name }}</h3>
                <p class="detail">{{ food.detail }}</p>
                <p class="price">
                    <span class="old">{{ food.old_price }} บ.</span>
                    <span class="new">{{ food.new_price }} บ.</span>
                </p>
                <button onclick="bookFood('{{ food.name }}')">จองรับของ 🐾</button>
            </div>
            {% endfor %}
        </div>
    </div>

    <div class="footer">
        <p>{{ cat_icon }} {{ shop_name }} - คาเฟ่ลดขยะอาหาร | ผู้จัดทำ: {{ owner_name }}</p>
    </div>

    <script>
        function bookFood(foodName) {
            alert("เหมียว! จองรายการ: " + foodName + " แล้ว มารับตามเวลาที่ร้านแจ้งได้เลย 🐾");
        }
    </script>

</body>
</html>
"""


@app.route("/")
def home():
    shop_name = "จกพุงคาเฟ่"
    owner_name = "023 ปพิชญา"
    pickup_time = "17.30 - 19.30 น."
    cat_icon = "🐱"
    cat_note = "คาเฟ่น้องแมวสายรักษ์โลก ลดขยะอาหาร"

    saved_meals = 540
    reduced_kg = 215
    co2_kg = 530

    menu_items = [
        {
            "name": "กล่องขนมปังอุ้งเท้าแมวท้ายวัน",
            "category": "เบเกอรี่",
            "old_price": 180,
            "new_price": 75,
            "left": 4,
            "detail": "ขนมปังเนยสด ครัวซองต์ และเค้กชิ้นเล็กคละกัน",
        },
        {
            "name": "ข้าวกล่องหน้าแมวอกไก่ย่าง",
            "category": "อาหารจานเดียว",
            "old_price": 120,
            "new_price": 60,
            "left": 3,
            "detail": "ข้าวกล้อง อกไก่ย่าง และผักต้ม",
        },
        {
            "name": "ผลไม้รวมเซ็ตทาสแมว",
            "category": "ผลไม้",
            "old_price": 90,
            "new_price": 40,
            "left": 5,
            "detail": "ฝรั่ง แตงโม สับปะรด หั่นพอดีคำ",
        },
    ]

    return render_template_string(
        PAGE_HTML,
        shop_name=shop_name,
        owner_name=owner_name,
        pickup_time=pickup_time,
        cat_icon=cat_icon,
        cat_note=cat_note,
        saved_meals=saved_meals,
        reduced_kg=reduced_kg,
        co2_kg=co2_kg,
        menu_items=menu_items,
    )


if __name__ == "__main__":
    app.run(debug=True)