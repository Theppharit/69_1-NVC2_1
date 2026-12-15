# ===========================================================
# ข้อสอบกลางภาค : Eco-Business Website (Zero Waste Shop)
# ผู้จัดทำ : นาย ศุภสิน รื่นนุสาร  รหัส 68219100037
# ===========================================================

from flask import Flask, render_template_string
app = Flask(__name__)



student_name = "ศุภสิน รื่นนุสาร"
print("=== โปรแกรมโดย:", student_name, "===")  


def info(**detail):
    shop = {}
    shop["name"] = detail["name"]
    shop["slogan"] = detail["slogan"]
    shop["about"] = detail["about"]
    shop["phone"] = detail["phone"]
    shop["email"] = detail["email"]
    shop["address"] = detail["address"]
    return shop

shop = info(name="Green Gus Shop",
            slogan="ใช้ซ้ำ ลดขยะ รักษ์โลก",
            about="ร้านของเราขายสินค้าที่ใช้ซ้ำได้ เพื่อช่วยลดขยะพลาสติกในชีวิตประจำวัน",
            phone="081-234-5678",
            email="greengus@shop.com",
            address="นครราชสีมา")


def Products(name, price, detail):
    # คำนวณ VAT
    vat = price * 0.07
    total_price = price + vat
    return {
        "name": name,
        "price": price,
        "detail": detail,
        "vat": vat,
        "total": total_price
    }



product_names = ["ถุงผ้า", "แปรงสีฟันไม้ไผ่", "หลอดสแตนเลส",
                 "แก้วน้ำพกพา", "กล่องข้าวสแตนเลส", "สบู่ธรรมชาติ"]
product_prices = [59, 39, 49, 199, 259, 89]
product_details = ["ใช้แทนถุงพลาสติก", "ย่อยสลายได้ตามธรรมชาติ", "ใช้ซ้ำได้ ล้างง่าย",
                   "ลดแก้วพลาสติก", "แทนกล่องโฟม", "ไม่มีบรรจุภัณฑ์พลาสติก"]

product_list = []
i = 0
while i < len(product_names):
    product_list.append(Products(product_names[i], product_prices[i], product_details[i]))
    i = i + 1


print("\n=== สรุปสินค้า VAT และราคาสุทธิ ===")
for index, item in enumerate(product_list, start=1):
    print(f"ลำดับที่ {index} | สินค้า: {item['name']} | ราคา: {item['price']} บาท | VAT: {item['vat']:.2f} บาท | ราคาสุทธิ: {item['total']:.2f} บาท")



def calculate_impact(*num):
    
    total = num[0] * num[1]
    return total

customers = 850
bags_saved = calculate_impact(customers, 15)      # ลูกค้า 850 คน คนละ 15 ใบ
straws_saved = calculate_impact(customers, 30)    # คนละ 30 หลอด
cups_saved = calculate_impact(customers, 20)      # คนละ 20 แก้ว
    
impacts = [
    {"title": "ลูกค้าที่ร่วมรักษ์โลก", "number": customers, "unit": "คน"},
    {"title": "ถุงพลาสติกที่ลดได้", "number": bags_saved, "unit": "ใบ"},
    {"title": "หลอดพลาสติกที่ลดได้", "number": straws_saved, "unit": "หลอด"},
    {"title": "แก้วพลาสติกที่ลดได้", "number": cups_saved, "unit": "ใบ"},
]



def Mybangkasfam(hello, *members):
    team = []
    for mem in members:
        team.append(hello + mem)
    return team

team = Mybangkasfam("คุณ", "ฟิล์ม", "เบิร์ด", "กาย", "โตโร่")



PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ shop.name }}</title>
    <style>
        body {
            margin: 0;
            font-family: Tahoma, sans-serif;
            background: #f1f8f2;
            color: #2e3b30;
        }
        header {
            background: #2e7d32;
            color: white;
            text-align: center;
            padding: 40px 20px;
        }
        header h1 { margin: 0; font-size: 40px; }
        nav {
            background: #1b5e20;
            text-align: center;
            padding: 10px;
        }
        nav a {
            color: white;
            text-decoration: none;
            margin: 0 15px;
        }
        section {
            max-width: 1000px;
            margin: auto;
            padding: 30px 20px;
        }
        h2 { color: #2e7d32; border-bottom: 3px solid #81c784; padding-bottom: 5px; }
        .box-list {
            display: flex;
            flex-wrap: wrap;
            gap: 15px;
        }
        .card {
            background: white;
            border-radius: 10px;
            padding: 15px;
            width: 280px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.1);
        }
        .card h3 { margin-top: 0; color: #388e3c; }
        .total { font-weight: bold; color: #c62828; }
        .impact { background: #c8e6c9; text-align: center; width: 200px; }
        .impact .num { font-size: 32px; font-weight: bold; color: #1b5e20; }
        .team { text-align: center; width: 150px; }
        footer {
            background: #2e7d32;
            color: white;
            text-align: center;
            padding: 20px;
        }
    </style>
</head>
<body>

    <header>
        <h1>{{ shop.name }}</h1>
        <p>{{ shop.slogan }}</p>
    </header>

    <nav>
        <a href="#about">เกี่ยวกับเรา</a>
        <a href="#products">สินค้า</a>
        <a href="#impact">ผลกระทบ</a>
        <a href="#team">ทีมงาน</a>
        <a href="#contact">ติดต่อ</a>
    </nav>

    <section id="about">
        <h2>เกี่ยวกับเรา</h2>
        <p>{{ shop.about }}</p>
    </section>

    <section id="products">
        <h2>สินค้าของเรา</h2>
        <div class="box-list">
            {% for item in product_list %}
            <div class="card">
                <h3>{{ loop.index }}. {{ item.name }}</h3>
                <p>{{ item.detail }}</p>
                <p>ราคา : {{ item.price }} บาท</p>
                <p>VAT 7% : {{ "%.2f"|format(item.vat) }} บาท</p>
                <p class="total">ราคาสุทธิ : {{ "%.2f"|format(item.total) }} บาท</p>
            </div>
            {% endfor %}
        </div>
    </section>

    <section id="impact">
        <h2>ผลกระทบเชิงบวกต่อสิ่งแวดล้อม</h2>
        <div class="box-list">
            {% for i in impacts %}
            <div class="card impact">
                <div class="num">{{ i.number }}</div>
                <p>{{ i.title }} ({{ i.unit }})</p>
            </div>
            {% endfor %}
        </div>
    </section>

    <section id="team">
        <h2>ทีมงานของเรา</h2>
        <div class="box-list">
            {% for mem in team %}
            <div class="card team">{{ mem }}</div>
            {% endfor %}
        </div>
    </section>

    <section id="contact">
        <h2>ติดต่อเรา</h2>
        <p>โทร : {{ shop.phone }}</p>
        <p>อีเมล : {{ shop.email }}</p>
        <p>ที่อยู่ : {{ shop.address }}</p>
    </section>

    <footer>
        จัดทำโดย นาย {{ student_name }} 68219100037
    </footer>

</body>
</html>
"""



@app.route("/")
def index():
    return render_template_string(PAGE,
                                  shop=shop,
                                  product_list=product_list,
                                  impacts=impacts,
                                  team=team,
                                  student_name=student_name)

if __name__ == "__main__":
    app.run(debug=True)
