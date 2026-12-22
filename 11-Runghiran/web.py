
from flask import Flask, render_template_string, request
from datetime import datetime

app = Flask(__name__)


# ---------- ฟังก์ชัน ----------

def get_greeting():
    hour = datetime.now().hour
    if hour < 12:
        return "สวัสดีตอนเช้า ☀️"
    elif hour < 17:
        return "สวัสดีตอนบ่าย 🌤️"
    return "สวัสดีตอนเย็น 🌙"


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


def calculate_bmi(weight, height):
    h = height / 100
    bmi = weight / (h * h)

    if bmi < 18.5:
        result = "น้ำหนักน้อย"
    elif bmi < 23:
        result = "สมส่วน"
    elif bmi < 25:
        result = "น้ำหนักเกิน"
    else:
        result = "อ้วน"

    return round(bmi, 2), result


def calculate_vat(price):
    return round(price * 0.07, 2), round(price * 1.07, 2)


def calculate_discount(price, discount):
    saved = price * discount / 100
    return round(saved, 2), round(price - saved, 2)


def convert_temperature(celsius):
    return round((celsius * 9 / 5) + 32, 2)


@app.context_processor
def inject_functions():
    return {"get_greeting": get_greeting}


@app.template_filter("baht")
def baht(value):
    return f"{value:,.2f} บาท"


# ---------- หน้าเว็บไซต์ ----------

PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Sea Weve</title>

<style>

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: Tahoma, sans-serif;
    background: #eff8ff;
    color: #183b5b;
}

/* HEADER */

header {
    position: relative;
    overflow: hidden;
    text-align: center;
    padding: 65px 20px 75px;
    color: white;
    background: linear-gradient(
        135deg,
        #38bdf8,
        #2563eb,
        #172554
    );
}

header h1 {
    font-size: 48px;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

header p {
    font-size: 16px;
    margin-top: 10px;
}

.duck {
    position: absolute;
    font-size: 65px;
    opacity: 0.9;
}

.duck.left {
    left: 8%;
    top: 25px;
    transform: rotate(-15deg);
}

.duck.right {
    right: 8%;
    bottom: 20px;
    transform: rotate(15deg);
}

.wave {
    position: absolute;
    bottom: -2px;
    left: 0;
    width: 100%;
    font-size: 35px;
    letter-spacing: 8px;
    color: #eff8ff;
    white-space: nowrap;
}

/* NAVIGATION */

nav {
    background: #164e83;
    padding: 17px;
    text-align: center;
    position: sticky;
    top: 0;
    z-index: 10;
    box-shadow: 0 3px 10px rgba(0,0,0,.1);
}

nav a {
    color: white;
    text-decoration: none;
    margin: 0 12px;
    font-size: 14px;
    transition: .3s;
}

nav a:hover {
    color: #7dd3fc;
}

/* MAIN */

main {
    max-width: 800px;
    margin: auto;
    padding: 40px 20px;
}

.intro {
    text-align: center;
    margin-bottom: 35px;
}

.intro h2 {
    color: #1673bd;
    font-size: 28px;
    margin-bottom: 10px;
}

.intro p {
    color: #64839c;
}

/* CALCULATOR - VERTICAL */

.grid {
    display: flex;
    flex-direction: column;
    gap: 25px;
}

/* BOX */

.box {
    background: white;
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #dbeafe;
    box-shadow: 0 5px 18px rgba(30,100,180,.08);
    transition: .3s;
    scroll-margin-top: 85px;
}

.box:hover {
    transform: translateY(-4px);
    box-shadow: 0 10px 25px rgba(30,100,180,.15);
}

.box h2 {
    color: #1976c9;
    font-size: 22px;
    margin-bottom: 20px;
    padding-bottom: 12px;
    border-bottom: 2px solid #dbeafe;
}

/* INPUT */

label {
    display: block;
    margin: 14px 0 7px;
    font-size: 15px;
    font-weight: bold;
    color: #315d80;
}

input {
    width: 100%;
    padding: 14px;
    border: 1px solid #bfdbfe;
    border-radius: 10px;
    font-size: 16px;
    outline: none;
    transition: .3s;
}

input:focus {
    border-color: #2196f3;
    box-shadow: 0 0 0 3px rgba(33,150,243,.12);
}

/* BUTTON */

button {
    width: 100%;
    margin-top: 20px;
    padding: 14px;
    border: none;
    border-radius: 10px;
    background: linear-gradient(
        135deg,
        #38bdf8,
        #2563eb,
        #1e40af
    );
    color: white;
    font-size: 16px;
    font-weight: bold;
    cursor: pointer;
    transition: .3s;
}

button:hover {
    transform: scale(1.02);
    box-shadow: 0 5px 15px rgba(37,99,235,.25);
}

/* RESULT */

.result {
    background: linear-gradient(
        135deg,
        #e0f2fe,
        #eff6ff
    );
    border-left: 5px solid #2196f3;
    padding: 17px;
    margin-top: 20px;
    border-radius: 10px;
    line-height: 2;
}

.error {
    background: #fef2f2;
    border-color: #ef4444;
}

/* TABLE */

table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 10px;
}

th, td {
    padding: 14px 10px;
    border-bottom: 1px solid #dbeafe;
    text-align: left;
}

th {
    color: #1673bd;
    background: #eff8ff;
}

/* FOOTER */

footer {
    background: linear-gradient(
        135deg,
        #2563eb,
        #172554
    );
    color: white;
    text-align: center;
    padding: 35px 20px;
    margin-top: 40px;
    line-height: 2;
}

footer .duck-footer {
    font-size: 35px;
}

/* MOBILE */

@media(max-width: 600px) {

    header h1 {
        font-size: 35px;
    }

    .duck {
        font-size: 40px;
    }

    nav {
        position: relative;
        line-height: 2.2;
    }

    nav a {
        margin: 5px 8px;
    }

    .box {
        padding: 22px;
    }

    main {
        padding: 25px 15px;
    }
}

</style>
</head>

<body>

<!-- HEADER -->

<header>

    <div class="duck left">🦆</div>
    <div class="duck right">🐥</div>

    <h1>🌊 Sea Weve</h1>

    <p>{{ get_greeting() }}</p>

    <p>Welcome to Sea Weve Calculator</p>

    <div class="wave">🌊 🌊 🌊 🌊 🌊 🌊 🌊</div>

</header>


<!-- NAVIGATION -->

<nav>
    <a href="#">🏠 หน้าหลัก</a>
    <a href="#grade">📚 คิดเกรด</a>
    <a href="#bmi">⚖️ BMI</a>
    <a href="#products">🛒 สินค้า</a>
    <a href="#vat">💰 VAT</a>
    <a href="#discount">🏷️ ส่วนลด</a>
    <a href="#temperature">🌡️ อุณหภูมิ</a>
</nav>


<main>

<div class="intro">
    <h2>🐤 Sea Weve Calculator</h2>
    <p>รวมเครื่องมือคำนวณไว้ในเว็บไซต์เดียว</p>
    <p>ใช้งานง่าย สะดวก และรวดเร็ว 🌊</p>
</div>


<div class="grid">

<!-- 1 GRADE -->

<section class="box" id="grade">

<h2>📚 1. คำนวณเกรด</h2>

<form method="post">
<input type="hidden" name="action" value="grade">

<label>กรอกคะแนน (0-100)</label>
<input type="number" name="score"
min="0" max="100" step="any" required>

<button type="submit">📝 คำนวณเกรด</button>
</form>

{% if grade_result %}
<div class="result">
คะแนน {{ grade_result.score }}<br>
เกรดที่ได้: <b>{{ grade_result.grade }}</b>
</div>
{% endif %}

{% if grade_error %}
<div class="result error">{{ grade_error }}</div>
{% endif %}

</section>


<!-- 2 BMI -->

<section class="box" id="bmi">

<h2>⚖️ 2. คำนวณ BMI</h2>

<form method="post">
<input type="hidden" name="action" value="bmi">

<label>น้ำหนัก (กิโลกรัม)</label>
<input type="number" name="weight"
min="0.1" step="any" required>

<label>ส่วนสูง (เซนติเมตร)</label>
<input type="number" name="height"
min="0.1" step="any" required>

<button type="submit">⚖️ คำนวณ BMI</button>
</form>

{% if bmi_result %}
<div class="result">
ค่า BMI: <b>{{ bmi_result.bmi }}</b><br>
ผลลัพธ์: {{ bmi_result.text }}
</div>
{% endif %}

{% if bmi_error %}
<div class="result error">{{ bmi_error }}</div>
{% endif %}

</section>


<!-- 3 PRODUCTS -->

<section class="box" id="products">

<h2>🛒 3. รายการสินค้า</h2>

<table>
<tr>
<th>สินค้า</th>
<th>ราคา</th>
</tr>

{% for p in products %}
<tr>
<td>{{ p.name }}</td>
<td>{{ p.price | baht }}</td>
</tr>
{% endfor %}

</table>

<div class="result">
ราคารวมทั้งหมด: <b>{{ total | baht }}</b>
</div>

</section>


<!-- 4 VAT -->

<section class="box" id="vat">

<h2>💰 4. คำนวณภาษี VAT 7%</h2>

<form method="post">
<input type="hidden" name="action" value="vat">

<label>ราคาสินค้า (บาท)</label>
<input type="number" name="price"
min="0" step="any" required>

<button type="submit">💰 คำนวณ VAT</button>
</form>

{% if vat_result %}
<div class="result">
ภาษี VAT: {{ vat_result.vat | baht }}<br>
ราคารวมภาษี: <b>{{ vat_result.total | baht }}</b>
</div>
{% endif %}

{% if vat_error %}
<div class="result error">{{ vat_error }}</div>
{% endif %}

</section>


<!-- 5 DISCOUNT -->

<section class="box" id="discount">

<h2>🏷️ 5. คำนวณส่วนลดสินค้า</h2>

<form method="post">
<input type="hidden" name="action" value="discount">

<label>ราคาสินค้า (บาท)</label>
<input type="number" name="price"
min="0" step="any" required>

<label>ส่วนลด (%)</label>
<input type="number" name="discount"
min="0" max="100" step="any" required>

<button type="submit">🏷️ คำนวณส่วนลด</button>
</form>

{% if discount_result %}
<div class="result">
ลดราคา: {{ discount_result.saved | baht }}<br>
ราคาสุทธิ: <b>{{ discount_result.total | baht }}</b>
</div>
{% endif %}

{% if discount_error %}
<div class="result error">{{ discount_error }}</div>
{% endif %}

</section>


<!-- 6 TEMPERATURE -->

<section class="box" id="temperature">

<h2>🌡️ 6. แปลงอุณหภูมิ</h2>

<form method="post">
<input type="hidden" name="action" value="temperature">

<label>อุณหภูมิ (Celsius °C)</label>
<input type="number" name="celsius"
step="any" required>

<button type="submit">🌡️ แปลงอุณหภูมิ</button>
</form>

{% if temp_result is not none %}
<div class="result">
อุณหภูมิ Fahrenheit:<br>
<b>{{ temp_result }} °F</b>
</div>
{% endif %}

{% if temp_error %}
<div class="result error">{{ temp_error }}</div>
{% endif %}

</section>

</div>

</main>


<!-- FOOTER -->

<footer>

<div class="duck-footer">🦆 🐥 🦆</div>

<h2>🌊 Sea Weve</h2>

<p>Thank you for visiting our website</p>

<p>เว็บไซต์ตัวอย่างการใช้งาน Python Flask</p>

</footer>

</body>
</html>
"""


# ---------- ระบบประมวลผล ----------

@app.route("/", methods=["GET", "POST"])
def index():

    grade_result = grade_error = None
    bmi_result = bmi_error = None
    vat_result = vat_error = None
    discount_result = discount_error = None
    temp_result = temp_error = None

    if request.method == "POST":
        action = request.form.get("action")

        try:
            if action == "grade":
                score = float(request.form["score"])

                if not 0 <= score <= 100:
                    grade_error = "กรุณากรอกคะแนนระหว่าง 0-100"
                else:
                    grade_result = {
                        "score": score,
                        "grade": calculate_grade(score)
                    }

            elif action == "bmi":
                weight = float(request.form["weight"])
                height = float(request.form["height"])

                if weight <= 0 or height <= 0:
                    bmi_error = "กรุณากรอกค่ามากกว่า 0"
                else:
                    bmi, result = calculate_bmi(weight, height)
                    bmi_result = {
                        "bmi": bmi,
                        "text": result
                    }

            elif action == "vat":
                price = float(request.form["price"])

                if price < 0:
                    vat_error = "ราคาต้องไม่ติดลบ"
                else:
                    vat, total_vat = calculate_vat(price)
                    vat_result = {
                        "vat": vat,
                        "total": total_vat
                    }

            elif action == "discount":
                price = float(request.form["price"])
                discount = float(request.form["discount"])

                if price < 0 or not 0 <= discount <= 100:
                    discount_error = "กรุณากรอกข้อมูลให้ถูกต้อง"
                else:
                    saved, total_discount = calculate_discount(
                        price, discount
                    )

                    discount_result = {
                        "saved": saved,
                        "total": total_discount
                    }

            elif action == "temperature":
                celsius = float(request.form["celsius"])
                temp_result = convert_temperature(celsius)

        except (ValueError, KeyError):
            if action == "grade":
                grade_error = "กรุณากรอกคะแนนเป็นตัวเลข"
            elif action == "bmi":
                bmi_error = "กรุณากรอกข้อมูล BMI ให้ถูกต้อง"
            elif action == "vat":
                vat_error = "กรุณากรอกราคาเป็นตัวเลข"
            elif action == "discount":
                discount_error = "กรุณากรอกข้อมูลส่วนลดให้ถูกต้อง"
            elif action == "temperature":
                temp_error = "กรุณากรอกอุณหภูมิให้ถูกต้อง"

    products = [
        {"name": "สมุดโน้ต", "price": 35},
        {"name": "ปากกา", "price": 12.5},
        {"name": "กระเป๋านักเรียน", "price": 890}
    ]

    total = sum(p["price"] for p in products)

    return render_template_string(
        PAGE,
        grade_result=grade_result,
        grade_error=grade_error,
        bmi_result=bmi_result,
        bmi_error=bmi_error,
        vat_result=vat_result,
        vat_error=vat_error,
        discount_result=discount_result,
        discount_error=discount_error,
        temp_result=temp_result,
        temp_error=temp_error,
        products=products,
        total=total
    )


if __name__ == "__main__":
    app.run(debug=True)
