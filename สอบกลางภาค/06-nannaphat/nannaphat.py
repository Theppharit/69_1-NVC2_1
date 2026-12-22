from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import threading

STORE_DATA = {
    "brand": {
        "name": "กู้โลกคาเฟ่",
        "tagline": "อิ่มอร่อย ประหยัดงบ ลดขยะอาหารเพื่อโลกที่ยั่งยืน",
        "description": (
            "คาเฟ่รักษ์โลกที่คัดสรรเมนูส่วนเกินคุณภาพดี กล่องสุ่มเบเกอรี่"
            " และเมนูแปรรูปจากวัตถุดิบเหลือใช้ เพื่อลด Food Waste"
            " และคาร์บอนในชุมชน"
        ),
        "ctaPrimary": "สั่งอาหารรักษ์โลกวันนี้",
        "ctaSecondary": "จองกล่องสุ่มเบเกอรี่",
        "location": "239/8 ถนนมิตรภาพ นครราชสีมา 30000",
        "pickupWindow": (
            "เปิดบริการ 08.00 – 23.00 น. (รับอาหารลดราคาช่วง 15.00 – 20.00"
            " น.)"
        ),
        "lineId": "@koolokcafe",
        "instagram": "@koolok.cafe",
        "phone": "035-149-5539",
        "founders": "นันท์นภัส",
    },
    "impact": {
        "food_saved_kg": 1248.5,
        "co2_reduced_kg": 3120.0,
        "meals_served": 2890,
    },
    "menus": [
        {
            "id": 1,
            "category": "ชุดอาหารท้ายวัน",
            "badge": "ลด 50%",
            "name": "เซตอาหารจานหลักรักษ์โลก",
            "detail": (
                "อาหารปรุงสดใหม่ช่วงกลางวัน-บ่าย ที่เหลือจากรอบปกติ"
                " คงความอร่อยและปลอดภัย"
            ),
            "original_price": 120,
            "discount_price": 60,
            "stock": 8,
            "saved_weight": 0.45,
        },
        {
            "id": 2,
            "category": "กล่องสุ่ม (Surprise Bag)",
            "badge": "ยอดนิยม",
            "name": "กล่องสุ่มเบเกอรี่ & ขนมปัง",
            "detail": (
                "คละเบเกอรี่และขนมอบอบใหม่ประจำวัน มูลค่าเกินคุ้มในราคาพิเศษ"
            ),
            "original_price": 150,
            "discount_price": 69,
            "stock": 10,
            "saved_weight": 0.50,
        },
        {
            "id": 3,
            "category": "เมนูแปรรูป Zero Waste",
            "badge": "รักษ์โลก",
            "name": "เค้กกล้วยหอมกากกาแฟออร์แกนิก",
            "detail": (
                "นำกล้วยหอมสุกงอมและกากกาแฟจากบาร์เครื่องดื่มมาแปรรูปเป็นเบเกอรี่หอมนุ่ม"
            ),
            "original_price": 85,
            "discount_price": 55,
            "stock": 6,
            "saved_weight": 0.20,
        },
        {
            "id": 4,
            "category": "เครื่องดื่มรักษ์โลก",
            "badge": "สดชื่น",
            "name": "น้ำสกัดผักผลไม้รวมลดขยะ",
            "detail": (
                "ใช้ผักผลไม้เกรดสวยที่เหลือจากการเตรียมวัตถุดิบ"
                " สกัดเย็นไม่เติมน้ำตาล"
            ),
            "original_price": 75,
            "discount_price": 45,
            "stock": 12,
            "saved_weight": 0.30,
        },
    ],
    "zeroWasteStories": [
        {
            "title": "แปรรูปวัตถุดิบเหลือใช้เป็นเมนูใหม่",
            "detail": (
                "เปลี่ยนกล้วยหอมสุกงอม กากกาแฟ และเปลือกผลไม้ให้กลายเป็นเบเกอรี่"
                " เครื่องดื่ม และปุ๋ยหมักแทนการทิ้งเป็นขยะ"
            ),
        },
        {
            "title": "ลดขยะบรรจุภัณฑ์ด้วยภาชนะส่วนตัว",
            "detail": (
                "สนับสนุนลูกค้าที่นำแก้วน้ำหรือกล่องอาหารมาเอง"
                " พร้อมลดการใช้พลาสติกแบบใช้ครั้งเดียวทิ้ง"
            ),
        },
        {
            "title": "แบ่งปันอาหารส่วนเกินอย่างเป็นระบบ",
            "detail": (
                "เปิดให้จองล่วงหน้าในราคาประหยัดช่วงท้ายวัน"
                " เพื่อให้อาหารคุณภาพดีถึงมือผู้บริโภคและชุมชนอย่างคุ้มค่า"
            ),
        },
    ],
}

ORDERS = []
ORDER_COUNTER = 1000
DATA_LOCK = threading.Lock()

HTML_PAGE = """<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>กู้โลกคาเฟ่ - คาเฟ่ลดขยะอาหาร</title>
  <style>
    :root {
      --primary: #2e7d32;
      --primary-dark: #1b5e20;
      --secondary: #81c784;
      --bg-light: #f4f8f4;
      --text-dark: #1b3b1e;
      --accent: #ef6c00;
      --white: #ffffff;
    }
    * { box-sizing: border-box; scroll-behavior: smooth; }
    body {
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      margin: 0;
      padding: 0;
      background-color: var(--bg-light);
      color: var(--text-dark);
      line-height: 1.6;
    }
    nav {
      background: var(--primary-dark);
      color: var(--white);
      padding: 12px 20px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      position: sticky;
      top: 0;
      z-index: 100;
      box-shadow: 0 2px 8px rgba(0,0,0,0.15);
    }
    .nav-brand { font-size: 1.3rem; font-weight: bold; cursor: pointer; }
    .cart-btn {
      background: var(--accent);
      color: var(--white);
      border: none;
      padding: 8px 16px;
      border-radius: 20px;
      font-weight: bold;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 6px;
      font-size: 0.95rem;
    }
    .cart-btn:hover { background: #e65100; }
    header {
      background: linear-gradient(135deg, var(--primary), var(--primary-dark));
      color: var(--white);
      text-align: center;
      padding: 3rem 1rem 4.2rem;
    }
    header h1 { margin: 0; font-size: 2.4rem; }
    header p { font-size: 1.05rem; opacity: 0.95; max-width: 680px; margin: 10px auto; }
    .cta-group {
      display: flex;
      justify-content: center;
      flex-wrap: wrap;
      gap: 12px;
      margin-top: 20px;
    }
    .btn-cta-main {
      background: var(--accent);
      color: var(--white);
      border: none;
      padding: 12px 22px;
      border-radius: 30px;
      font-size: 1rem;
      font-weight: bold;
      cursor: pointer;
      box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    }
    .btn-cta-main:hover { background: #e65100; }
    .btn-cta-sub {
      background: var(--white);
      color: var(--primary-dark);
      border: none;
      padding: 12px 22px;
      border-radius: 30px;
      font-size: 1rem;
      font-weight: bold;
      cursor: pointer;
      box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    .btn-cta-sub:hover { background: #e8f5e9; }
    .container { max-width: 1040px; margin: 0 auto; padding: 20px; }
    .impact-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 15px;
      margin-top: -55px;
    }
    .impact-card {
      background: var(--white);
      padding: 20px;
      border-radius: 12px;
      box-shadow: 0 4px 12px rgba(0,0,0,0.08);
      text-align: center;
      border-bottom: 4px solid var(--primary);
    }
    .impact-number { font-size: 1.8rem; font-weight: bold; color: var(--primary); }
    h2.section-title { text-align: center; margin: 40px 0 20px; color: var(--primary-dark); }
    .menu-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 20px;
    }
    .menu-card {
      background: var(--white);
      border-radius: 12px;
      padding: 20px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.06);
      position: relative;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }
    .category-label {
      font-size: 0.78rem;
      font-weight: bold;
      color: var(--primary);
      text-transform: uppercase;
      letter-spacing: 0.3px;
    }
    .badge {
      position: absolute;
      top: 15px;
      right: 15px;
      background: var(--accent);
      color: var(--white);
      padding: 4px 10px;
      border-radius: 20px;
      font-size: 0.8rem;
      font-weight: bold;
    }
    .stock-pill {
      display: inline-block;
      background: #fff3e0;
      color: #e65100;
      border: 1px solid #ffcc80;
      padding: 3px 10px;
      border-radius: 12px;
      font-size: 0.82rem;
      font-weight: bold;
      margin-top: 6px;
    }
    .stock-pill.empty {
      background: #ffebee;
      color: #c62828;
      border-color: #ef9a9a;
    }
    .old-price { text-decoration: line-through; color: #888; font-size: 0.95rem; }
    .new-price { font-size: 1.5rem; font-weight: bold; color: var(--primary); margin-left: 8px; }
    .eco-tag {
      background: #e8f5e9;
      color: var(--primary);
      padding: 5px 10px;
      border-radius: 6px;
      font-size: 0.85rem;
      display: inline-block;
      margin: 10px 0 12px;
    }
    .btn-primary {
      background: var(--primary);
      color: var(--white);
      border: none;
      padding: 12px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 1rem;
      width: 100%;
      font-weight: bold;
      transition: 0.2s;
    }
    .btn-primary:hover:not(:disabled) { background: var(--primary-dark); }
    .btn-primary:disabled { background: #bdbdbd; cursor: not-allowed; }
    .steps-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 18px;
    }
    .step-card {
      background: var(--white);
      border-radius: 12px;
      padding: 20px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.06);
      border-top: 4px solid var(--secondary);
    }
    .step-num {
      display: inline-block;
      background: var(--primary);
      color: var(--white);
      width: 30px;
      height: 30px;
      line-height: 30px;
      text-align: center;
      border-radius: 50%;
      font-weight: bold;
      margin-bottom: 8px;
    }
    .story-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 18px;
    }
    .story-card {
      background: var(--white);
      border-radius: 12px;
      padding: 20px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.06);
      border-left: 4px solid var(--primary);
    }
    .btn-back {
      background: #e0e0e0;
      color: #333;
      border: none;
      padding: 8px 16px;
      border-radius: 8px;
      cursor: pointer;
      font-weight: bold;
      margin-bottom: 20px;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }
    .btn-back:hover { background: #d5d5d5; }
    .view-section { display: none; }
    .view-section.active { display: block; }
    .card-box {
      background: var(--white);
      border-radius: 12px;
      padding: 25px;
      box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    }
    .cart-item {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 12px 0;
      border-bottom: 1px solid #eee;
      flex-wrap: wrap;
      gap: 10px;
    }
    .qty-controls button {
      background: #e8f5e9;
      border: 1px solid var(--primary);
      color: var(--primary);
      width: 28px;
      height: 28px;
      border-radius: 6px;
      font-weight: bold;
      cursor: pointer;
    }
    .qty-controls span { margin: 0 10px; font-weight: bold; }
    .form-group { margin-bottom: 15px; }
    .form-group label { display: block; font-weight: bold; margin-bottom: 5px; }
    .form-group input, .form-group select {
      width: 100%;
      padding: 10px;
      border: 1px solid #ccc;
      border-radius: 8px;
      font-size: 1rem;
    }
    .payment-box {
      background: #f9fbe7;
      border: 1px dashed var(--primary);
      padding: 15px;
      border-radius: 8px;
      text-align: center;
      margin: 15px 0;
    }
    .qr-placeholder {
      width: 160px;
      height: 160px;
      background: var(--white);
      border: 2px solid #333;
      margin: 10px auto;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 0.85rem;
      color: #555;
      border-radius: 8px;
    }
    .chat-toggle {
      position: fixed;
      bottom: 20px;
      right: 20px;
      background: var(--primary);
      color: var(--white);
      border: none;
      width: 60px;
      height: 60px;
      border-radius: 50%;
      font-size: 1.6rem;
      cursor: pointer;
      box-shadow: 0 4px 12px rgba(0,0,0,0.25);
      z-index: 200;
    }
    .chat-window {
      position: fixed;
      bottom: 90px;
      right: 20px;
      width: 320px;
      max-width: 90vw;
      background: var(--white);
      border-radius: 12px;
      box-shadow: 0 5px 20px rgba(0,0,0,0.2);
      display: none;
      flex-direction: column;
      overflow: hidden;
      z-index: 200;
    }
    .chat-header {
      background: var(--primary);
      color: var(--white);
      padding: 12px 15px;
      font-weight: bold;
      display: flex;
      justify-content: space-between;
    }
    .chat-messages {
      height: 250px;
      padding: 12px;
      overflow-y: auto;
      background: #f9f9f9;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .msg {
      padding: 8px 12px;
      border-radius: 12px;
      max-width: 80%;
      font-size: 0.9rem;
    }
    .msg.bot { background: #e8f5e9; align-self: flex-start; }
    .msg.user { background: var(--primary); color: var(--white); align-self: flex-end; }
    .chat-quick-btns {
      display: flex;
      gap: 5px;
      padding: 6px 10px;
      background: #eee;
      overflow-x: auto;
    }
    .chat-quick-btns button {
      background: var(--white);
      border: 1px solid #ccc;
      border-radius: 12px;
      padding: 4px 8px;
      font-size: 0.75rem;
      cursor: pointer;
      white-space: nowrap;
    }
    .chat-input-area {
      display: flex;
      border-top: 1px solid #ddd;
    }
    .chat-input-area input {
      flex: 1;
      border: none;
      padding: 10px;
      outline: none;
    }
    .chat-input-area button {
      background: var(--primary);
      color: var(--white);
      border: none;
      padding: 0 15px;
      cursor: pointer;
    }
    footer {
      background: #1b3b1e;
      color: var(--white);
      padding: 35px 20px 25px;
      margin-top: 55px;
    }
    .footer-grid {
      max-width: 1040px;
      margin: 0 auto;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 24px;
    }
    .footer-grid h3 { margin-top: 0; color: var(--secondary); font-size: 1.05rem; }
    .footer-bottom {
      text-align: center;
      border-top: 1px solid rgba(255,255,255,0.15);
      margin-top: 25px;
      padding-top: 15px;
      font-size: 0.85rem;
      opacity: 0.85;
    }
  </style>
</head>
<body>
  <nav>
    <div class="nav-brand" onclick="switchView('home-view')">🌱 <span id="nav-title">กู้โลกคาเฟ่</span></div>
    <button class="cart-btn" onclick="switchView('cart-view')">
      🛒 ตะกร้า (<span id="cart-count">0</span>)
    </button>
  </nav>

  <div id="home-view" class="view-section active">
    <header>
      <h1 id="brand-name">ยินดีต้อนรับ...</h1>
      <p><strong id="brand-tagline"></strong></p>
      <p id="brand-desc"></p>
      <div class="cta-group">
        <button class="btn-cta-main" id="btn-cta-order" onclick="scrollToMenu()">🍽️ สั่งอาหารรักษ์โลกวันนี้</button>
        <button class="btn-cta-sub" id="btn-cta-box" onclick="quickAddSurpriseBag()">🎁 จองกล่องสุ่มเบเกอรี่</button>
      </div>
    </header>

    <div class="container">
      <div class="impact-grid">
        <div class="impact-card">
          <div class="impact-number" id="stat-food">-</div>
          <div>ปริมาณขยะอาหารที่ช่วยลดได้</div>
        </div>
        <div class="impact-card">
          <div class="impact-number" id="stat-co2">-</div>
          <div>ลดการปล่อยก๊าซเรือนกระจก (CO₂)</div>
        </div>
        <div class="impact-card">
          <div class="impact-number" id="stat-meals">-</div>
          <div>มื้ออาหารคุณภาพที่ส่งต่อให้ชุมชน</div>
        </div>
      </div>

      <h2 class="section-title" id="menu-section">🍽️ เมนูสร้างรายได้และลดขยะอาหาร (สต็อกเรียลไทม์)</h2>
      <div class="menu-grid" id="menu-container"></div>

      <h2 class="section-title">🧭 ขั้นตอนการใช้บริการหรือสั่งจอง (How It Works)</h2>
      <div class="steps-grid">
        <div class="step-card">
          <div class="step-num">1</div>
          <h3>เลือกจอง</h3>
          <p>เลือกชุดอาหารรักษ์โลก กล่องสุ่ม หรือเมนูแปรรูปที่ต้องการบนหน้าเว็บและกดเพิ่มลงตะกร้า</p>
        </div>
        <div class="step-card">
          <div class="step-num">2</div>
          <h3>รับที่ร้าน</h3>
          <p>ชำระเงินและมารับอาหารตามช่วงเวลาที่กำหนด เช่น 15.00 – 20.00 น. พร้อมแจ้งรหัสคำสั่งซื้อ</p>
        </div>
        <div class="step-card">
          <div class="step-num">3</div>
          <h3>อิ่มและรักษ์โลก</h3>
          <p>ประหยัดเงินในกระเป๋าด้วยราคาพิเศษ พร้อมลดขยะอาหารและคาร์บอนให้โลกไปพร้อมกัน</p>
        </div>
      </div>

      <h2 class="section-title">♻️ แนวคิด Zero Waste ในร้าน (Sustainability Story)</h2>
      <div class="story-grid" id="story-container"></div>
    </div>
  </div>

  <div id="cart-view" class="view-section container">
    <button class="btn-back" onclick="switchView('home-view')">⬅️ ย้อนกลับไปเลือกเมนู</button>
    <div class="card-box">
      <h2>🛒 ตะกร้าสินค้าของคุณ</h2>
      <div id="cart-items-list"></div>
      <div id="cart-summary" style="margin-top: 20px; border-top: 2px solid #eee; padding-top: 15px;"></div>
    </div>
  </div>

  <div id="checkout-view" class="view-section container">
    <button class="btn-back" onclick="switchView('cart-view')">⬅️ ย้อนกลับไปตะกร้าสินค้า</button>
    <div class="card-box">
      <h2>💳 ช่องทางการชำระเงิน</h2>
      <form id="checkout-form" onsubmit="processPayment(event)">
        <div class="form-group">
          <label>ชื่อ-นามสกุล ผู้สั่งซื้อ *</label>
          <input type="text" id="cust-name" required placeholder="เช่น สมชาย รักษ์โลก">
        </div>
        <div class="form-group">
          <label>เบอร์โทรศัพท์ติดต่อ *</label>
          <input type="tel" id="cust-phone" required placeholder="เช่น 081-234-5678">
        </div>
        <div class="form-group">
          <label>เลือกช่องทางการชำระเงิน *</label>
          <select id="payment-method" onchange="togglePaymentDetails()">
            <option value="PromptPay QR Code">สแกนจ่าย PromptPay QR Code</option>
            <option value="โอนผ่านบัญชีธนาคาร">โอนผ่านบัญชีธนาคาร (กสิกรไทย)</option>
            <option value="ชำระเงินสดหน้าร้าน">ชำระเงินสดเมื่อรับอาหารหน้าร้าน</option>
          </select>
        </div>
        <div id="payment-info-box" class="payment-box">
          <strong>สแกน QR Code เพื่อชำระเงิน</strong>
          <div class="qr-placeholder">
            [ QR Code PromptPay ]<br>ยอดชำระ: <span id="pay-amount-qr">0</span> บาท
          </div>
          <small>ชื่อบัญชี: โครงการกู้โลกคาเฟ่ เพื่อสิ่งแวดล้อม</small>
        </div>
        <button type="submit" id="btn-confirm-order" class="btn-primary">✅ ยืนยันการสั่งซื้อและชำระเงิน</button>
      </form>
    </div>
  </div>

  <div id="success-view" class="view-section container">
    <div class="card-box" style="text-align: center;">
      <h1 style="color: var(--primary);">🎉 สั่งซื้อสำเร็จ!</h1>
      <p>รหัสคำสั่งซื้อของคุณคือ: <strong id="order-id-display" style="font-size: 1.2rem;"></strong></p>
      <div class="eco-tag" style="font-size: 1rem; padding: 10px 20px;">
        🌍 ขอบคุณที่ช่วยลดขยะอาหารไปได้ <strong id="order-saved-display">0</strong> กิโลกรัม!
      </div>
      <p>ข้อมูลคำสั่งซื้อถูกบันทึกลงระบบเรียบร้อยแล้ว กรุณามารับอาหารตามช่วงเวลาที่กำหนด</p>
      <button class="btn-primary" style="max-width: 250px; margin-top: 15px;" onclick="resetAndGoHome()">🏠 กลับสู่หน้าหลัก</button>
    </div>
  </div>

  <button class="chat-toggle" onclick="toggleChat()">💬</button>
  <div class="chat-window" id="chat-window">
    <div class="chat-header">
      <span>🌱 น้องกู้โลก (ผู้ช่วยประจำร้าน)</span>
      <span style="cursor: pointer;" onclick="toggleChat()">✖</span>
    </div>
    <div class="chat-messages" id="chat-messages">
      <div class="msg bot">สวัสดีครับ! ยินดีต้อนรับสู่ "กู้โลกคาเฟ่" สอบถามเรื่องกล่องสุ่ม เวลาเปิด-ปิด หรือวิธีสั่งจองได้เลยครับ 😊</div>
    </div>
    <div class="chat-quick-btns">
      <button onclick="sendQuickChat('กล่องสุ่มมีอะไรบ้าง?')">กล่องสุ่ม</button>
      <button onclick="sendQuickChat('รับอาหารกี่โมง?')">เวลารับอาหาร</button>
      <button onclick="sendQuickChat('นำแก้วมาเองได้ไหม?')">ส่วนลดนำแก้วมาเอง</button>
    </div>
    <div class="chat-input-area">
      <input type="text" id="chat-input" placeholder="พิมพ์ข้อความ..." onkeypress="if(event.key==='Enter') sendChat()">
      <button onclick="sendChat()">ส่ง</button>
    </div>
  </div>

  <footer>
    <div class="footer-grid">
      <div>
        <h3>📍 ที่ตั้งและเวลาเปิด-ปิด</h3>
        <p id="footer-location">239/8 ถนนมิตรภาพ 30000</p>
        <p id="footer-hours">08.00-23.00</p>
      </div>
      <div>
        <h3>📞 ช่องทางติดต่อ</h3>
        <p id="footer-contact">เบอร์ 035-149-5539</p>
      </div>
      <div>
        <h3>🌱 ผู้ก่อตั้งโครงการ</h3>
        <p id="footer-founders">นันท์นภัส</p>
      </div>
    </div>
    <div class="footer-bottom" id="footer-copyright">กู้โลกคาเฟ่ - ธุรกิจเพื่อสิ่งแวดล้อมลดขยะอาหาร</div>
  </footer>

  <script>
    let storeMenus = [];
    let cart = [];

    window.onload = function() {
      fetch('/api/store-data')
        .then(res => res.json())
        .then(initPage)
        .catch(err => console.error('โหลดข้อมูลร้านไม่สำเร็จ:', err));
    };

    function initPage(data) {
      document.getElementById('nav-title').innerText = data.brand.name;
      document.getElementById('brand-name').innerText = "🌱 " + data.brand.name;
      document.getElementById('brand-tagline').innerText = data.brand.tagline;
      document.getElementById('brand-desc').innerText = data.brand.description;
      document.getElementById('btn-cta-order').innerText = "🍽️ " + data.brand.ctaPrimary;
      document.getElementById('btn-cta-box').innerText = "🎁 " + data.brand.ctaSecondary;

      document.getElementById('stat-food').innerText = Number(data.impact.food_saved_kg).toLocaleString() + " กก.";
      document.getElementById('stat-co2').innerText = Number(data.impact.co2_reduced_kg).toLocaleString() + " กก.";
      document.getElementById('stat-meals').innerText = Number(data.impact.meals_served).toLocaleString() + " มื้อ";

      document.getElementById('footer-location').innerText = "ที่ตั้ง: " + data.brand.location;
      document.getElementById('footer-hours').innerText = data.brand.pickupWindow;
      document.getElementById('footer-contact').innerHTML =
        `LINE: <strong>${data.brand.lineId}</strong><br>` +
        `Instagram: <strong>${data.brand.instagram}</strong><br>` +
        `โทร: <strong>${data.brand.phone}</strong>`;
      document.getElementById('footer-founders').innerText = data.brand.founders;
      document.getElementById('footer-copyright').innerText = `© ${data.brand.name} — ร่วมลดขยะอาหารเพื่อโลกที่ยั่งยืน`;

      storeMenus = data.menus;
      renderMenus();
      renderStories(data.zeroWasteStories);
    }

    function scrollToMenu() {
      switchView('home-view');
      setTimeout(() => {
        document.getElementById('menu-section').scrollIntoView({ behavior: 'smooth' });
      }, 60);
    }

    function quickAddSurpriseBag() {
      const bag = storeMenus.find(m => m.id === 2);
      if (bag && bag.stock > 0) {
        addToCart(bag.id);
      } else {
        scrollToMenu();
      }
    }

    function getRemainingStock(menu) {
      const inCart = cart.find(c => c.id === menu.id);
      return Math.max(0, menu.stock - (inCart ? inCart.qty : 0));
    }

    function renderMenus() {
      const container = document.getElementById('menu-container');
      container.innerHTML = storeMenus.map(item => {
        const remaining = getRemainingStock(item);
        const isOut = remaining <= 0;
        return `
          <div class="menu-card">
            <div>
              <span class="badge">${item.badge}</span>
              <div class="category-label">${item.category}</div>
              <h3 style="margin: 6px 0;">${item.name}</h3>
              <p style="margin: 0 0 8px;">${item.detail}</p>
              <span class="stock-pill ${isOut ? 'empty' : ''}">
                ${isOut ? 'หมดชั่วคราว' : 'คงเหลือแบบเรียลไทม์: ' + remaining + ' ชุด'}
              </span><br>
              <div class="eco-tag">♻️ ช่วยลดขยะอาหารได้ ${item.saved_weight} กก.</div>
            </div>
            <div>
              <div style="margin-bottom: 12px;">
                <span class="old-price">฿${item.original_price}</span>
                <span class="new-price">฿${item.discount_price}</span>
              </div>
              <button class="btn-primary" ${isOut ? 'disabled' : ''} onclick="addToCart(${item.id})">
                ${isOut ? 'สินค้าหมดแล้ว' : '+ เพิ่มลงตะกร้า'}
              </button>
            </div>
          </div>
        `;
      }).join('');
    }

    function renderStories(stories) {
      const container = document.getElementById('story-container');
      container.innerHTML = stories.map(st => `
        <div class="story-card">
          <h3 style="margin-top:0; color:var(--primary-dark);">${st.title}</h3>
          <p style="margin-bottom:0;">${st.detail}</p>
        </div>
      `).join('');
    }

    function switchView(viewId) {
      document.querySelectorAll('.view-section').forEach(el => el.classList.remove('active'));
      document.getElementById(viewId).classList.add('active');
      window.scrollTo(0, 0);
      if (viewId === 'home-view') renderMenus();
      if (viewId === 'cart-view') renderCart();
    }

    function addToCart(menuId) {
      const item = storeMenus.find(m => m.id === menuId);
      if (!item) return;
      const remaining = getRemainingStock(item);
      if (remaining <= 0) {
        alert('ขออภัย เมนูนี้จำนวนคงเหลือครบตามโควตาแล้วครับ');
        return;
      }
      const existing = cart.find(c => c.id === menuId);
      if (existing) {
        existing.qty += 1;
      } else {
        cart.push({ ...item, qty: 1 });
      }
      updateCartBadge();
      renderMenus();
      alert(`เพิ่ม "${item.name}" ลงตะกร้าแล้ว! เหลืออีก ${remaining - 1} ชุด`);
    }

    function updateQty(menuId, delta) {
      const index = cart.findIndex(c => c.id === menuId);
      if (index !== -1) {
        const menu = storeMenus.find(m => m.id === menuId);
        const nextQty = cart[index].qty + delta;
        if (delta > 0 && nextQty > menu.stock) {
          alert('ไม่สามารถเพิ่มเกินจำนวนคงเหลือในระบบได้ครับ');
          return;
        }
        cart[index].qty = nextQty;
        if (cart[index].qty <= 0) {
          cart.splice(index, 1);
        }
      }
      updateCartBadge();
      renderMenus();
      renderCart();
    }

    function updateCartBadge() {
      const totalItems = cart.reduce((sum, item) => sum + item.qty, 0);
      document.getElementById('cart-count').innerText = totalItems;
    }

    function renderCart() {
      const listEl = document.getElementById('cart-items-list');
      const summaryEl = document.getElementById('cart-summary');

      if (cart.length === 0) {
        listEl.innerHTML = `<p style="text-align:center; color:#777; padding: 20px;">ยังไม่มีสินค้าในตะกร้า</p>`;
        summaryEl.innerHTML = '';
        return;
      }

      let totalPrice = 0;
      let totalSaved = 0;

      listEl.innerHTML = cart.map(item => {
        const subTotal = item.discount_price * item.qty;
        const subSaved = item.saved_weight * item.qty;
        totalPrice += subTotal;
        totalSaved += subSaved;

        return `
          <div class="cart-item">
            <div>
              <strong>${item.name}</strong><br>
              <small>฿${item.discount_price} / ชุด (ลดขยะ ${item.saved_weight} กก.)</small>
            </div>
            <div class="qty-controls">
              <button onclick="updateQty(${item.id}, -1)">-</button>
              <span>${item.qty}</span>
              <button onclick="updateQty(${item.id}, 1)">+</button>
              <strong style="margin-left: 15px; color: var(--primary);">฿${subTotal}</strong>
            </div>
          </div>
        `;
      }).join('');

      summaryEl.innerHTML = `
        <div style="display:flex; justify-content:space-between; font-size:1.1rem; margin-bottom:8px;">
          <span>ขยะอาหารที่ช่วยลดได้รวม:</span>
          <strong style="color:var(--primary);">${totalSaved.toFixed(2)} กก.</strong>
        </div>
        <div style="display:flex; justify-content:space-between; font-size:1.3rem; margin-bottom:20px;">
          <span>ยอดชำระสุทธิ:</span>
          <strong style="color:var(--accent);">฿${totalPrice}</strong>
        </div>
        <button class="btn-primary" onclick="goToCheckout(${totalPrice})">ดำเนินการชำระเงิน ➡️</button>
      `;
    }

    function goToCheckout(totalPrice) {
      document.getElementById('pay-amount-qr').innerText = totalPrice;
      switchView('checkout-view');
    }

    function togglePaymentDetails() {
      const method = document.getElementById('payment-method').value;
      const box = document.getElementById('payment-info-box');
      const total = cart.reduce((sum, item) => sum + (item.discount_price * item.qty), 0);

      if (method === 'PromptPay QR Code') {
        box.innerHTML = `<strong>สแกน QR Code เพื่อชำระเงิน</strong><div class="qr-placeholder">[ QR Code PromptPay ]<br>ยอดชำระ: ${total} บาท</div><small>ชื่อบัญชี: โครงการกู้โลกคาเฟ่ เพื่อสิ่งแวดล้อม</small>`;
      } else if (method === 'โอนผ่านบัญชีธนาคาร') {
        box.innerHTML = `<strong>ธนาคารกสิกรไทย (K-Bank)</strong><p style="font-size:1.2rem; margin:8px 0;">เลขที่บัญชี: 123-4-56789-0</p><small>ชื่อบัญชี: โครงการกู้โลกคาเฟ่ เพื่อสิ่งแวดล้อม</small>`;
      } else {
        box.innerHTML = `<strong>ชำระเงินสดหน้าร้าน</strong><p style="margin:8px 0;">กรุณาแจ้งรหัสคำสั่งซื้อกับพนักงานเมื่อมารับอาหารช่วง 15.00 – 20.00 น.</p>`;
      }
    }

    function processPayment(event) {
      event.preventDefault();
      const btn = document.getElementById('btn-confirm-order');
      btn.disabled = true;
      btn.innerText = "⏳ กำลังบันทึกคำสั่งซื้อ...";

      const orderData = {
        customerName: document.getElementById('cust-name').value,
        customerPhone: document.getElementById('cust-phone').value,
        paymentMethod: document.getElementById('payment-method').value,
        items: cart.map(c => ({ id: c.id, qty: c.qty }))
      };

      fetch('/api/order', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(orderData)
      })
        .then(res => res.json())
        .then(res => {
          btn.disabled = false;
          btn.innerText = "✅ ยืนยันการสั่งซื้อและชำระเงิน";
          if (res.success) {
            storeMenus = res.menus;
            if (res.impact) {
              document.getElementById('stat-food').innerText = Number(res.impact.food_saved_kg).toLocaleString() + " กก.";
              document.getElementById('stat-co2').innerText = Number(res.impact.co2_reduced_kg).toLocaleString() + " กก.";
              document.getElementById('stat-meals').innerText = Number(res.impact.meals_served).toLocaleString() + " มื้อ";
            }
            document.getElementById('order-id-display').innerText = res.orderId;
            document.getElementById('order-saved-display').innerText = res.savedWeight;
            switchView('success-view');
          } else {
            alert("เกิดข้อผิดพลาด: " + res.message);
          }
        })
        .catch(() => {
          btn.disabled = false;
          btn.innerText = "✅ ยืนยันการสั่งซื้อและชำระเงิน";
          alert("ไม่สามารถเชื่อมต่อเซิร์ฟเวอร์ได้ครับ");
        });
    }

    function resetAndGoHome() {
      cart = [];
      updateCartBadge();
      document.getElementById('checkout-form').reset();
      switchView('home-view');
    }

    function toggleChat() {
      const win = document.getElementById('chat-window');
      win.style.display = (win.style.display === 'flex') ? 'none' : 'flex';
    }

    function sendQuickChat(text) {
      document.getElementById('chat-input').value = text;
      sendChat();
    }

    function sendChat() {
      const input = document.getElementById('chat-input');
      const text = input.value.trim();
      if (!text) return;
      appendMessage(text, 'user');
      input.value = '';
      setTimeout(() => {
        let reply = "ขอบคุณที่สอบถามครับ สามารถกดปุ่ม 'สั่งอาหารรักษ์โลกวันนี้' เพื่อเลือกเมนูและชำระเงินได้เลยครับ";
        if (text.includes("กล่องสุ่ม") || text.includes("เมนู")) {
          reply = "เรามีทั้งเซตเบเกอรี่ช่วงท้ายวัน กล่องสุ่มอาหารส่วนเกิน (Surprise Bag) และเมนูแปรรูปอย่างเค้กกล้วยหอมกากกาแฟและน้ำสกัดผักผลไม้ครับ";
        } else if (text.includes("โมง") || text.includes("เปิด") || text.includes("รับอาหาร")) {
          reply = "ร้านเปิด 08.00 – 23.00 น. และเปิดรับอาหารลดราคาช่วง 15.00 – 20.00 น. ครับ";
        } else if (text.includes("แก้ว") || text.includes("กล่อง") || text.includes("ส่วนลด")) {
          reply = "เมื่อนำแก้วน้ำหรือกล่องอาหารมาใส่อาหารเองที่ร้าน รับส่วนลดเพิ่มทันทีและช่วยลดขยะบรรจุภัณฑ์ได้อีกทางครับ";
        }
        appendMessage(reply, 'bot');
      }, 400);
    }

    function appendMessage(text, sender) {
      const box = document.getElementById('chat-messages');
      const div = document.createElement('div');
      div.className = `msg ${sender}`;
      div.innerText = text;
      box.appendChild(div);
      box.scrollTop = box.scrollHeight;
    }
  </script>
</body>
</html>
"""


class CafeHandler(BaseHTTPRequestHandler):
  def _send_json(self, status_code, payload):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    self.send_response(status_code)
    self.send_header("Content-Type", "application/json; charset=utf-8")
    self.send_header("Content-Length", str(len(body)))
    self.end_headers()
    self.wfile.write(body)

  def do_GET(self):
    path = self.path.split("?", 1)[0]
    if path == "/":
      body = HTML_PAGE.encode("utf-8")
      self.send_response(200)
      self.send_header("Content-Type", "text/html; charset=utf-8")
      self.send_header("Content-Length", str(len(body)))
      self.end_headers()
      self.wfile.write(body)
    elif path == "/api/store-data":
      with DATA_LOCK:
        self._send_json(200, STORE_DATA)
    else:
      self._send_json(404, {"success": False, "message": "ไม่พบหน้าที่ร้องขอ"})

  def do_POST(self):
    global ORDER_COUNTER
    path = self.path.split("?", 1)[0]
    if path != "/api/order":
      self._send_json(404, {"success": False, "message": "ไม่พบเส้นทางนี้"})
      return

    content_length = int(self.headers.get("Content-Length", 0))
    raw_body = self.rfile.read(content_length) if content_length > 0 else b"{}"
    try:
      payload = json.loads(raw_body.decode("utf-8"))
    except json.JSONDecodeError:
      self._send_json(400, {"success": False, "message": "ข้อมูล JSON ไม่ถูกต้อง"})
      return

    items = payload.get("items") or []
    customer_name = (payload.get("customerName") or "").strip()
    customer_phone = (payload.get("customerPhone") or "").strip()
    payment_method = (payload.get("paymentMethod") or "").strip()

    if not customer_name or not customer_phone:
      self._send_json(400, {"success": False, "message": "กรุณากรอกชื่อและเบอร์โทรศัพท์"})
      return
    if not items:
      self._send_json(400, {"success": False, "message": "ตะกร้าสินค้าว่างเปล่า"})
      return

    with DATA_LOCK:
      menu_map = {m["id"]: m for m in STORE_DATA["menus"]}
      total_price = 0
      total_saved_weight = 0.0
      total_qty = 0
      order_items = []

      for entry in items:
        menu_id = entry.get("id")
        qty = int(entry.get("qty", 0))
        menu = menu_map.get(menu_id)
        if not menu or qty <= 0:
          self._send_json(400, {"success": False, "message": "ข้อมูลรายการสินค้าไม่ถูกต้อง"})
          return
        if qty > menu["stock"]:
          self._send_json(400, {"success": False, "message": f"เมนู '{menu['name']}' สต็อกไม่พอ"})
          return

      for entry in items:
        menu = menu_map[entry["id"]]
        qty = int(entry["qty"])
        menu["stock"] -= qty
        total_price += menu["discount_price"] * qty
        total_saved_weight += menu["saved_weight"] * qty
        total_qty += qty
        order_items.append({
            "name": menu["name"],
            "qty": qty,
            "price": menu["discount_price"],
        })

      ORDER_COUNTER += 1
      order_id = f"ECO-{ORDER_COUNTER}"

      STORE_DATA["impact"]["food_saved_kg"] = round(
          STORE_DATA["impact"]["food_saved_kg"] + total_saved_weight, 2
      )
      STORE_DATA["impact"]["co2_reduced_kg"] = round(
          STORE_DATA["impact"]["co2_reduced_kg"] + (total_saved_weight * 2.5), 1
      )
      STORE_DATA["impact"]["meals_served"] += total_qty

      ORDERS.append({
          "orderId": order_id,
          "createdAt": datetime.now().isoformat(),
          "customerName": customer_name,
          "customerPhone": customer_phone,
          "paymentMethod": payment_method,
          "items": order_items,
          "totalPrice": total_price,
          "savedWeight": round(total_saved_weight, 2),
      })

      self._send_json(200, {
          "success": True,
          "orderId": order_id,
          "savedWeight": f"{total_saved_weight:.2f}",
          "totalPrice": total_price,
          "menus": STORE_DATA["menus"],
          "impact": STORE_DATA["impact"],
      })

  def log_message(self, format, *args):
    pass


if __name__ == "__main__":
  port = int(os.environ.get("PORT", 5000))
  server = ThreadingHTTPServer(("127.0.0.1", port), CafeHandler)
  print(f"เปิดเว็บกู้โลกคาเฟ่ได้ที่: http://127.0.0.1:{port}")
  try:
    server.serve_forever()
  except KeyboardInterrupt:
    print("\nปิดเซิร์ฟเวอร์แล้ว")
    server.server_close()