from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # ตัวแปรข้อมูลทั่วไปของธุรกิจ
    brand_info = {
        "name": "Green Life Shop",
       "tagline": "ช้อปสินค้ารักษ์โลก เริ่มต้นเปลี่ยนโลกได้ที่คุณ",
        "description": "Green Life Shop ร้านค้าออนไลน์ที่รวบรวมสินค้ารักษ์โลก ช่วยลดการใช้พลาสติกด้วยผลิตภัณฑ์ที่เป็นมิตรต่อสิ่งแวดล้อม ทุกการเลือกซื้อร่วมสร้างโลกที่สะอาดและยั่งยืน",
        "founder": "วรฤทัย องอาจ",
        "contact_email": "contact@ecoloop-green.com"
    }

    # ตัวแปรสถิติผลกระทบเชิงบวกต่อสิ่งแวดล้อม (Impact Metrics)
    eco_impact = {
        "plastic_reduced_kg": 100,
        "trees_planted": 50,
        "happy_customers": 100
    }

    # ตัวแปรรายการสินค้า (List of Dictionaries)
    products = [
        {
            "id": 1,
            "name": "แปรงสีฟันไม้ไผ่ธรรมชาติ",
            "category": "ของใช้ส่วนตัว",
            "price": 89,
            "eco_point": 15,
            "detail": "ด้ามทำจากไม้ไผ่ออร์แกนิก ขนแปรงนุ่ม ย่อยสลายได้ตามธรรมชาติ",
            "badge": "ขายดี"
        },
        {
            "id": 2,
            "name": "ชุดช้อนส้อมพกพาจากฟางข้าวสาลี",
            "category": "อุปกรณ์ทานอาหาร",
            "price": 129,
            "eco_point": 25,
            "detail": "น้ำหนักเบา ทนความร้อน พกพาสะดวก ลดการใช้ช้อนส้อมพลาสติกแบบใช้แล้วทิ้ง",
            "badge": "แนะนำ"
        },
        {
            "id": 3,
            "name": "ถุงผ้าฝ้ายดิบออร์แกนิก (ขนาดใหญ่)",
            "category": "กระเป๋าและบรรจุภัณฑ์",
            "price": 159,
            "eco_point": 30,
            "detail": "ผ้าฝ้ายไม่ฟอกสี ทนทาน ซักทำความสะอาดได้ รับน้ำหนักได้สูงสุด 10 กก.",
            "badge": "รักษ์โลก 100%"
        },
        {
            "id": 4,
            "name": "หลอดสเตนเลสพร้อมแปรงล้าง",
            "category": "อุปกรณ์ทานอาหาร",
            "price": 99,
            "eco_point": 20,
            "detail": "เกรดอาหาร (Food Grade 304) ไม่เป็นสนิม ใช้ซ้ำได้ตลอดอายุการใช้งาน",
            "badge": "ยอดนิยม"
        }
    ]

    # ส่งตัวแปรทั้งหมดไปแสดงผลที่ไฟล์ index.html
    return render_template(
        'index.html',
        brand=brand_info,
        impact=eco_impact,
        products=products
    )

if __name__ == '__main__':
    app.run(debug=True)