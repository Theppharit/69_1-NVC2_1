from flask import Flask, render_template, render_template_string, request

app = Flask(__name__)

# ข้อมูลหลักของธุรกิจปลูกต้นไม้และชดเชยคาร์บอนสำหรับองค์กรขนาดเล็ก (SME)
BRAND_INFO = {
    "student_id": "024",
    "student_name": "สรัลพร",
    "brand_name": "GreenStep SME",
    "slogan": "ปลูกต้นไม้จริง ชดเชยคาร์บอนน่ารักๆ สบายใจ สำหรับธุรกิจขนาดเล็ก",
    "co2_per_tree_kg": 15.0,  # ต้นไม้ 1 ต้น ดูดซับ CO2 ได้เฉลี่ย 15 kg / ปี
    "price_per_tree": 120,    # ราคาเริ่มต้นต่อต้น (บาท)
}

PACKAGES = [
    {
        "id": "PKG01",
        "name": "แพ็กเกจต้นกล้าจิ๋ว (Starter)",
        "trees": 30,
        "price": 3500,
        "area": "ป่าชุมชนบ้านเขายายเที่ยง",
        "tree_type": "พะยูง, ยางนา",
        "note": "เหมาะกับคาเฟ่น่ารักๆ หรือออฟฟิศขนาดเล็ก",
        "badge": "🌱 ยอดนิยม",
    },
    {
        "id": "PKG02",
        "name": "แพ็กเกจร่มเงาละมุน (Growth)",
        "trees": 100,
        "price": 11000,
        "area": "พื้นที่ฟื้นฟูต้นน้ำ จ.น่าน",
        "tree_type": "สัก, มะค่าโมง, ประดู่",
        "note": "เหมาะกับ SME ที่อยากทำ CSR รายไตรมาส",
        "badge": "🌿 คุ้มค่า",
    },
    {
        "id": "PKG03",
        "name": "แพ็กเกจป่ารักษ์โลก (Eco Partner)",
        "trees": 250,
        "price": 26000,
        "area": "เขตสีเขียวชุมชน จ.เชียงใหม่",
        "tree_type": "ยางนา, ตะเคียนทอง",
        "note": "เหมาะกับธุรกิจที่ต้องการชดเชยคาร์บอนต่อเนื่อง",
        "badge": "🌳 สายรักษ์โลก",
    },
]

RECENT_COMPANIES = [
    {
        "company": "คาเฟ่ต้นไม้หัวทะเล",
        "trees": 45,
        "co2_kg": 675.0,
        "status": "ปลูกเสร็จแล้ว 🌿",
    },
    {
        "company": "สตูดิโอออกแบบโคราช",
        "trees": 80,
        "co2_kg": 1200.0,
        "status": "กำลังเตรียมกล้าไม้ 🌱",
    },
]

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ brand.brand_name }} - {{ brand.student_id }} {{ brand.student_name }}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Mali:wght@400;600;700&family=Sarabun:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: "Mali", "Sarabun", Arial, sans-serif;
            background: linear-gradient(180deg, #e7f6ea 0%, #f6fbf7 50%, #e4f3e8 100%);
            color: #1f3627;
            line-height: 1.65;
            min-height: 100vh;
            position: relative;
            overflow-x: hidden;
        }

        body::before {
            content: "";
            position: fixed;
            top: -90px;
            right: -90px;
            width: 280px;
            height: 280px;
            background: radial-gradient(circle, rgba(129, 199, 132, 0.35), transparent 70%);
            border-radius: 50%;
            z-index: -1;
        }

        body::after {
            content: "";
            position: fixed;
            bottom: -100px;
            left: -100px;
            width: 320px;
            height: 320px;
            background: radial-gradient(circle, rgba(165, 214, 167, 0.35), transparent 70%);
            border-radius: 50%;
            z-index: -1;
        }

        .navbar {
            background: linear-gradient(90deg, #2d7a4a 0%, #48a169 100%);
            color: #ffffff;
            padding: 15px 24px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 10px;
            box-shadow: 0 4px 14px rgba(45, 122, 74, 0.16);
            border-bottom: 3px solid #b7e4c7;
        }

        .navbar .brand-title {
            font-size: 1.3rem;
            font-weight: 700;
        }

        .navbar .student-tag {
            font-size: 0.9rem;
            background-color: rgba(255, 255, 255, 0.22);
            border: 1px solid rgba(255, 255, 255, 0.45);
            padding: 5px 14px;
            border-radius: 999px;
        }

        .container {
            max-width: 1000px;
            margin: 28px auto;
            padding: 0 16px;
        }

        .hero {
            background: #ffffff;
            border: 2px solid #c8e6c9;
            border-radius: 24px;
            padding: 26px;
            margin-bottom: 28px;
            box-shadow: 0 8px 20px rgba(72, 161, 105, 0.08);
        }

        .pill-nature {
            display: inline-block;
            background-color: #e8f5e9;
            color: #2d7a4a;
            font-size: 0.85rem;
            font-weight: 600;
            padding: 4px 14px;
            border-radius: 999px;
            margin-bottom: 10px;
            border: 1px solid #b7e4c7;
        }

        .hero h1 {
            color: #22613a;
            font-size: 1.8rem;
            margin-bottom: 8px;
        }

        .hero-meta {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 14px;
        }

        .meta-chip {
            background-color: #f2faf4;
            border: 1px dashed #95d5b2;
            color: #2d6a4f;
            padding: 6px 14px;
            border-radius: 14px;
            font-size: 0.9rem;
        }

        .section-title {
            font-size: 1.25rem;
            color: #22613a;
            margin-bottom: 14px;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(275px, 1fr));
            gap: 18px;
            margin-bottom: 28px;
        }

        .card {
            background: #ffffff;
            border-radius: 22px;
            padding: 20px;
            box-shadow: 0 6px 16px rgba(72, 161, 105, 0.08);
            border: 2px solid #d8f3dc;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        .card:hover {
            transform: translateY(-4px);
            box-shadow: 0 10px 22px rgba(72, 161, 105, 0.14);
        }

        .badge {
            display: inline-block;
            background-color: #d8f3dc;
            color: #1b4332;
            font-size: 0.8rem;
            font-weight: 700;
            padding: 4px 12px;
            border-radius: 999px;
            margin-bottom: 10px;
        }

        .card h3 {
            color: #22613a;
            margin-bottom: 8px;
            font-size: 1.12rem;
        }

        .price {
            font-size: 1.25rem;
            font-weight: 700;
            color: #2d7a4a;
            margin-top: 12px;
            padding-top: 10px;
            border-top: 1px dashed #c8e6c9;
        }

        .calc-box {
            background: #ffffff;
            padding: 24px;
            border-radius: 24px;
            box-shadow: 0 6px 16px rgba(72, 161, 105, 0.08);
            border: 2px solid #c8e6c9;
            margin-bottom: 28px;
        }

        .form-row {
            display: flex;
            flex-wrap: wrap;
            gap: 12px;
            margin-top: 14px;
        }

        input[type="text"],
        input[type="number"] {
            flex: 1;
            min-width: 200px;
            padding: 11px 14px;
            border: 2px solid #b7e4c7;
            border-radius: 14px;
            font-size: 0.98rem;
            font-family: inherit;
            background-color: #f9fdf9;
        }

        input[type="text"]:focus,
        input[type="number"]:focus {
            outline: none;
            border-color: #40916c;
            background-color: #ffffff;
        }

        button {
            background: linear-gradient(135deg, #48a169 0%, #2d7a4a 100%);
            color: #ffffff;
            border: none;
            padding: 11px 22px;
            border-radius: 14px;
            font-size: 0.98rem;
            font-weight: 700;
            font-family: inherit;
            cursor: pointer;
            box-shadow: 0 4px 10px rgba(45, 122, 74, 0.2);
        }

        button:hover {
            filter: brightness(1.06);
        }

        .result-box {
            margin-top: 18px;
            background-color: #eaf7ee;
            border: 2px solid #95d5b2;
            padding: 16px;
            border-radius: 18px;
        }

        .table-wrap {
            background: #ffffff;
            border-radius: 22px;
            overflow: hidden;
            box-shadow: 0 6px 16px rgba(72, 161, 105, 0.08);
            border: 2px solid #d8f3dc;
            margin-bottom: 28px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
        }

        th, td {
            padding: 13px 16px;
            text-align: left;
            border-bottom: 1px solid #e6f4ea;
        }

        th {
            background-color: #48a169;
            color: #ffffff;
            font-weight: 700;
        }

        tr:last-child td {
            border-bottom: none;
        }

        .footer {
            text-align: center;
            padding: 20px;
            color: #3b6e4c;
            font-size: 0.9rem;
        }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="brand-title">🌱 {{ brand.brand_name }}</div>
        <div class="student-tag">ผู้จัดทำ: {{ brand.student_id }} {{ brand.student_name }}</div>
    </nav>

    <main class="container">
        <section class="hero">
            <span class="pill-nature">🍃 Eco-Business for Small Business</span>
            <h1>{{ brand.brand_name }}</h1>
            <p>{{ brand.slogan }}</p>
            <div class="hero-meta">
                <span class="meta-chip">🌳 อัตราดูดซับคาร์บอน: <strong>{{ brand.co2_per_tree_kg }} kgCO2 / ต้น / ปี</strong></span>
                <span class="meta-chip">💚 ราคาเริ่มต้น: <strong>{{ brand.price_per_tree }} บาท / ต้น</strong></span>
            </div>
        </section>

        <h2 class="section-title">🌿 แพ็กเกจปลูกต้นไม้สำหรับองค์กรขนาดเล็ก (SME)</h2>
        <div class="grid">
            {% for pkg in packages %}
            <div class="card">
                <span class="badge">{{ pkg.badge }}</span>
                <h3>{{ pkg.name }}</h3>
                <p><strong>จำนวนต้นไม้:</strong> {{ pkg.trees }} ต้น</p>
                <p><strong>พื้นที่ปลูก:</strong> {{ pkg.area }}</p>
                <p><strong>พันธุ์ไม้:</strong> {{ pkg.tree_type }}</p>
                <p style="font-size: 0.88rem; color: #4d7259; margin-top: 6px;">{{ pkg.note }}</p>
                <div class="price">{{ "{:,}".format(pkg.price) }} บาท</div>
            </div>
            {% endfor %}
        </div>

        <section class="calc-box">
            <h2 class="section-title" style="margin-bottom: 4px;">🧮 คำนวณจำนวนต้นไม้ชดเชยคาร์บอนเบื้องต้น</h2>
            <p style="font-size: 0.92rem; color: #4d7259;">กรอกชื่อกิจการและค่าไฟฟ้าเฉลี่ยต่อเดือน (kWh) เพื่อให้ระบบช่วยคำนวณ</p>

            <form method="POST" class="form-row">
                <input type="text" name="company_name" placeholder="ชื่อองค์กร / ร้านค้า SME">
                <input type="number" step="any" name="monthly_kwh" placeholder="ค่าไฟต่อเดือน (หน่วย kWh)" required>
                <button type="submit">คำนวณเลย 🌿</button>
            </form>

            {% if calc_result %}
            <div class="result-box">
                <p><strong>องค์กร:</strong> {{ calc_result.company_name }}</p>
                <p><strong>ปริมาณ CO2 โดยประมาณต่อปี:</strong> {{ calc_result.yearly_co2_kg }} kgCO2</p>
                <p><strong>จำนวนต้นไม้ที่แนะนำให้ปลูก:</strong> {{ calc_result.needed_trees }} ต้น</p>
                <p><strong>งบประมาณชดเชยโดยประมาณ:</strong> {{ "{:,}".format(calc_result.estimated_cost) }} บาท</p>
            </div>
            {% endif %}
        </section>

        <h2 class="section-title">🌼 ตัวอย่างองค์กรที่ร่วมสร้างสีเขียว</h2>
        <div class="table-wrap">
            <table>
                <thead>
                    <tr>
                        <th>ชื่อองค์กร</th>
                        <th>จำนวนต้นไม้ (ต้น)</th>
                        <th>คาร์บอนที่ชดเชย (kgCO2/ปี)</th>
                        <th>สถานะ</th>
                    </tr>
                </thead>
                <tbody>
                    {% for item in companies %}
                    <tr>
                        <td>{{ item.company }}</td>
                        <td>{{ item.trees }}</td>
                        <td>{{ item.co2_kg }}</td>
                        <td>{{ item.status }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </main>

    <footer class="footer">
        🌿 พัฒนาด้วย HTML, CSS และ Python Flask | โดย {{ brand.student_id }} {{ brand.student_name }} 🌿
    </footer>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    calc_result = None

    if request.method == "POST":
        company_name = request.form.get("company_name", "").strip()
        try:
            monthly_kwh = float(request.form.get("monthly_kwh", 0))
        except ValueError:
            monthly_kwh = 0.0

        if monthly_kwh > 0:
            yearly_co2_kg = round(monthly_kwh * 0.5 * 12, 2)
            needed_trees = int(-(-yearly_co2_kg // BRAND_INFO["co2_per_tree_kg"]))
            estimated_cost = needed_trees * BRAND_INFO["price_per_tree"]

            calc_result = {
                "company_name": company_name if company_name else "องค์กรของคุณ",
                "monthly_kwh": monthly_kwh,
                "yearly_co2_kg": yearly_co2_kg,
                "needed_trees": needed_trees,
                "estimated_cost": estimated_cost,
            }

    return render_template_string(
        HTML_TEMPLATE,
        brand=BRAND_INFO,
        packages=PACKAGES,
        companies=RECENT_COMPANIES,
        calc_result=calc_result,
    )


if __name__ == "__main__":
    app.run(debug=True)