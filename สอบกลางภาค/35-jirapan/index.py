from flask import Flask, render_template, request

app = Flask(__name__)

# 1. ตัวแปรข้อมูลธุรกิจ (Business Information)
business_info = {
    "name": "Hogwarts Eco-Magic Shop",
    "slogan": "เสกโลกให้สีเขียว ด้วยนวัตกรรมรักษ์โลกไร้ขยะพลาสติก",
    "mission": "นำศาสตร์แห่งสมุนไพรและเวทมนตร์ มาทดแทนพลาสติกใช้ครั้งเดียวทิ้ง เพื่อปกป้องโลกทั้งใบ",
    "founder": "จิราพรรณ จั่นช้อย",
    "student_id": "68219100040"
}

# 2. ตัวแปรสถิติผลกระทบเชิงบวกต่อสิ่งแวดล้อม (Environmental Impact)
eco_impact = {
    "plastic_saved_kg": 1450,
    "trees_planted": 320,
    "carbon_reduced_kg": 2895
}

# 3. ตัวแปรรายการสินค้ารักษ์โลกธีมเวทมนตร์ (7 รายการ)
products = [
    {
        "id": 1,
        "name": "แก้วมัคเซรามิกถ้วยอัคนี (Goblet of Fire Cup)",
        "price": 299,
        "eco_point": "ทดแทนแก้วกาแฟกระดาษ/พลาสติก 400 ใบ/ปี",
        "description": "แก้วปั้นมือจากดินเผาธรรมชาติ เคลือบสีเปลวไฟสีน้ำเงิน ใช้ซ้ำได้ตลอดกาล",
        "badge": "ไอเทมตำนาน 🔥"
    },
    {
        "id": 2,
        "name": "ชุดช้อนส้อมไม้ไผ่ไม้กายสิทธิ์",
        "price": 129,
        "eco_point": "ลดขยะช้อนส้อมพลาสติก 100 ครั้ง/ปี",
        "description": "สลักจากไม้ไผ่ธรรมชาติ 100% มาพร้อมถุงผ้าลินิน พกพาง่ายเหมือนไม้กายสิทธิ์",
        "badge": "ไอเทมยอดฮิต"
    },
    {
        "id": 3,
        "name": "กระบอกน้ำเก็บอุณหภูมิสูตรน้ำยาสรรพรส",
        "price": 350,
        "eco_point": "ลดขยะขวดพลาสติกเฉลี่ย 300 ขวด/ปี",
        "description": "สแตนเลสเกรดพรีเมียม เก็บความเย็นได้ 24 ชม. ปลอดสารพิษ ใช้ซ้ำได้ตลอดกาล",
        "badge": "แนะนำโดยศาสตราจารย์"
    },
    {
        "id": 4,
        "name": "สบู่ก้อนสมุนไพรเรือนกระจกที่ 3",
        "price": 180,
        "eco_point": "ไร้ขวดพลาสติก 100% (Zero Waste)",
        "description": "สกัดจากพืชออร์แกนิกแท้ บรรจุในกล่องกระดาษคราฟท์รีไซเคิล ย่อยสลายได้หมดจด",
        "badge": "รักษ์โลกขั้นสุด"
    },
    {
        "id": 5,
        "name": "ถุงผ้าแคนวาสขยายพื้นที่ไร้ขีดจำกัด",
        "price": 159,
        "eco_point": "ทดแทนถุงพลาสติกหูหิ้วได้ 500 ใบ",
        "description": "ผ้าแคนวาสหนาพิเศษ จุของได้เยอะ ทนทาน ซักใช้ซ้ำได้นับพันครั้ง",
        "badge": "ขายดีอันดับ 1"
    },
    {
        "id": 6,
        "name": "หลอดดูดแก้วโบโรซิลิเกตแห่งเรเวนคลอ",
        "price": 119,
        "eco_point": "ลดขยะหลอดพลาสติกได้มากกว่า 365 หลอด/ปี",
        "description": "หลอดแก้วใสเกรดทนความร้อนสูง มาพร้อมแปรงล้างหลอดขนธรรมชาติและกล่องไม้",
        "badge": "ไอเทมใหม่ ✨"
    },
    {
        "id": 7,
        "name": "สมุดบันทึกกระดาษใยสับปะรดแห่งฮอกวอตส์",
        "price": 195,
        "eco_point": "ไม่ตัดต้นไม้ 100% ผลิตจากวัสดุเหลือทิ้งทางการเกษตร",
        "description": "กระดาษถนอมสายตาทำจากเปลือกสับปะรดรีไซเคิล ย่อยสลายได้ตามธรรมชาติ",
        "badge": "สายจดบันทึก 🦉"
    }
]

@app.route("/", methods=["GET", "POST"])
def home():
    order_message = None
    if request.method == "POST":
        customer_name = request.form.get("customer_name")
        selected_product = request.form.get("product_name")
        quantity = int(request.form.get("quantity", 1))
        order_message = f"นกฮูกได้รับคำสั่งซื้อจากคุณ {customer_name} แล้ว! สินค้า '{selected_product}' จำนวน {quantity} ชิ้น กำลังเตรียมจัดส่ง (รายได้ส่วนหนึ่งร่วมสมทบทุนปลูกป่าต้องห้าม)"

    return render_template(
        "index.html",
        info=business_info,
        impact=eco_impact,
        products=products,
        order_message=order_message
    )

if __name__ == "__main__":
    app.run(debug=True)
