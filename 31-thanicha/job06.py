from flask import Flask, render_template_string, request

app = Flask(__name__)

# ตัวแปรข้อมูลธุรกิจเพื่อสิ่งแวดล้อม
brand_name = "EcoPoint (อีโคพอยท์)"
slogan = "เปลี่ยนขยะให้เป็นแต้ม สร้างโลกสีเขียวไปด้วยกัน"
total_waste = 15420
co2_saved = 32800

recycle_items = [
    {"name": "ขวดพลาสติกใส (PET)", "points": 15, "unit": "กก."},
    {"name": "กระป๋องอลูมิเนียม", "points": 40, "unit": "กก."},
    {"name": "กระดาษลัง / กล่องพัสดุ", "points": 5, "unit": "กก."},
    {"name": "ขวดแก้ว", "points": 3, "unit": "กก."},
]

rewards = [
    {"name": "ส่วนลดค่ากาแฟร้านรักษ์โลก 20 บาท", "points": 50},
    {"name": "ถุงผ้าแคนวาส EcoPoint", "points": 150},
    {"name": "โอนเงินเข้าบัญชี 50 บาท", "points": 250},
]

HTML_PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ brand }}</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, sans-serif; margin: 0; background-color: #f4f7f5; color: #1f2937; }
        header { background-color: #1b4332; color: #ffffff; padding: 48px 20px; text-align: center; }
        header h1 { margin: 0 0 10px 0; font-size: 2.2rem; }
        header p { margin: 0; color: #d8f3dc; }
        .container { max-width: 860px; margin: 30px auto; padding: 0 16px; }
        .stats { display: flex; gap: 16px; flex-wrap: wrap; margin-bottom: 28px; }
        .box { flex: 1; min-width: 220px; background: #ffffff; padding: 20px; border-radius: 10px; border-left: 5px solid #2d6a4f; box-shadow: 0 2px 6px rgba(0,0,0,0.06); }
        .box h2 { margin: 0 0 6px 0; color: #2d6a4f; }
        .calc-box { background: #ffffff; padding: 20px; border-radius: 10px; box-shadow: 0 2px 6px rgba(0,0,0,0.06); margin-bottom: 28px; }
        .calc-form { display: flex; gap: 12px; flex-wrap: wrap; align-items: center; margin-top: 12px; }
        select, input[type="number"] { padding: 10px 12px; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 1rem; }
        button { padding: 10px 18px; background-color: #2d6a4f; color: #ffffff; border: none; border-radius: 6px; font-weight: bold; cursor: pointer; }
        button:hover { background-color: #1b4332; }
        .result-box { margin-top: 14px; padding: 12px 16px; background-color: #ecfdf5; border-left: 4px solid #059669; border-radius: 6px; font-weight: bold; color: #065f46; }
        table { width: 100%; border-collapse: collapse; background: #ffffff; border-radius: 10px; overflow: hidden; box-shadow: 0 2px 6px rgba(0,0,0,0.06); margin-bottom: 28px; }
        th, td { padding: 12px 16px; text-align: left; border-bottom: 1px solid #e5e7eb; }
        th { background-color: #d8f3dc; color: #1b4332; }
        .reward-item { background: #ffffff; padding: 14px 16px; border-radius: 8px; margin-bottom: 10px; display: flex; justify-content: space-between; box-shadow: 0 2px 5px rgba(0,0,0,0.05); }
        .pts { font-weight: bold; color: #b45309; }
    </style>
</head>
<body>
    <header>
        <h1>{{ brand }}</h1>
        <p>{{ slogan }}</p>
    </header>
    <div class="container">
        <div class="stats">
            <div class="box">
                <h2>{{ waste }} กก.</h2>
                <p>ปริมาณขยะรีไซเคิลสะสม</p>
            </div>
            <div class="box">
                <h2>{{ co2 }} กก.</h2>
                <p>คาร์บอนที่ช่วยลดได้</p>
            </div>
        </div>

        <div class="calc-box">
            <h2>คำนวณแต้มจากน้ำหนักขยะ</h2>
            <form method="POST" class="calc-form">
                <select name="item_name">
                    {% for item in items %}
                    <option value="{{ item.name }}" {% if calc_result and calc_result.item_name == item.name %}selected{% endif %}>
                        {{ item.name }} ({{ item.points }} แต้ม/{{ item.unit }})
                    </option>
                    {% endfor %}
                </select>
                <input type="number" name="weight" step="0.1" min="0.1" placeholder="น้ำหนัก (กก.)" value="{{ calc_result.weight if calc_result else '' }}" required>
                <button type="submit">คำนวณแต้ม</button>
            </form>
            {% if calc_result %}
            <div class="result-box">
                {{ calc_result.item_name }} น้ำหนัก {{ calc_result.weight }} กก. ได้รับ {{ calc_result.earned_points }} แต้ม
            </div>
            {% endif %}
        </div>

        <h2>อัตราการแลกขยะเป็นแต้ม</h2>
        <table>
            <thead>
                <tr><th>ประเภทขยะ</th><th>แต้มที่ได้</th></tr>
            </thead>
            <tbody>
                {% for item in items %}
                <tr><td>{{ item.name }}</td><td>{{ item.points }} แต้ม / {{ item.unit }}</td></tr>
                {% endfor %}
            </tbody>
        </table>

        <h2>ของรางวัลแลกแต้ม</h2>
        {% for r in rewards %}
        <div class="reward-item">
            <span>{{ r.name }}</span>
            <span class="pts">{{ r.points }} แต้ม</span>
        </div>
        {% endfor %}
    </div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
  calc_result = None
  if request.method == "POST":
    selected_name = request.form.get("item_name")
    try:
      weight = float(request.form.get("weight", 0))
    except ValueError:
      weight = 0.0

    rate_map = {item["name"]: item["points"] for item in recycle_items}
    points_per_unit = rate_map.get(selected_name, 0)
    earned = round(weight * points_per_unit, 2)

    calc_result = {
        "item_name": selected_name,
        "weight": weight,
        "earned_points": earned,
    }

  return render_template_string(
      HTML_PAGE,
      brand=brand_name,
      slogan=slogan,
      waste=total_waste,
      co2=co2_saved,
      items=recycle_items,
      rewards=rewards,
      calc_result=calc_result,
  )


if __name__ == "__main__":
  app.run(host="0.0.0.0", port=8080)