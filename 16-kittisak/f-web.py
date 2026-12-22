import math
from datetime import datetime, timedelta, timezone

from flask import Flask, render_template_string, request

app = Flask(__name__)

# ---------- ฟังก์ชันของเรา ----------

def get_greeting():
    """ทักทายตามช่วงเวลาของประเทศไทย"""
    hour = datetime.now(timezone(timedelta(hours=7))).hour
    if hour < 12:
        return "สวัสดีตอนเช้า"
    if hour < 17:
        return "สวัสดีตอนบ่าย"
    return "สวัสดีตอนเย็น"


def calculate_grade(score):
    """รับคะแนน (0-100) คืนค่าเกรด"""
    for minimum, grade in [(80, "A"), (70, "B"), (60, "C"), (50, "D")]:
        if score >= minimum:
            return grade
    return "F"


def calculate_bmi(weight, height_cm):
    """รับน้ำหนัก (กก.) และส่วนสูง (ซม.) คืนค่า BMI และการแปลผล"""
    bmi = weight / (height_cm / 100) ** 2
    if bmi < 18.5:
        text = "น้ำหนักน้อย"
    elif bmi < 23:
        text = "สมส่วน"
    elif bmi < 25:
        text = "น้ำหนักเกิน"
    else:
        text = "อ้วน"
    return round(bmi, 2), text


def read_number(name):
    """อ่านตัวเลขจากฟอร์ม ไม่รับค่า nan หรือ inf"""
    value = float(request.form[name])
    if not math.isfinite(value):
        raise ValueError
    return value


@app.context_processor
def inject_functions():
    return {"get_greeting": get_greeting}


@app.template_filter("baht")
def baht(value):
    return f"{value:,.2f} บาท"


PRODUCTS = [
    {"name": "สมุดโน้ต", "price": 35},
    {"name": "ปากกา", "price": 12.5},
    {"name": "กระเป๋านักเรียน", "price": 890},
]

# ---------- หน้าเว็บ ----------

PAGE = """
<!doctype html>
<html lang="th">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>สมุดจดฟังก์ชัน</title>
  <link href="https://fonts.googleapis.com/css2?family=Mali:wght@500;700&family=Sarabun:wght@400;600&display=swap" rel="stylesheet">
  <style>
    :root { --ink: #1f2a5a; --red: #d9534f; --paper: #fffdf6; --mark: #ffe66d; }
    * { box-sizing: border-box; }
    body {
      margin: 0; padding: 32px 14px; color: var(--ink);
      font-family: "Sarabun", Tahoma, sans-serif; background: #2f4a3c;
    }
    .notebook {
      max-width: 700px; margin: 0 auto; padding: 32px 28px 24px 64px;
      border-radius: 6px 18px 18px 6px; box-shadow: 0 12px 32px rgba(0,0,0,.35);
      background:
        linear-gradient(90deg, transparent 44px, var(--red) 44px 46px, transparent 46px),
        repeating-linear-gradient(transparent 0 31px, #cfe0f3 31px 32px),
        var(--paper);
      line-height: 32px;
    }
    h1, h2 { font-family: "Mali", "Sarabun", cursive; }
    h1 { margin: 0; font-size: 2rem; line-height: 48px; }
    h2 { margin: 32px 0 8px; font-size: 1.3rem; }
    h2 span { background: linear-gradient(transparent 55%, var(--mark) 55%); padding: 0 6px; }
    p { margin: 0; }
    label { display: block; }
    input {
      width: 100%; padding: 6px 4px; font: inherit; color: var(--ink);
      border: 0; border-bottom: 2px dashed var(--ink); background: transparent;
    }
    input:focus { outline: none; background: #fff6bf; }
    button {
      margin-top: 16px; padding: 6px 26px; cursor: pointer;
      font: 700 1rem "Mali", "Sarabun", cursive; color: var(--ink);
      background: var(--mark); border: 2px solid var(--ink); border-radius: 30px;
      box-shadow: 3px 3px 0 var(--ink);
    }
    button:active { transform: translate(3px, 3px); box-shadow: none; }
    .result, .error {
      display: inline-block; margin-top: 18px; padding: 4px 18px;
      font-family: "Mali", "Sarabun", cursive; color: var(--red);
      border: 3px solid var(--red); border-radius: 12px; transform: rotate(-1.5deg);
    }
    .result b { font-size: 1.5rem; }
    .error { border-style: dashed; }
    table { width: 100%; border-collapse: collapse; }
    th, td { text-align: left; padding: 0; }
    th:last-child, td:last-child { text-align: right; }
    th { border-bottom: 2px solid var(--ink); }
  </style>
</head>
<body>
  <main class="notebook">
    <h1>{{ get_greeting() }}! ✏️</h1>
    <p>สมุดจดเรื่องการใช้ฟังก์ชันกับหน้าเว็บ</p>

    <section>
      <h2><span>1. คิดเกรดจากคะแนน</span></h2>
      <form method="post">
        <input type="hidden" name="action" value="grade">
        <label for="score">คะแนน (0-100)</label>
        <input id="score" type="number" name="score" min="0" max="100" step="any"
               value="{{ request.form.get('score', '') }}" required>
        <button type="submit">ตรวจเลย</button>
      </form>
      {% if grade_result %}
        <div class="result">คะแนน {{ '%g' % grade_result.score }} ได้เกรด <b>{{ grade_result.grade }}</b></div>
      {% endif %}
      {% if grade_error %}<div class="error">{{ grade_error }}</div>{% endif %}
    </section>

    <section>
      <h2><span>2. คำนวณ BMI</span></h2>
      <form method="post">
        <input type="hidden" name="action" value="bmi">
        <label for="weight">น้ำหนัก (กก.)</label>
        <input id="weight" type="number" name="weight" min="1" step="any"
               value="{{ request.form.get('weight', '') }}" required>
        <label for="height">ส่วนสูง (ซม.)</label>
        <input id="height" type="number" name="height" min="1" step="any"
               value="{{ request.form.get('height', '') }}" required>
        <button type="submit">คำนวณ</button>
      </form>
      {% if bmi_result %}
        <div class="result">BMI = <b>{{ bmi_result.bmi }}</b> ({{ bmi_result.text }})</div>
      {% endif %}
      {% if bmi_error %}<div class="error">{{ bmi_error }}</div>{% endif %}
    </section>

    <section>
      <h2><span>3. รายการเครื่องเขียน</span></h2>
      <table>
        <tr><th>สินค้า</th><th>ราคา</th></tr>
        {% for p in products %}
          <tr><td>{{ p.name }}</td><td>{{ p.price | baht }}</td></tr>
        {% endfor %}
      </table>
      <div class="result">รวมทั้งหมด <b>{{ total | baht }}</b></div>
    </section>
  </main>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    grade_result = grade_error = None
    bmi_result = bmi_error = None
    action = request.form.get("action")

    if action == "grade":
        try:
            score = read_number("score")
            if 0 <= score <= 100:
                grade_result = {"score": score, "grade": calculate_grade(score)}
            else:
                grade_error = "กรุณากรอกคะแนนระหว่าง 0-100"
        except ValueError:
            grade_error = "กรุณากรอกตัวเลขเท่านั้น"

    elif action == "bmi":
        try:
            weight = read_number("weight")
            height = read_number("height")
            if weight <= 0 or height <= 0:
                raise ValueError
            bmi, text = calculate_bmi(weight, height)
            bmi_result = {"bmi": bmi, "text": text}
        except (ValueError, ZeroDivisionError, OverflowError):
            bmi_error = "กรุณากรอกตัวเลขที่ถูกต้อง"

    return render_template_string(
        PAGE,
        grade_result=grade_result, grade_error=grade_error,
        bmi_result=bmi_result, bmi_error=bmi_error,
        products=PRODUCTS, total=sum(p["price"] for p in PRODUCTS),
    )


if __name__ == "__main__":
    app.run(debug=True)  # ปิด debug ก่อนนำขึ้นใช้งานจริง
