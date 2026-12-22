
from flask import Flask, render_template_string, request

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>TORO CALCULATOR</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Tahoma, sans-serif;
    background: #0f172a;
    color: white;
    text-align: center;
}

header {
    background: #1e3a8a;
    padding: 25px;
}

header h1 {
    color: #38bdf8;
}

.container {
    max-width: 450px;
    margin: 40px auto;
    padding: 25px;
    background: #1e293b;
    border-radius: 15px;
}

input, select {
    width: 100%;
    padding: 15px;
    margin: 10px 0;
    border: none;
    border-radius: 8px;
    font-size: 18px;
}

button {
    width: 100%;
    padding: 15px;
    margin-top: 15px;
    background: #0284c7;
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 18px;
    cursor: pointer;
}

button:hover {
    background: #0369a1;
}

.result {
    margin-top: 20px;
    padding: 20px;
    background: #064e3b;
    border-radius: 10px;
    font-size: 22px;
}

footer {
    margin-top: 50px;
    padding: 20px;
    background: #1e3a8a;
}
</style>
</head>

<body>

<header>
    <h1>TORO CALCULATOR</h1>
    <p>เว็บไซต์เครื่องคิดเลขออนไลน์</p>
</header>

<div class="container">

    <h2>เครื่องคิดเลข</h2>

    <form method="POST">

        <label>ตัวเลขที่ 1</label>
        <input type="number" step="any"
        name="num1" placeholder="กรอกตัวเลขที่ 1" required>

        <label>เลือกเครื่องหมาย</label>
        <select name="operator">
            <option value="+">บวก (+)</option>
            <option value="-">ลบ (-)</option>
            <option value="*">คูณ (×)</option>
            <option value="/">หาร (÷)</option>
        </select>

        <label>ตัวเลขที่ 2</label>
        <input type="number" step="any"
        name="num2" placeholder="กรอกตัวเลขที่ 2" required>

        <button type="submit">คำนวณ</button>

    </form>

    {% if result is not none %}
    <div class="result">
        ผลลัพธ์คือ
        <h2>{{ result }}</h2>
    </div>
    {% endif %}

    {% if error %}
    <div class="result">
        {{ error }}
    </div>
    {% endif %}

</div>

<footer>
    <p>TORO CALCULATOR © 2026</p>
    <p>Created by TORO</p>
</footer>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():

    result = None
    error = None

    if request.method == "POST":
        try:
            num1 = float(request.form["num1"])
            num2 = float(request.form["num2"])
            operator = request.form["operator"]

            if operator == "+":
                result = num1 + num2

            elif operator == "-":
                result = num1 - num2

            elif operator == "*":
                result = num1 * num2

            elif operator == "/":
                if num2 == 0:
                    error = "ไม่สามารถหารด้วยศูนย์ได้"
                else:
                    result = num1 / num2

        except ValueError:
            error = "กรุณากรอกตัวเลขให้ถูกต้อง"

    return render_template_string(
        PAGE,
        result=result,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)


