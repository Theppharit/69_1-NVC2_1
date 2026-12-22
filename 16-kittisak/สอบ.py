# ==============================================================================
# ข้อสอบกลางภาค: วิชาการเขียนโปรแกรมภาษาคอมพิวเตอร์ (ระดับชั้น ปวช.2)
# สาขาวิชา: เทคโนโลยีธุรกิจดิจิทัล
# หัวข้อ: เว็บไซต์ธุรกิจเพื่อสิ่งแวดล้อม - ReWear Studio (บริการเช่า/แลกเปลี่ยนเสื้อผ้ามือสอง)
# เทคโนโลยีที่ใช้: Python (Flask Framework) + HTML5 + CSS3
# ==============================================================================

from flask import Flask, render_template_string, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = 'rewear_midterm_exam_2026'

# ==============================================================================
# ส่วนที่ 1: ภาษา PYTHON (ตัวแปรเก็บข้อมูลธุรกิจ และระบบประมวลผล Flask)
# ==============================================================================

# 1.1 ตัวแปร Dictionary เก็บข้อมูลทั่วไปของธุรกิจ (ส่งไปแสดงผลบนหน้าเว็บ)
BUSINESS_INFO = {
    "brand_name": "ReWear Studio",
    "tagline": "เช่าและแลกเปลี่ยนแฟชั่นมือสอง เพื่อโลกที่ยั่งยืน",
    "co2_total_saved": "12,450",
    "clothes_reused": "3,820",
    "water_saved_per_item": "2,700",
    "founder_info": "จัดทำโดย นาย กิตติศักดิ์ จีนกลาง 68219100016 ช2 ทด1"
}

# 1.2 ตัวแปร List เก็บรายการสินค้าเสื้อผ้ามือสอง (Mock Database)
CLOTHES_INVENTORY = [
    {
        "id": 1,
        "name": "เสื้อเบลเซอร์ลินินสีเอิร์ธโทน",
        "category": "formal",
        "category_th": "ชุดทำงาน/ออกงาน",
        "price": 150,
        "retail_price": 1290,
        "size": "M / L",
        "co2_saved": 4.5,
        "image": "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": 2,
        "name": "มินิเดรสลายดอกไม้วินเทจ",
        "category": "casual",
        "category_th": "ชุดลำลอง/คาเฟ่",
        "price": 120,
        "retail_price": 890,
        "size": "S / M",
        "co2_saved": 3.8,
        "image": "https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": 3,
        "name": "แจ็คเก็ตยีนส์ฟอกมือสองยุค 90s",
        "category": "vintage",
        "category_th": "วินเทจ/ยีนส์",
        "price": 180,
        "retail_price": 1590,
        "size": "Free Size",
        "co2_saved": 7.2,
        "image": "https://images.unsplash.com/photo-1576995853123-5a10305d93c0?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": 4,
        "name": "ชุดเซ็ตเสื้อเชิ้ตผ้าฝ้ายออร์แกนิก",
        "category": "casual",
        "category_th": "ชุดลำลอง/คาเฟ่",
        "price": 130,
        "retail_price": 950,
        "size": "M",
        "co2_saved": 4.1,
        "image": "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": 5,
        "name": "ชุดสูทลำลองสีเขียวไพร (Forest Green)",
        "category": "formal",
        "category_th": "ชุดทำงาน/ออกงาน",
        "price": 250,
        "retail_price": 2200,
        "size": "L",
        "co2_saved": 6.5,
        "image": "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": 6,
        "name": "กางเกงยีนส์ทรงกระบอกรีไซเคิล",
        "category": "vintage",
        "category_th": "วินเทจ/ยีนส์",
        "price": 140,
        "retail_price": 1190,
        "size": "เอว 28-30",
        "co2_saved": 6.8,
        "image": "https://images.unsplash.com/photo-1542272604-787c3835535d?auto=format&fit=crop&w=600&q=80"
    }
]

# ตัวแปร List เก็บรายการลงทะเบียนแลกเปลี่ยนเสื้อผ้า
SWAP_RECORDS = []


# ==============================================================================
# ส่วนที่ 2 และ 3: ภาษา HTML5 และ CSS3 (ผสานตัวแปร Python ผ่าน Jinja2)
# ==============================================================================
PAGE_TEMPLATE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ info.brand_name }} - {{ info.tagline }}</title>
    <!-- ฟอนต์ภาษาไทย Prompt -->
    <link href="https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    
    <!-- ==================== ภาษา CSS3 สำหรับตกแต่งเว็บไซต์ ==================== -->
    <style>
        /* กำหนดตัวแปรสี (CSS Variables) โทนเขียวมรกต-ครีมอุ่น อ่านง่ายสบายตา */
        :root {
            --primary-green: #047857;
            --dark-green: #064e3b;
            --light-green: #ecfdf5;
            --accent-amber: #d97706;
            --bg-cream: #fcfbf9;
            --bg-sand: #f4f0e8;
            --text-dark: #1e293b;
            --text-muted: #475569;
            --white: #ffffff;
            --border-color: #e2e8f0;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            scroll-behavior: smooth;
        }

        body {
            font-family: 'Prompt', sans-serif;
            background-color: var(--bg-cream);
            color: var(--text-dark);
            line-height: 1.6;
        }

        .container {
            max-width: 1140px;
            margin: 0 auto;
            padding: 0 20px;
        }

        /* แถบเมนูด้านบน (Navbar) */
        header {
            background-color: var(--white);
            border-bottom: 2px solid var(--bg-sand);
            position: sticky;
            top: 0;
            z-index: 100;
            box-shadow: 0 2px 10px rgba(0,0,0,0.04);
        }

        .nav-wrapper {
            display: flex;
            justify-content: space-between;
            align-items: center;
            height: 70px;
        }

        .logo {
            font-size: 1.5rem;
            font-weight: 700;
            color: var(--dark-green);
            text-decoration: none;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .nav-links {
            display: flex;
            gap: 24px;
            align-items: center;
        }

        .nav-links a {
            text-decoration: none;
            color: var(--text-dark);
            font-weight: 500;
            transition: color 0.2s;
        }

        .nav-links a:hover {
            color: var(--primary-green);
        }

        .cart-badge-btn {
            background-color: var(--light-green);
            color: var(--dark-green);
            padding: 8px 16px;
            border-radius: 12px;
            border: 1px solid #a7f3d0;
            font-weight: 600;
            text-decoration: none;
        }

        .badge-count {
            background-color: var(--accent-amber);
            color: var(--white);
            padding: 2px 8px;
            border-radius: 20px;
            font-size: 0.85rem;
            margin-left: 5px;
        }

        /* แถบแจ้งเตือน Flash Message */
        .flash-box {
            background-color: var(--dark-green);
            color: var(--white);
            padding: 14px 20px;
            border-radius: 12px;
            margin: 20px auto;
            text-align: center;
            font-weight: 500;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }

        /* ส่วนหัวเว็บไซต์ (Hero Section) */
        .hero {
            background: linear-gradient(135deg, var(--light-green) 0%, var(--bg-sand) 100%);
            padding: 60px 0;
            border-bottom: 1px solid var(--border-color);
        }

        .hero-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 40px;
            align-items: center;
        }

        .hero-tag {
            display: inline-block;
            background-color: var(--white);
            color: var(--primary-green);
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 0.9rem;
            font-weight: 600;
            margin-bottom: 15px;
            border: 1px solid #a7f3d0;
        }

        .hero h1 {
            font-size: 2.6rem;
            color: var(--text-dark);
            line-height: 1.25;
            margin-bottom: 16px;
        }

        .hero h1 span {
            color: var(--primary-green);
        }

        .hero p {
            color: var(--text-muted);
            font-size: 1.1rem;
            margin-bottom: 25px;
        }

        .btn-group {
            display: flex;
            gap: 15px;
        }

        .btn-primary {
            background-color: var(--primary-green);
            color: var(--white);
            padding: 12px 26px;
            border-radius: 12px;
            text-decoration: none;
            font-weight: 600;
            border: none;
            cursor: pointer;
            display: inline-block;
            transition: background 0.2s;
        }

        .btn-primary:hover {
            background-color: var(--dark-green);
        }

        .btn-outline {
            background-color: var(--white);
            color: var(--text-dark);
            padding: 12px 26px;
            border-radius: 12px;
            text-decoration: none;
            font-weight: 600;
            border: 2px solid var(--primary-green);
        }

        .hero-img img {
            width: 100%;
            border-radius: 24px;
            border: 5px solid var(--white);
            box-shadow: 0 15px 30px rgba(0,0,0,0.1);
        }

        /* ส่วนผลกระทบสิ่งแวดล้อม (Eco Impact) */
        .section {
            padding: 60px 0;
        }

        .section-title {
            text-align: center;
            margin-bottom: 40px;
        }

        .section-title h2 {
            font-size: 2rem;
            color: var(--dark-green);
        }

        .impact-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 24px;
        }

        .impact-card {
            background-color: var(--white);
            padding: 30px;
            border-radius: 20px;
            text-align: center;
            border: 1px solid var(--border-color);
            box-shadow: 0 4px 12px rgba(0,0,0,0.03);
        }

        .impact-card h3 {
            font-size: 2rem;
            color: var(--primary-green);
            margin-bottom: 8px;
        }

        /* ส่วนแคตตาล็อกสินค้า (Product Catalog) */
        .filter-bar {
            display: flex;
            justify-content: center;
            gap: 10px;
            margin-bottom: 35px;
            flex-wrap: wrap;
        }

        .filter-btn {
            padding: 8px 18px;
            border-radius: 10px;
            text-decoration: none;
            font-weight: 500;
            background-color: var(--white);
            color: var(--text-dark);
            border: 1px solid var(--border-color);
        }

        .filter-btn.active {
            background-color: var(--primary-green);
            color: var(--white);
            border-color: var(--primary-green);
        }

        .product-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 28px;
        }

        .product-card {
            background-color: var(--white);
            border-radius: 20px;
            overflow: hidden;
            border: 1px solid var(--border-color);
            box-shadow: 0 4px 15px rgba(0,0,0,0.04);
            display: flex;
            flex-direction: column;
        }

        .product-img-box {
            position: relative;
            height: 230px;
        }

        .product-img-box img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }

        .tag-category {
            position: absolute;
            top: 12px;
            left: 12px;
            background-color: rgba(255,255,255,0.95);
            color: var(--dark-green);
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.8rem;
            font-weight: 600;
        }

        .tag-co2 {
            position: absolute;
            bottom: 12px;
            right: 12px;
            background-color: var(--primary-green);
            color: var(--white);
            padding: 4px 10px;
            border-radius: 8px;
            font-size: 0.8rem;
        }

        .product-body {
            padding: 20px;
            flex: 1;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }

        .product-header {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            gap: 10px;
        }

        .product-header h3 {
            font-size: 1.15rem;
            color: var(--text-dark);
        }

        .size-badge {
            background-color: var(--bg-sand);
            padding: 3px 8px;
            border-radius: 6px;
            font-size: 0.8rem;
            font-weight: 600;
            white-space: nowrap;
        }

        .retail-price {
            font-size: 0.85rem;
            color: #94a3b8;
            text-decoration: line-through;
            margin-top: 4px;
        }

        .product-footer {
            margin-top: 18px;
            padding-top: 14px;
            border-top: 1px solid var(--border-color);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .rent-price {
            font-size: 1.4rem;
            font-weight: 700;
            color: var(--primary-green);
        }

        /* ส่วนตะกร้าสินค้า (Cart Section) */
        .cart-box {
            background-color: var(--white);
            border-radius: 24px;
            padding: 35px;
            border: 2px solid #a7f3d0;
            max-width: 800px;
            margin: 0 auto;
        }

        .cart-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 15px;
            background-color: var(--bg-cream);
            border-radius: 14px;
            margin-bottom: 12px;
            border: 1px solid var(--border-color);
        }

        .cart-summary {
            background-color: var(--light-green);
            padding: 20px;
            border-radius: 16px;
            margin-top: 20px;
        }

        .btn-danger {
            background-color: #fee2e2;
            color: #dc2626;
            border: none;
            padding: 8px 14px;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600;
        }

        /* ส่วนฟอร์มแลกเปลี่ยนเสื้อผ้า (Swap Form) */
        .swap-box {
            background-color: var(--dark-green);
            color: var(--white);
            border-radius: 24px;
            padding: 40px;
            display: grid;
            grid-template-columns: 1fr 1.2fr;
            gap: 35px;
        }

        .swap-form {
            background-color: var(--white);
            color: var(--text-dark);
            padding: 30px;
            border-radius: 18px;
        }

        .form-group {
            margin-bottom: 15px;
        }

        .form-group label {
            display: block;
            font-weight: 600;
            margin-bottom: 6px;
            font-size: 0.95rem;
        }

        .form-group input, .form-group select {
            width: 100%;
            padding: 10px 14px;
            border: 1px solid #cbd5e1;
            border-radius: 10px;
            font-family: 'Prompt', sans-serif;
            font-size: 0.95rem;
        }

        /* ส่วนท้ายเว็บไซต์ (Footer) */
        footer {
            background-color: #0f172a;
            color: #cbd5e1;
            text-align: center;
            padding: 30px 20px;
            margin-top: 60px;
        }

        /* รองรับหน้าจอมือถือ (Responsive CSS) */
        @media (max-width: 768px) {
            .hero-grid, .impact-grid, .product-grid, .swap-box {
                grid-template-columns: 1fr;
            }
            .nav-links {
                display: none;
            }
        }
    </style>
</head>
<body>

    <!-- ==================== ส่วนหัวและเมนู (HTML5) ==================== -->
    <header>
        <div class="container nav-wrapper">
            <a href="{{ url_for('home') }}" class="logo">
                🌿 {{ info.brand_name }}
            </a>
            <nav class="nav-links">
                <a href="#home">หน้าแรก</a>
                <a href="#impact">ผลกระทบสีเขียว</a>
                <a href="#catalog">เช่าชุดมือสอง</a>
                <a href="#swap">แลกเปลี่ยนชุด</a>
            </nav>
            <a href="#cart" class="cart-badge-btn">
                🛍️ ตะกร้าเช่า <span class="badge-count">{{ cart_list|length }}</span>
            </a>
        </div>
    </header>

    <!-- แสดงข้อความแจ้งเตือนจากตัวแปร Python Flash -->
    <div class="container">
        {% with messages = get_flashed_messages() %}
            {% if messages %}
                {% for msg in messages %}
                    <div class="flash-box">✨ {{ msg }}</div>
                {% endfor %}
            {% endif %}
        {% endwith %}
    </div>

    <!-- ==================== ส่วนแนะนำธุรกิจ (Hero Section) ==================== -->
    <section id="home" class="hero">
        <div class="container hero-grid">
            <div>
                <span class="hero-tag">♻️ ธุรกิจเพื่อสิ่งแวดล้อม (Sustainable Fashion)</span>
                <h1>เปลี่ยนลุคใหม่ได้ทุกวัน <span>โดยไม่ต้องซื้อเสื้อผ้าเพิ่ม</span></h1>
                <p>{{ info.tagline }} ช่วยลดขยะสิ่งทอ ประหยัดเงินในกระเป๋า และลดการปล่อยก๊าซคาร์บอนไดออกไซด์ได้จริง</p>
                <div class="btn-group">
                    <a href="#catalog" class="btn-primary">เลือกเช่าชุดเลย →</a>
                    <a href="#swap" class="btn-outline">นำชุดมาแลกแต้ม</a>
                </div>
            </div>
            <div class="hero-img">
                <img src="https://images.unsplash.com/photo-1558769132-cb1aea458c5e?auto=format&fit=crop&w=900&q=80" alt="ReWear Studio">
            </div>
        </div>
    </section>

    <!-- ==================== ส่วนผลกระทบเชิงบวกต่อสิ่งแวดล้อม ==================== -->
    <section id="impact" class="section">
        <div class="container">
            <div class="section-title">
                <h2>ผลกระทบเชิงบวกต่อสิ่งแวดล้อม</h2>
                <p>ข้อมูลสถิติจริงจากการดำเนินงานของ {{ info.brand_name }}</p>
            </div>
            <div class="impact-grid">
                <div class="impact-card">
                    <h3>{{ info.co2_total_saved }} kg</h3>
                    <p><strong>ลดการปล่อยก๊าซ CO2</strong></p>
                    <p style="font-size: 0.9rem; color: var(--text-muted);">เทียบเท่าการปลูกต้นไม้ใหญ่กว่า 560 ต้น</p>
                </div>
                <div class="impact-card">
                    <h3>{{ info.clothes_reused }} ตัว</h3>
                    <p><strong>เสื้อผ้าที่ถูกหมุนเวียน</strong></p>
                    <p style="font-size: 0.9rem; color: var(--text-muted);">ยืดอายุการใช้งาน ลดขยะฝังกลบ</p>
                </div>
                <div class="impact-card">
                    <h3>{{ info.water_saved_per_item }} ลิตร</h3>
                    <p><strong>ประหยัดน้ำต่อการเช่า 1 ชุด</strong></p>
                    <p style="font-size: 0.9rem; color: var(--text-muted);">ลดการใช้น้ำในกระบวนการผลิตฝ้ายใหม่</p>
                </div>
            </div>
        </div>
    </section>

    <!-- ==================== ส่วนแคตตาล็อกสินค้า (ดึงข้อมูลจากตัวแปร Python) ==================== -->
    <section id="catalog" class="section" style="background-color: var(--bg-sand);">
        <div class="container">
            <div class="section-title">
                <h2>คอลเลกชันเสื้อผ้ามือสองให้เช่า</h2>
                <p>เลือกเช่าชุดโปรดของคุณ (ระยะเวลาเช่า 3 วัน / รอบ)</p>
            </div>

            <!-- ปุ่มกรองหมวดหมู่ผ่าน Python URL Query -->
            <div class="filter-bar">
                <a href="{{ url_for('home', category='all') }}#catalog" class="filter-btn {{ 'active' if selected_cat == 'all' else '' }}">ทั้งหมด</a>
                <a href="{{ url_for('home', category='casual') }}#catalog" class="filter-btn {{ 'active' if selected_cat == 'casual' else '' }}">ชุดลำลอง/คาเฟ่</a>
                <a href="{{ url_for('home', category='formal') }}#catalog" class="filter-btn {{ 'active' if selected_cat == 'formal' else '' }}">ชุดทำงาน/ออกงาน</a>
                <a href="{{ url_for('home', category='vintage') }}#catalog" class="filter-btn {{ 'active' if selected_cat == 'vintage' else '' }}">วินเทจ/ยีนส์</a>
            </div>

            <!-- วนลูปแสดงรายการสินค้าจากตัวแปร items ใน Python -->
            <div class="product-grid">
                {% for item in items %}
                <div class="product-card">
                    <div class="product-img-box">
                        <img src="{{ item.image }}" alt="{{ item.name }}">
                        <span class="tag-category">{{ item.category_th }}</span>
                        <span class="tag-co2">🌱 ลด {{ item.co2_saved }} kg CO2</span>
                    </div>
                    <div class="product-body">
                        <div>
                            <div class="product-header">
                                <h3>{{ item.name }}</h3>
                                <span class="size-badge">ไซส์ {{ item.size }}</span>
                            </div>
                            <p class="retail-price">ราคาซื้อใหม่ ฿{{ item.retail_price }}</p>
                        </div>
                        <div class="product-footer">
                            <div>
                                <span class="rent-price">฿{{ item.price }}</span>
                                <span style="font-size: 0.85rem; color: var(--text-muted);">/ 3 วัน</span>
                            </div>
                            <form action="{{ url_for('add_cart', item_id=item.id) }}" method="POST">
                                <button type="submit" class="btn-primary" style="padding: 8px 16px; font-size: 0.9rem;">+ เช่าชุดนี้</button>
                            </form>
                        </div>
                    </div>
                </div>
                {% endfor %}
            </div>
        </div>
    </section>

    <!-- ==================== ส่วนตะกร้าเช่าสินค้าและคำนวณยอด ==================== -->
    <section id="cart" class="section">
        <div class="container">
            <div class="cart-box">
                <h2 style="color: var(--dark-green); margin-bottom: 20px;">🛍️ ตะกร้าเช่าชุดของคุณ ({{ cart_list|length }} รายการ)</h2>
                
                {% if cart_list %}
                    {% for c in cart_list %}
                    <div class="cart-item">
                        <div>
                            <strong>{{ c.name }}</strong> (ไซส์ {{ c.size }})
                            <div style="font-size: 0.9rem; color: var(--primary-green);">
                                ค่าเช่า ฿{{ c.price }} • ช่วยลดคาร์บอน {{ c.co2_saved }} kg CO2
                            </div>
                        </div>
                        <form action="{{ url_for('remove_cart', item_id=c.id) }}" method="POST">
                            <button type="submit" class="btn-danger">ลบออก</button>
                        </form>
                    </div>
                    {% endfor %}

                    <div class="cart-summary">
                        <p style="color: var(--dark-green); font-weight: 600; margin-bottom: 8px;">
                            🌿 คุณช่วยลดการปล่อยก๊าซ CO2 รวม: {{ "%.1f"|format(sum_co2) }} kg CO2
                        </p>
                        <p style="font-size: 1.3rem; font-weight: 700; margin-bottom: 15px;">
                            ยอดชำระค่าเช่ารวม: <span style="color: var(--primary-green);">฿{{ sum_price }}</span>
                        </p>
                        <form action="{{ url_for('confirm_order') }}" method="POST">
                            <button type="submit" class="btn-primary" style="width: 100%; font-size: 1.05rem;">ยืนยันการเช่าชุดทันที</button>
                        </form>
                    </div>
                {% else %}
                    <p style="text-align: center; color: var(--text-muted); padding: 30px 0;">
                        ยังไม่มีชุดในตะกร้าเช่า กรุณาเลือกกดปุ่ม "+ เช่าชุดนี้" จากรายการด้านบนครับ
                    </p>
                {% endif %}
            </div>
        </div>
    </section>

    <!-- ==================== ส่วนแลกเปลี่ยนเสื้อผ้ามือสอง (Cloth Swap) ==================== -->
    <section id="swap" class="section" style="padding-top: 0;">
        <div class="container">
            <div class="swap-box">
                <div>
                    <span style="background: var(--primary-green); padding: 4px 12px; border-radius: 8px; font-size: 0.85rem;">บริการแลกเปลี่ยนเสื้อผ้า</span>
                    <h2 style="font-size: 2rem; margin: 15px 0;">มีเสื้อผ้าล้นตู้ใช่ไหม?</h2>
                    <p style="color: #d1fae5; margin-bottom: 20px;">
                        ส่งต่อเสื้อผ้ามือสองสภาพดีของคุณให้เรา เพื่อนำไปหมุนเวียนให้ผู้อื่นเช่า พร้อมรับแต้มสะสม (150 แต้ม/ตัว) ใช้แทนเงินสดเช่าชุดฟรี!
                    </p>
                    <p style="font-size: 0.9rem; color: #a7f3d0;">✔ รับเสื้อผ้าสภาพ 80% ขึ้นไป ไม่มีรอยขาด</p>
                    <p style="font-size: 0.9rem; color: #a7f3d0;">✔ ประมวลผลแต้มอัตโนมัติด้วยระบบ Python</p>
                </div>

                <div class="swap-form">
                    <h3 style="margin-bottom: 15px; color: var(--dark-green);">ลงทะเบียนส่งเสื้อผ้าแลกแต้ม</h3>
                    <form action="{{ url_for('swap_clothes') }}" method="POST">
                        <div class="form-group">
                            <label>ชื่อ-นามสกุล ผู้ส่ง</label>
                            <input type="text" name="sender_name" required placeholder="กรอกชื่อ-นามสกุลของคุณ">
                        </div>
                        <div class="form-group">
                            <label>เบอร์โทรศัพท์ / Line ID</label>
                            <input type="text" name="contact_info" required placeholder="เช่น 081-234-5678">
                        </div>
                        <div class="form-group">
                            <label>ประเภทเสื้อผ้า</label>
                            <select name="cloth_category">
                                <option value="เสื้อยืด / เสื้อเชิ้ต">เสื้อยืด / เสื้อเชิ้ต</option>
                                <option value="เดรส / ชุดออกงาน">เดรส / ชุดออกงาน</option>
                                <option value="กางเกงยีนส์ / แจ็คเก็ต">กางเกงยีนส์ / แจ็คเก็ต</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label>จำนวนเสื้อผ้า (ตัว)</label>
                            <input type="number" name="cloth_qty" min="1" value="2" required>
                        </div>
                        <button type="submit" class="btn-primary" style="width: 100%;">ส่งข้อมูลแลกแต้ม</button>
                    </form>
                </div>
            </div>
        </div>
    </section>

    <!-- ==================== ส่วนท้ายเว็บไซต์ ==================== -->
    <footer>
        <div class="container">
            <p style="font-weight: 700; font-size: 1.2rem; color: var(--white); margin-bottom: 6px;">🌿 {{ info.brand_name }}</p>
            <p style="font-size: 0.9rem;">{{ info.founder_info }} | พัฒนาด้วย Python Flask + HTML5 + CSS3</p>
        </div>
    </footer>

</body>
</html>
"""

# ==============================================================================
# ส่วนควบคุมเส้นทางเว็บและการประมวลผลตัวแปร (Flask Routes)
# ==============================================================================

@app.route('/')
def home():
    """ฟังก์ชันหลักสำหรับแสดงหน้าเว็บไซต์ และส่งตัวแปรจาก Python ไปยัง HTML"""
    try:
        # 1. รับค่าตัวกรองหมวดหมู่จาก URL
        selected_cat = request.args.get('category', 'all')
        
        if selected_cat == 'all':
            display_items = CLOTHES_INVENTORY
        else:
            display_items = [item for item in CLOTHES_INVENTORY if item['category'] == selected_cat]

        # 2. ดึงข้อมูลตะกร้าสินค้าจาก Session และคำนวณยอดรวมด้วยตัวแปร Python
        cart_ids = session.get('cart_ids', [])
        cart_list = [item for item in CLOTHES_INVENTORY if item['id'] in cart_ids]
        
        sum_price = sum(item['price'] for item in cart_list)
        sum_co2 = sum(item['co2_saved'] for item in cart_list)

        # 3. ส่งตัวแปรทั้งหมดไปแสดงผลในหน้า HTML
        return render_template_string(
            PAGE_TEMPLATE,
            info=BUSINESS_INFO,
            items=display_items,
            selected_cat=selected_cat,
            cart_list=cart_list,
            sum_price=sum_price,
            sum_co2=sum_co2
        )
    except Exception as e:
        return f"เกิดข้อผิดพลาดของระบบ: {str(e)}", 500


@app.route('/add_cart/<int:item_id>', methods=['POST'])
def add_cart(item_id):
    """เพิ่มรหัสชุดลงในตัวแปร Session ตะกร้า"""
    try:
        cart_ids = session.get('cart_ids', [])
        item = next((i for i in CLOTHES_INVENTORY if i['id'] == item_id), None)
        
        if item and item_id not in cart_ids:
            cart_ids.append(item_id)
            session['cart_ids'] = cart_ids
            flash(f'เพิ่ม "{item["name"]}" ลงในตะกร้าเช่าเรียบร้อยแล้ว!')
        else:
            flash('คุณได้เลือกชุดนี้ไว้ในตะกร้าแล้ว')
            
        return redirect(url_for('home') + '#catalog')
    except Exception as e:
        flash(f'เกิดข้อผิดพลาด: {str(e)}')
        return redirect(url_for('home'))


@app.route('/remove_cart/<int:item_id>', methods=['POST'])
def remove_cart(item_id):
    """ลบรายการชุดออกจากตะกร้า"""
    try:
        cart_ids = session.get('cart_ids', [])
        if item_id in cart_ids:
            cart_ids.remove(item_id)
            session['cart_ids'] = cart_ids
            flash('ลบรายการออกจากตะกร้าเรียบร้อยแล้ว')
        return redirect(url_for('home') + '#cart')
    except Exception as e:
        flash(f'เกิดข้อผิดพลาด: {str(e)}')
        return redirect(url_for('home'))


@app.route('/confirm_order', methods=['POST'])
def confirm_order():
    """ยืนยันการเช่าชุดและล้างข้อมูลตะกร้า"""
    try:
        session['cart_ids'] = []
        flash('ยืนยันการเช่าชุดสำเร็จ! ขอบคุณที่ร่วมสร้างแฟชั่นรักษ์โลกกับ ReWear Studio')
        return redirect(url_for('home'))
    except Exception as e:
        flash(f'เกิดข้อผิดพลาด: {str(e)}')
        return redirect(url_for('home'))


@app.route('/swap_clothes', methods=['POST'])
def swap_clothes():
    """รับค่าจากฟอร์ม HTML มาคำนวณแต้มด้วยภาษา Python"""
    try:
        sender_name = request.form.get('sender_name', '')
        contact_info = request.form.get('contact_info', '')
        cloth_category = request.form.get('cloth_category', '')
        cloth_qty = int(request.form.get('cloth_qty', 1))
        
        # คำนวณแต้มสะสมด้วยตัวแปร Python (ตัวละ 150 แต้ม)
        earned_points = cloth_qty * 150
        
        SWAP_RECORDS.append({
            "name": sender_name,
            "contact": contact_info,
            "category": cloth_category,
            "qty": cloth_qty,
            "points": earned_points
        })
        
        flash(f'ลงทะเบียนสำเร็จคุณ {sender_name}! คุณได้รับแต้มประเมินเบื้องต้น {earned_points} แต้ม')
        return redirect(url_for('home') + '#swap')
    except Exception as e:
        flash(f'เกิดข้อผิดพลาด: {str(e)}')
        return redirect(url_for('home'))


if __name__ == '__main__':
    print("เริ่มรันเซิร์ฟเวอร์ ReWear Studio (Python + HTML + CSS) ที่ http://127.0.0.1:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)