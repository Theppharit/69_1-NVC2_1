from flask import Flask, render_template_string, request
from datetime import datetime

app = Flask(__name__)

# ---------------- ฟังก์ชัน ----------------

def get_greeting():
    hour = datetime.now().hour
    if hour < 12:
        return "🌅 สวัสดีตอนเช้า"
    elif hour < 17:
        return "☀️ สวัสดีตอนบ่าย"
    return "🌙 สวัสดีตอนเย็น"


def calculate_grade(score):
    if score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    return "F"


def calculate_bmi(weight, height_cm):
    height_m = height_cm / 100
    return round(weight / (height_m * height_m), 2)


@app.context_processor
def inject_functions():
    return {"get_greeting": get_greeting}


@app.template_filter("baht")
def baht(value):
    return f"{value:,.2f} บาท"


# ---------------- ข้อมูลสินค้า ----------------

products = [
    {"id": 1, "name": "📒 สมุดโน้ต", "price": 35},
    {"id": 2, "name": "🖊️ ปากกา", "price": 12.5},
    {"id": 3, "name": "🎒 กระเป๋านักเรียน", "price": 890},
    {"id": 4, "name": "📐 ไม้บรรทัด", "price": 15},
    {"id": 5, "name": "🧮 เครื่องคิดเลข", "price": 150},
]


# ---------------- HTML TEMPLATE ----------------

PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ title }}</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    font-family: Tahoma, sans-serif;
    background: #f5f6ff;
    color: #252747;
}

/* NAVBAR */
nav {
    background: white;
    padding: 15px 5%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
    box-shadow: 0 3px 15px #0000000c;
    position: sticky;
    top: 0;
    z-index: 100;
}

.logo {
    font-size: 21px;
    font-weight: bold;
    color: #7048e8;
}

.menu {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
}

.menu a {
    text-decoration: none;
    color: #555;
    padding: 11px 15px;
    border-radius: 10px;
    font-size: 14px;
    transition: .2s;
}

.menu a:hover, .menu a.active {
    background: #eee9ff;
    color: #7048e8;
}

/* HEADER */
.hero {
    background: linear-gradient(135deg, #8257ee, #4285f4);
    padding: 55px 20px;
    text-align: center;
    color: white;
}

.hero h1 {
    font-size: 32px;
    margin: 0 0 12px;
}

.hero p {
    font-size: 16px;
    opacity: .9;
}

/* CONTENT */
.container {
    max-width: 850px;
    margin: 35px auto;
    padding: 0 20px;
}

.card {
    background: white;
    padding: 30px;
    border-radius: 20px;
    margin-bottom: 22px;
    box-shadow: 0 5px 20px #00000009;
    border: 1px solid #eeeaf9;
}

.card h2 {
    color: #7048e8;
    margin-top: 0;
}

.description {
    color: #888;
    line-height: 1.7;
}

/* INPUT */
label {
    display: block;
    margin: 16px 0 7px;
    font-weight: bold;
}

input {
    width: 100%;
    padding: 14px;
    border: 1px solid #ddd;
    border-radius: 11px;
    font-size: 16px;
    outline: none;
}

input:focus {
    border-color: #8257ee;
    box-shadow: 0 0 0 3px #8257ee20;
}

/* BUTTON */
button, .btn {
    display: inline-block;
    border: none;
    background: linear-gradient(135deg, #8257ee, #5b62e8);
    color: white;
    padding: 13px 22px;
    border-radius: 11px;
    margin-top: 20px;
    font-size: 15px;
    text-decoration: none;
    cursor: pointer;
    transition: .2s;
}

button:hover, .btn:hover {
    transform: translateY(-3px);
    box-shadow: 0 5px 15px #7048e850;
}

/* RESULT */
.result {
    margin-top: 20px;
    padding: 18px;
    border-radius: 12px;
    background: #e8fff3;
    color: #087443;
    border-left: 5px solid #18b875;
    line-height: 1.8;
}

.error {
    background: #fff0f0;
    color: #c62828;
    border-color: #ef4444;
}

/* HOME MENU */
.features {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 18px;
}

.feature {
    background: white;
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    box-shadow: 0 4px 15px #0000000a;
    transition: .25s;
    border: 1px solid #eeeaf9;
}

.feature:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 20px #7048e825;
}

.emoji {
    font-size: 43px;
    margin-bottom: 10px;
}

.feature h3 { color: #7048e8; }

.feature p {
    color: #888;
    font-size: 14px;
}

.feature a {
    display: inline-block;
    background: #eee9ff;
    color: #7048e8;
    padding: 10px 18px;
    border-radius: 9px;
    text-decoration: none;
    margin-top: 10px;
}

/* TABLE */
table {
    width: 100%;
    border-collapse: collapse;
}

th {
    background: #eee9ff;
    color: #7048e8;
}

th, td {
    padding: 15px;
    text-align: left;
    border-bottom: 1px solid #eee;
}

td input {
    max-width: 110px;
    padding: 10px;
}

/* FOOTER */
footer {
    text-align: center;
    padding: 25px;
    color: #999;
    margin-top: 40px;
}

@media(max-width: 600px) {
    nav { justify-content: center; }
    .menu { justify-content: center; }
    .menu a { padding: 9px; font-size: 12px; }
    .hero h1 { font-size: 25px; }
    .card { padding: 20px; }
    th, td { padding: 9px; }
}
</style>
</head>

<body>

<nav>
    <div class="logo">✨ My Function</div>
    <div class="menu">
        <a href="/" class="{{ 'active' if page == 'home' else '' }}">🏠 หน้าแรก</a>
        <a href="/grade" class="{{ 'active' if page == 'grade' else '' }}">📝 คิดเกรด</a>
        <a href="/bmi" class="{{ 'active' if page == 'bmi' else '' }}">💚 BMI</a>
        <a href="/products" class="{{ 'active' if page == 'products' else '' }}">🛍️ สินค้า</a>
    </div>
</nav>

<header class="hero">
    <h1>{{ heading }}</h1>
    <p>{{ subtitle }}</p>
</header>

<main class="container">

{% if page == 'home' %}

    <div class="card">
        <h2>{{ get_greeting() }} 👋</h2>
        <p class="description">
            ยินดีต้อนรับเข้าสู่เว็บไซต์ตัวอย่างการใช้งาน
            ฟังก์ชัน Python ร่วมกับ Flask 🎉
        </p>
        <p>เลือกเมนูที่ต้องการใช้งานได้เลยครับ</p>
    </div>

    <div class="features">
        <div class="feature">
            <div class="emoji">📝</div>
            <h3>ระบบคิดเกรด</h3>
            <p>คำนวณเกรดจากคะแนน 0-100</p>
            <a href="/grade">เข้าใช้งาน →</a>
        </div>

        <div class="feature">
            <div class="emoji">💚</div>
            <h3>ระบบ BMI</h3>
            <p>คำนวณค่าดัชนีมวลกาย</p>
            <a href="/bmi">เข้าใช้งาน →</a>
        </div>

        <div class="feature">
            <div class="emoji">🛍️</div>
            <h3>รายการสินค้า</h3>
            <p>เลือกจำนวนสินค้าและคำนวณราคา</p>
            <a href="/products">เข้าใช้งาน →</a>
        </div>
    </div>

{% elif page == 'grade' %}

    <div class="card">
        <h2>📝 ระบบคำนวณเกรด</h2>
        <p class="description">กรอกคะแนนเพื่อคำนวณเกรดของคุณ</p>

        <form method="post">
            <label>📊 คะแนน (0-100)</label>
            <input type="number" name="score" min="0" max="100"
                   step="any" placeholder="กรอกคะแนนของคุณ" required>
            <button type="submit">✨ คำนวณเกรด</button>
        </form>

        {% if result is not none %}
        <div class="result">
            🎉 คะแนน {{ score }}<br>
            เกรดที่ได้คือ: <b>{{ result }}</b>
        </div>
        {% endif %}

        {% if error %}
        <div class="result error">⚠️ {{ error }}</div>
        {% endif %}
    </div>

{% elif page == 'bmi' %}

    <div class="card">
        <h2>💚 ระบบคำนวณ BMI</h2>
        <p class="description">กรอกข้อมูลเพื่อคำนวณค่า BMI</p>

        <form method="post">
            <label>⚖️ น้ำหนัก (กิโลกรัม)</label>
            <input type="number" name="weight" step="any" min="0.1"
                   placeholder="กรอกน้ำหนัก" required>

            <label>📏 ส่วนสูง (เซนติเมตร)</label>
            <input type="number" name="height" step="any" min="0.1"
                   placeholder="กรอกส่วนสูง" required>

            <button type="submit">💚 คำนวณ BMI</button>
        </form>

        {% if result is not none %}
        <div class="result">
            📊 ค่า BMI: <b>{{ result }}</b>
            <p>หมายเหตุ: BMI เป็นเพียงค่าคำนวณเบื้องต้น การแปลผลในวัยรุ่นควรพิจารณาอายุและพัฒนาการร่วมด้วย</p>
        </div>
        {% endif %}

        {% if error %}
        <div class="result error">⚠️ {{ error }}</div>
        {% endif %}
    </div>

{% elif page == 'products' %}

    <div class="card">
        <h2>🛍️ รายการสินค้า</h2>
        <p class="description">กรอกจำนวนสินค้าที่ต้องการซื้อ แล้วกดคำนวณราคารวม</p>

        <form method="post">
            <table>
                <tr>
                    <th>สินค้า</th>
                    <th>ราคา</th>
                    <th>จำนวน</th>
                </tr>
                {% for p in products %}
                <tr>
                    <td>{{ p.name }}</td>
                    <td>{{ p.price | baht }}</td>
                    <td>
                        <input type="number" name="qty_{{ p.id }}"
                               min="0" max="999"
                               value="{{ quantities.get(p.id, 0) }}">
                    </td>
                </tr>
                {% endfor %}
            </table>
            <button type="submit">🧮 คำนวณราคารวม</button>
        </form>

        {% if total is not none %}
        <div class="result">
            <h3>🧾 สรุปรายการสั่งซื้อ</h3>
            {% for item in order %}
                {% if item.quantity > 0 %}
                    {{ item.name }} x {{ item.quantity }}
                    = {{ item.subtotal | baht }}<br>
                {% endif %}
            {% endfor %}
            <hr>
            💰 ยอดรวมทั้งหมด: <b>{{ total | baht }}</b>
        </div>
        {% endif %}
    </div>

{% endif %}

</main>

<footer>
    💜 สร้างด้วย Python Flask | My Function Website ✨
</footer>

</body>
</html>
"""


# ---------------- ระบบแสดงหน้าเว็บ ----------------

def show_page(page, heading, subtitle, result=None, error=None, **extra):
    return render_template_string(
        PAGE,
        page=page,
        title=heading,
        heading=heading,
        subtitle=subtitle,
        result=result,
        error=error,
        products=products,
        **extra
    )


# หน้าแรก
@app.route("/")
def home():
    return show_page(
        "home",
        "✨ ยินดีต้อนรับ",
        "เว็บไซต์ตัวอย่างการใช้งานฟังก์ชัน Python"
    )


# หน้าคิดเกรด
@app.route("/grade", methods=["GET", "POST"])
def grade():
    result = None
    error = None
    score = None

    if request.method == "POST":
        try:
            score = float(request.form["score"])
            if not 0 <= score <= 100:
                error = "กรุณากรอกคะแนนระหว่าง 0-100"
            else:
                result = calculate_grade(score)
        except (ValueError, TypeError, KeyError):
            error = "กรุณากรอกตัวเลขให้ถูกต้อง"

    return show_page(
        "grade", "📝 ระบบคิดเกรด", "คำนวณเกรดจากคะแนนของคุณ",
        result=result, error=error, score=score
    )


# หน้า BMI
@app.route("/bmi", methods=["GET", "POST"])
def bmi():
    result = None
    error = None

    if request.method == "POST":
        try:
            weight = float(request.form["weight"])
            height = float(request.form["height"])

            if weight <= 0 or height <= 0:
                error = "กรุณากรอกตัวเลขที่มากกว่า 0"
            else:
                result = calculate_bmi(weight, height)
        except (ValueError, TypeError, KeyError):
            error = "กรุณากรอกข้อมูลให้ถูกต้อง"

    return show_page(
        "bmi", "💚 ระบบคำนวณ BMI", "คำนวณค่าดัชนีมวลกาย",
        result=result, error=error
    )


# หน้าสินค้า
@app.route("/products", methods=["GET", "POST"])
def product_page():
    quantities = {}
    order = []
    total = None

    if request.method == "POST":
        total = 0
        for p in products:
            try:
                quantity = int(request.form.get(f"qty_{p['id']}", 0))
                quantity = max(0, min(quantity, 999))
            except (ValueError, TypeError):
                quantity = 0

            subtotal = p["price"] * quantity
            total += subtotal
            quantities[p["id"]] = quantity
            order.append({
                "name": p["name"],
                "quantity": quantity,
                "subtotal": subtotal
            })

    return show_page(
        "products", "🛍️ รายการสินค้า", "เลือกสินค้าและคำนวณราคารวม",
        quantities=quantities, order=order, total=total
    )


# ---------------- เริ่มต้นโปรแกรม ----------------

if __name__ == "__main__":
    app.run(debug=True)
