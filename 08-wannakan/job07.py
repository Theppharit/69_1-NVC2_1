from flask import Flask, render_template_string, request
from datetime import datetime

app = Flask(__name__)

# ---------- ฟังก์ชันของเรา ----------

def get_greeting():
    """ทักทายตามช่วงเวลา"""
    hour = datetime.now().hour
    if hour < 12:
        return "สวัสดีตอนเช้า"
    elif hour < 17:
        return "สวัสดีตอนบ่าย"
    else:
        return "สวัสดีตอนเย็น"


def calculate_grade(score):
    """รับคะแนน (0-100) คืนค่าเกรด"""
    if score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"


def calculate_bmi(weight, height_cm):
    """รับน้ำหนัก (กก.) และส่วนสูง (ซม.) คืนค่า BMI และการแปลผล"""
    h = height_cm / 100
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


# ฟังก์ชันที่ลงทะเบียนให้ใช้ใน template ได้
@app.context_processor
def inject_functions():
    return {"get_greeting": get_greeting}


# filter สำหรับจัดรูปแบบตัวเลขใน template
@app.template_filter("baht")
def baht(value):
    return f"{value:,.2f} บาท"


# ---------- หน้าเว็บ ----------

PAGE = """
<!doctype html>
<html lang="th">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>ฟังก์ชันกับหน้าเว็บ</title>
    <style>
      * {
      box-sizing: border-box;
      }
      
      body {
      font-family: "Sarabun", Tahoma, sans-serif;
      background: #f1f5f9;
      margin: 0;
      color: #333;
      }
      
      header {
      background: linear-gradient(135deg, #3b82f6, #8b5cf6);
      color: #fff;
      text-align: center;
      padding: 50px 20px;
      }
      
      main {
      max-width: 700px;
      margin: 0 auto;
      padding: 30px 20px;
      }
      
      .box {
      background: #fff;
      padding: 24px;
      border-radius: 12px;
      margin-bottom: 24px;
      box-shadow: 0 2px 6px rgba(0,0,0,.08);
      }
      
      h2 {
      margin-top: 0;
      color: #1e293b;
      }
      
      label {
      display: block;
      margin: 10px 0 4px;
      }
      
      input {
      width: 100%;
      padding: 10px;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      font-size: 1rem;
      }
      
      button {
      margin-top: 14px;
      padding: 10px 24px;
      background: #3b82f6;
      color: #fff; border: 0;
      border-radius: 8px;
      font-size: 1rem;
      cursor: pointer;
      }
      
      button:hover {
      background: #2563eb;
      }
      
      .result {
      margin-top: 16px;
      padding: 14px;
      background: #ecfdf5;
      border-left: 4px solid #10b981;
      border-radius: 6px;
      }
      
      .error {
      background: #fef2f2;
      border-color: #ef4444;
      }
      
      table {
      width: 100%;
      border-collapse: collapse;
      }
      
      th, td {
      padding: 8px;
      border-bottom: 1px solid #e2e8f0;
      text-align: left;
      }
      
    </style>
  </head>
  <body>
    <header>
      <!-- เรียกฟังก์ชัน Python ตรงๆ ใน template -->
      <h1>{{ get_greeting() }}!</h1>
      <p>ตัวอย่างการนำฟังก์ชันมาใช้กับหน้าเว็บ</p>
    </header>

    <main>

      <!-- 1. ฟอร์มคิดเกรด -->
      <div class="box">
        <h2>1. คิดเกรดจากคะแนน</h2>
        <form method="post">
          <input type="hidden" name="action" value="grade" />
          <label>คะแนน (0-100)</label>
          <input type="number" name="score" min="0" max="100" step="any" required />
          <button type="submit">คิดเกรด</button>
        </form>
        {% if grade_result %}
          <div class="result">คะแนน {{ grade_result.score }} ได้เกรด <b>{{ grade_result.grade }}</b></div>
        {% endif %}
        {% if grade_error %}
          <div class="result error">{{ grade_error }}</div>
        {% endif %}
      </div>

      <!-- 2. ฟอร์มคำนวณ BMI -->
      <div class="box">
        <h2>2. คำนวณ BMI</h2>
        <form method="post">
          <input type="hidden" name="action" value="bmi" />
          <label>น้ำหนัก (กก.)</label>
          <input type="number" name="weight" step="any" min="1" required />
          <label>ส่วนสูง (ซม.)</label>
          <input type="number" name="height" step="any" min="1" required />
          <button type="submit">คำนวณ</button>
        </form>
        {% if bmi_result %}
          <div class="result">BMI = <b>{{ bmi_result.bmi }}</b> ({{ bmi_result.text }})</div>
        {% endif %}
        {% if bmi_error %}
          <div class="result error">{{ bmi_error }}</div>
        {% endif %}
      </div>

      <!-- 3. แสดงรายการสินค้าด้วย filter -->
      <div class="box">
        <h2>3. รายการสินค้า (ใช้ filter จัดรูปแบบราคา)</h2>
        <table>
          <tr><th>สินค้า</th><th>ราคา</th></tr>
          {% for p in products %}
          <tr>
            <td>{{ p.name }}</td>
            <td>{{ p.price | baht }}</td>
          </tr>
          {% endfor %}
        </table>
        <div class="result">ราคารวมทั้งหมด: <b>{{ total | baht }}</b></div>
      </div>

    </main>
  </body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    grade_result = grade_error = None
    bmi_result = bmi_error = None

    if request.method == "POST":
        action = request.form.get("action")

        if action == "grade":
            try:
                score = float(request.form["score"])
                if 0 <= score <= 100:
                    grade_result = {"score": score, "grade": calculate_grade(score)}
                else:
                    grade_error = "กรุณากรอกคะแนนระหว่าง 0-100"
            except ValueError:
                grade_error = "กรุณากรอกตัวเลขเท่านั้น"

        elif action == "bmi":
            try:
                weight = float(request.form["weight"])
                height = float(request.form["height"])
                bmi, text = calculate_bmi(weight, height)
                bmi_result = {"bmi": bmi, "text": text}
            except (ValueError, ZeroDivisionError):
                bmi_error = "กรุณากรอกตัวเลขที่ถูกต้อง"

    products = [
        {"name": "สมุดโน้ต", "price": 35},
        {"name": "ปากกา", "price": 12.5},
        {"name": "กระเป๋านักเรียน", "price": 890},
    ]
    total = sum(p["price"] for p in products)

    return render_template_string(
        PAGE,
        grade_result=grade_result, grade_error=grade_error,
        bmi_result=bmi_result, bmi_error=bmi_error,
        products=products, total=total,
    )


if __name__ == "__main__":
    app.run(debug=True)