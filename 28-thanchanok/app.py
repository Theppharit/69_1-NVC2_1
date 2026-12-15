from flask import Flask, render_template_string

app = Flask(__name__)

business_name = "GreenLoop"
tagline = "เปลี่ยนโลกให้น่าอยู่ เริ่มต้นที่ตัวเรา"

products = [
    {"name": "ถุงผ้ารักษ์โลก", "price": 129, "emoji": "👜"},
    {"name": "แก้วน้ำพกพา", "price": 199, "emoji": "🥤"},
    {"name": "หลอดไม้ไผ่", "price": 59, "emoji": "🎋"},
    {"name": "กล่องข้าวรักษ์โลก", "price": 159, "emoji": "🍱"}
]

plastic_reduced = 1250
happy_customers = 350

@app.route("/")
def home():
    with open("index.html", "r", encoding="utf-8") as file:
        html = file.read()

    return render_template_string(
        html,
        business_name=business_name,
        tagline=tagline,
        products=products,
        plastic_reduced=plastic_reduced,
        happy_customers=happy_customers
    )

if __name__ == "__main__":
    app.run(debug=True)