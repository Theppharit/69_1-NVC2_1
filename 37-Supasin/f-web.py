# บังกัสเซีะ 68219100037

from flask import Flask, render_template_string, request
from datetime import datetime
app = Flask(__name__)

student_name = "ศุภสิน รื่นนุสาร"



def get_greeting():
    hour = datetime.now().hour
    if hour < 12:
        return "สวัสดีตอนเช้า"
    elif hour < 17:
        return "สวัสดีตอนบ่าย"
    else:
        return "สวัสดีตอนเย็น"


tips = [
    "เดินเร็ววันละ 30 นาที 5 วันต่อสัปดาห์ ก็ออกกำลังกายครบ 150 นาทีแล้ว",
    "กินน้ำตาลไม่เกินวันละ 6 ช้อนชา",
    "กินผักและผลไม้ให้ได้อย่างน้อยวันละ 400 กรัม",
    "ผู้ใหญ่ควรนอนอย่างน้อยคืนละ 7 ชั่วโมง",
    "BMI แยกกล้ามเนื้อกับไขมันไม่ได้ คนเล่นกล้ามจึงอาจได้ค่าสูง",
]

def get_tip():
    day = datetime.now().day        
    return tips[day % len(tips)]    


@app.context_processor
def inject_functions():
    return {"get_greeting": get_greeting, "get_tip": get_tip}


# ---------- [AI] ข้อ 1 : คิดเกรด ----------
def calculate_grade(score):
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



def calculate_bmi(*num):
  
    height = num[1] / 100           # แปลง ซม. เป็นเมตร
    bmi = num[0] / (height ** 2)
    if bmi < 18.5:
        text = "น้ำหนักน้อย"
        color = "#cfe5fa"           # ฟ้า
    elif bmi < 23:
        text = "สมส่วน"
        color = "#c9efd3"           # เขียว
    elif bmi < 25:
        text = "น้ำหนักเกิน"
        color = "#ffe9a8"           # เหลือง
    else:
        text = "อ้วน"
        color = "#fbc4bf"           # แดง
    return {"bmi": round(bmi, 2), "text": text, "color": color}



@app.template_filter("baht")
def baht(value):
    return f"{value:,.2f} บาท"


product_list = [
    {"name": "เครื่องชั่งน้ำหนักดิจิทัล", "price": 590},
    {"name": "สายวัดรอบเอว", "price": 59},
    {"name": "เชือกกระโดด", "price": 149.5},
    {"name": "เสื่อโยคะ", "price": 390},
    {"name": "ดัมเบล 2 กก. (1 คู่)", "price": 350},
]



PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BMI คนอ้วน</title>
    <style>
        * { box-sizing: border-box; }
        body {
            margin: 0;
            font-family: Tahoma, sans-serif;
            background: #f3f5f8;
            color: #26323f;
        }
        header {
            background: #16324f;
            color: white;
            text-align: center;
            padding: 44px 20px 36px;
        }
        header h1 { margin: 0; font-size: 44px; }
        .slogan { margin: 10px 0 0; font-size: 20px; }
        .tip { margin: 16px 0 0; color: #c9d8e6; }
        main { max-width: 720px; margin: auto; padding: 28px 20px 10px; }
        .box {
            background: white;
            padding: 24px;
            margin-bottom: 20px;
            border: 1px solid #d9e0e7;
            border-radius: 8px;
        }
        h2 { margin-top: 0; font-size: 22px; color: #16324f; }
        label { display: block; margin: 12px 0 5px; }
        input {
            width: 100%;
            padding: 11px;
            background: white;
            color: #26323f;
            border: 1px solid #8a99a8;
            border-radius: 6px;
            font-size: 16px;
        }
        button {
            margin-top: 16px;
            padding: 11px 26px;
            background: #1f5f99;
            color: white;
            border: 0;
            border-radius: 6px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
        }
        button:hover { background: #174a78; }
        .result {
            margin-top: 18px;
            padding: 14px 16px;
            background: #e8eff6;
            border-radius: 6px;
        }
        .result b { color: #16324f; font-size: 22px; }
        .error { background: #fde4e4; color: #a01c1c; }
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 10px 0; border-bottom: 1px solid #d9e0e7; text-align: left; }
        .price { text-align: right; }
        footer { text-align: center; padding: 10px 20px 30px; color: #566473; }
    </style>
</head>
<body>
    <header>
        <h1>BMI คนอ้วน</h1>
        <p class="slogan">รู้น้ำหนัก รู้ส่วนสูง รู้ทันสุขภาพตัวเอง</p>
        <p class="tip">{{ get_greeting() }} | เคล็ดลับวันนี้: {{ get_tip() }}</p>
    </header>

    <main>
        <!-- 1. ฟอร์มคิดเกรด -->
        <div class="box" id="grade">
            <h2>1. คิดเกรดจากคะแนน</h2>
            <form method="post" action="/#grade">
                <input type="hidden" name="action" value="grade">
                <label for="score">คะแนน (0-100)</label>
                <input type="number" id="score" name="score" min="0" max="100" step="any" required>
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
        <div class="box" id="bmi">
            <h2>2. คำนวณ BMI</h2>
            <form method="post" action="/#bmi">
                <input type="hidden" name="action" value="bmi">
                <label for="weight">น้ำหนัก (กก.)</label>
                <input type="number" id="weight" name="weight" min="1" step="any" required>
                <label for="height">ส่วนสูง (ซม.)</label>
                <input type="number" id="height" name="height" min="1" step="any" required>
                <button type="submit">คำนวณ</button>
            </form>
            {% if bmi_result %}
            <div class="result" style="background: {{ bmi_result.color }}">BMI = <b>{{ bmi_result.bmi }}</b> ({{ bmi_result.text }})</div>
            {% endif %}
            {% if bmi_error %}
            <div class="result error">{{ bmi_error }}</div>
            {% endif %}
        </div>

        <!-- 3. รายการสินค้า -->
        <div class="box">
            <h2>3. รายการสินค้า (ใช้ filter จัดรูปแบบราคา)</h2>
            <table>
                <tr><th>สินค้า</th><th class="price">ราคา</th></tr>
                {% for item in product_list %}
                <tr>
                    <td>{{ item.name }}</td>
                    <td class="price">{{ item.price|baht }}</td>
                </tr>
                {% endfor %}
            </table>
            <div class="result">ราคารวมทั้งหมด: <b>{{ total|baht }}</b></div>
        </div>
    </main>

    <footer>จัดทำโดย นาย {{ student_name }} 68219100037</footer>
</body>
</html>
"""



@app.route("/", methods=["GET", "POST"])
def index():
    grade_result = None
    grade_error = None
    bmi_result = None
    bmi_error = None

    if request.method == "POST":
        action = request.form.get("action")     # ดูว่ากดฟอร์มไหน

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
                if weight >= 1 and height >= 1:
                    bmi_result = calculate_bmi(weight, height)
                else:
                    bmi_error = "น้ำหนักและส่วนสูงต้องไม่น้อยกว่า 1"
            except ValueError:
                bmi_error = "กรุณากรอกตัวเลขเท่านั้น"

  
    total = 0
    for item in product_list:
        total = total + item["price"]

    return render_template_string(PAGE,
                                  grade_result=grade_result,
                                  grade_error=grade_error,
                                  bmi_result=bmi_result,
                                  bmi_error=bmi_error,
                                  product_list=product_list,
                                  total=total,
                                  student_name=student_name)

if __name__ == "__main__":
  
    app.run(debug=True, port=5001)