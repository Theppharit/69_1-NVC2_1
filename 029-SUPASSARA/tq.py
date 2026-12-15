from flask import Flask, render_template_string, request

app = Flask(__name__)

# ==========================================
# 1) โครงสร้างข้อมูลหลักของแพลตฟอร์ม (Dictionary)
# ==========================================
platform_info = {
    "name": "รักษ์ร่วมกัน (RakRuamKan — Clover Bunny Squad)",
    "category": "แพลตฟอร์มรวมกลุ่มอาสาและกิจกรรมอนุรักษ์ธรรมชาติสไตล์โคลเวอร์ & กระต่ายรักษ์โลก",
    "slogan": "ก้าวข้ามขีดจำกัดไปด้วยกัน! กระโดดมารักษ์โลกให้วิบวับสดใส",
    "founder": "สุภัสสรา วิจบ เลขที่ 25 ช.2 ทด.1",
    "revenue_model": (
        "รายได้จากค่าสมัครเข้าร่วมภารกิจอาสาพร้อมชุดอุปกรณ์ Eco-Kit หน่วยโคลเวอร์, "
        "แพ็กเกจจัดทริปจิตอาสา (CSR) สำหรับองค์กร/โรงเรียน "
        "และค่าบริการจัดทำใบรับรองชั่วโมงจิตอาสาดิจิทัล"
    ),
    "vision": (
        "รวมพลังของเยาวชนและคนรุ่นใหม่ให้มาร่วมเป็นหน่วยอาสาพิทักษ์สิ่งแวดล้อม "
        "ลงมือฟื้นฟูป่า ลดขยะ และดูแลธรรมชาติอย่างสดใส อบอุ่น และปลอดภัย "
        "พร้อมสร้างรายได้หมุนเวียนเพื่อสนับสนุนชุมชนและโลกสีเขียวอย่างยั่งยืน"
    ),
    "contact_email": "wijobsupatsara@gmail.com",
    "impact_stats": [
        {"label": "สมาชิกหน่วยอาสาที่เข้าร่วม", "value": "520 คน"},
        {"label": "พื้นที่ป่าและธรรมชาติที่ฟื้นฟู", "value": "42 ไร่"},
        {"label": "ขยะที่ช่วยกันกำจัดและคัดแยก", "value": "2,850 กก."},
        {"label": "ชั่วโมงภารกิจจิตอาสาสะสม", "value": "3,120 ชม."},
    ],
}

# ==========================================
# 2) รายการกิจกรรมอนุรักษ์ธรรมชาติ (List of Dictionaries)
# ==========================================
activities = [
    {
        "id": 1,
        "title": "ภารกิจปลูกป่าต้นน้ำ & สร้างฝายชะลอน้ำอาณาจักรสีเขียว",
        "location": "ป่าชุมชนเขาใหญ่ตอนล่าง จ.นครราชสีมา",
        "date_str": "17 ม.ค. 2570",
        "fee_or_support": "250 บาท / คน (รวมชุดอุปกรณ์อาสา กล้าไม้ และประกันอุบัติเหตุ)",
        "eco_impact": "ปลูกกล้าไม้พื้นถิ่น 350 ต้น และช่วยชะลอการชะล้างหน้าดินฤดูฝน",
        "slots_status": "เปิดรับสมัครหน่วยอาสา (เหลือ 14 ที่)",
        "description": (
            "ร่วมฟื้นฟูพื้นที่ป่าต้นน้ำและสร้างฝายชะลอน้ำร่วมกับผู้นำชุมชนท้องถิ่น "
            "เปลี่ยนพื้นที่แห้งแล้งให้กลับมาอุดมสมบูรณ์ด้วยพลังความร่วมมือของทุกคน"
        ),
    },
    {
        "id": 2,
        "title": "หน่วยพิทักษ์ลำธาร เก็บขยะคัดแยกลบล้างมลพิษ",
        "location": "คลองน้ำใสและเส้นทางศึกษาธรรมชาติลำตะคอง",
        "date_str": "31 ม.ค. 2570",
        "fee_or_support": "180 บาท / คน (รวมถุงมือผ้า ถุงคัดแยก และกระบอกน้ำรีฟิล)",
        "eco_impact": "ลดขยะพลาสติกและขยะตกค้างในแหล่งน้ำ ~400 กก. ต่อรอบภารกิจ",
        "slots_status": "เปิดรับสมัครหน่วยอาสา (เหลือ 20 ที่)",
        "description": (
            "เดินสำรวจและเก็บขยะตามเส้นทางธรรมชาติ พร้อมคัดแยกขยะรีไซเคิลอย่างเป็นระบบ "
            "เพื่อคืนความใสสะอาดให้สายน้ำและระบบนิเวศ"
        ),
    },
    {
        "id": 3,
        "title": "ฟื้นฟูสวนสาธารณะ & แปรรูปเศษใบไม้เป็นปุ๋ยหมักชีวภาพ",
        "location": "สวนสาธารณะชุมชนเมืองโคราช",
        "date_str": "14 ก.พ. 2570",
        "fee_or_support": "150 บาท / คน (รวมอุปกรณ์ทำปุ๋ยและต้นไม้ฟอกอากาศขนาดเล็ก)",
        "eco_impact": "แปรรูปเศษใบไม้แห้ง ~600 กก. เป็นปุ๋ยอินทรีย์บำรุงต้นไม้ในชุมชน",
        "slots_status": "เปิดรับสมัครหน่วยอาสา (เหลือ 9 ที่)",
        "description": (
            "เปลี่ยนเศษใบไม้แห้งในเมืองให้กลายเป็นปุ๋ยหมักบำรุงดินคุณภาพสูง "
            "ช่วยเพิ่มพื้นที่ร่มเงาและรับต้นไม้เล็กกลับไปดูแลต่อที่บ้าน"
        ),
    },
    {
        "id": 4,
        "title": "ภารกิจจิตอาสาองค์กร/โรงเรียน (Clover CSR & Eco-Camp)",
        "location": "ศูนย์เรียนรู้เกษตรและป่าชุมชนภาคอีสาน",
        "date_str": "จองวันจัดภารกิจล่วงหน้า",
        "fee_or_support": "เริ่มต้น 8,500 บาท / กลุ่ม (รองรับสูงสุด 35 คน + ใบรับรองดิจิทัล)",
        "eco_impact": "สนับสนุนต้นกล้า 500 ต้น และสมทบทุนอุปกรณ์อนุรักษ์ประจำชุมชน",
        "slots_status": "เปิดจองแพ็กเกจองค์กร/โรงเรียน",
        "description": (
            "แพ็กเกจสำหรับชมรม โรงเรียน หรือองค์กรที่ต้องการจัดภารกิจจิตอาสาแบบครบวงจร "
            "พร้อมหัวหน้าหน่วยพี่เลี้ยง สรุปผลกระทบสิ่งแวดล้อม และใบรับรองชั่วโมงจิตอาสา"
        ),
    },
]

# ==========================================
# 3) จุดเด่นหรือหลักการของกลุ่มอาสา (List)
# ==========================================
highlights = [
    "มีหัวหน้าหน่วยและผู้นำชุมชนดูแลความปลอดภัยตลอดทุกภารกิจ มือใหม่ก็เข้าร่วมได้ทันที",
    "บันทึกผลกระทบเชิงบวกต่อสิ่งแวดล้อมหลังจบงาน และออกใบรับรองชั่วโมงจิตอาสาดิจิทัลได้",
    "รายได้จากค่าสมัครและแพ็กเกจองค์กรนำมาหมุนเวียนจัดซื้อกล้าไม้ ชุดอุปกรณ์อาสา และสนับสนุนชุมชน",
    "ทุกภารกิจยึดหลัก Zero Waste ใช้อุปกรณ์ซ้ำได้ ลดขยะตั้งแต่ต้นทางเพื่อโลกสีเขียวที่ยั่งยืน",
]

# ==========================================
# แม่แบบ HTML + CSS + JS ในไฟล์เดียว
# (สีสว่างสดใส + ฟอนต์น่ารัก + กระต่าย + หัวใจ/ดาวกลิตเตอร์วิบวับๆ + ปุ่มคลิกน่ารัก)
# ==========================================
BASE_TEMPLATE = """
<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{{ page_title }} | {{ info.name }}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Mali:wght@400;600;700&family=Prompt:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <style>
    :root {
      /* โทนสีสว่างสดใส: ชมพูสตรอว์เบอร์รีพาสเทล + ม่วงลาเวนเดอร์อ่อน + เขียวมิ้นต์โคลเวอร์ + ทองกลิตเตอร์ */
      --bg-1: #fff6fb;
      --bg-2: #f4efff;
      --bg-3: #eafff3;
      --card-bg: rgba(255, 255, 255, 0.92);
      --pink-bright: #ff6fa5;
      --pink-deep: #d93b78;
      --pink-soft: #ffe6f0;
      --lilac-soft: #f2e8ff;
      --mint-bright: #24b47e;
      --mint-deep: #137a54;
      --mint-soft: #e2fbf0;
      --gold-sparkle: #ffbe2e;
      --gold-warm: #e69500;
      --text-main: #2d1e36;
      --text-muted: #6c5878;
      --border-cute: #ffbed8;
      --shadow-cute: 0 10px 26px rgba(255, 111, 165, 0.16);
      --radius-card: 24px;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: "Mali", "Prompt", "Segoe UI", Tahoma, sans-serif;
      color: var(--text-main);
      line-height: 1.7;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      /* พื้นหลังสว่างสดใส + กลิตเตอร์จุดวิบวับๆ */
      background-color: var(--bg-1);
      background-image:
        radial-gradient(circle at 12% 14%, rgba(255, 111, 165, 0.24) 0%, transparent 38%),
        radial-gradient(circle at 88% 16%, rgba(36, 180, 126, 0.22) 0%, transparent 40%),
        radial-gradient(circle at 50% 85%, rgba(255, 190, 46, 0.18) 0%, transparent 42%),
        radial-gradient(circle, rgba(255, 255, 255, 0.95) 1.5px, transparent 1.5px),
        radial-gradient(circle, rgba(255, 190, 46, 0.45) 1.2px, transparent 1.2px),
        linear-gradient(135deg, var(--bg-1) 0%, var(--bg-2) 52%, var(--bg-3) 100%);
      background-size: 100% 100%, 100% 100%, 100% 100%, 34px 34px, 52px 52px, 100% 100%;
      background-position: 0 0, 0 0, 0 0, 0 0, 16px 22px, 0 0;
      animation: bgSparkleDrift 14s ease-in-out infinite alternate;
    }

    @keyframes bgSparkleDrift {
      0% { background-position: 0% 0%, 100% 0%, 50% 100%, 0 0, 16px 22px, 0 0; }
      100% { background-position: 8% 6%, 92% 8%, 48% 92%, 12px 12px, 28px 34px, 0 0; }
    }

    h1, h2, h3, .brand, .btn {
      font-family: "Mali", "Prompt", sans-serif;
    }

    .container {
      width: 92%;
      max-width: 1120px;
      margin: 0 auto;
    }

    /* หูกระต่ายน่ารักประดับหัวใจตรงกลาง */
    .bunny-ears {
      position: relative;
      display: inline-block;
      width: 34px;
      height: 22px;
      background: #ffffff;
      border: 2.5px solid var(--pink-bright);
      border-radius: 50% 50% 45% 45%;
      margin-top: 14px;
      vertical-align: middle;
      flex-shrink: 0;
      box-shadow: 0 4px 10px rgba(255, 111, 165, 0.25);
    }

    .bunny-ears::before,
    .bunny-ears::after {
      content: "";
      position: absolute;
      top: -15px;
      width: 8px;
      height: 17px;
      background: #ffffff;
      border: 2.5px solid var(--pink-bright);
      border-radius: 999px;
      box-shadow: inset 0 3px 0 2px #ffb3cf;
    }

    .bunny-ears::before {
      left: 4px;
      transform: rotate(-12deg);
    }

    .bunny-ears::after {
      right: 4px;
      transform: rotate(12deg);
    }

    .bunny-ears i {
      position: absolute;
      top: 4px;
      left: 50%;
      transform: translateX(-50%);
      font-style: normal;
      font-size: 0.7rem;
      line-height: 1;
      color: var(--pink-deep);
    }

    /* หัวใจและดาวกลิตเตอร์วิบวับๆ */
    .glitter-twinkle {
      display: inline-block;
      animation: twinkleBounce 1.7s ease-in-out infinite;
      filter: drop-shadow(0 0 6px rgba(255, 190, 46, 0.85));
    }

    .glitter-heart {
      color: var(--pink-deep);
      filter: drop-shadow(0 0 6px rgba(255, 111, 165, 0.75));
      animation: heartPulse 1.5s ease-in-out infinite;
      display: inline-block;
    }

    @keyframes twinkleBounce {
      0%, 100% { transform: scale(1) rotate(0deg); opacity: 0.85; }
      50% { transform: scale(1.25) rotate(14deg); opacity: 1; }
    }

    @keyframes heartPulse {
      0%, 100% { transform: scale(1); }
      50% { transform: scale(1.22); }
    }

    /* แถบเมนูนำทาง */
    .navbar {
      background: rgba(255, 255, 255, 0.9);
      backdrop-filter: blur(10px);
      border-bottom: 2.5px dashed var(--border-cute);
      position: sticky;
      top: 0;
      z-index: 30;
    }

    .nav-inner {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 12px 0;
      gap: 14px;
      flex-wrap: wrap;
    }

    .brand {
      text-decoration: none;
      font-size: 1.15rem;
      font-weight: 700;
      color: var(--pink-deep);
      display: flex;
      align-items: center;
      gap: 10px;
      transition: transform 0.2s ease;
    }

    .brand:hover {
      transform: scale(1.02);
    }

    .nav-links {
      list-style: none;
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
    }

    .nav-links a {
      text-decoration: none;
      color: var(--text-main);
      font-weight: 700;
      padding: 8px 18px;
      border-radius: 999px;
      border: 2px solid var(--border-cute);
      background-color: #ffffff;
      transition: all 0.2s cubic-bezier(0.34, 1.56, 0.64, 1);
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .nav-links a:hover {
      background-color: var(--pink-soft);
      color: var(--pink-deep);
      transform: translateY(-2px) scale(1.03);
      box-shadow: 0 6px 14px rgba(255, 111, 165, 0.25);
    }

    .nav-links a:active {
      transform: scale(0.94);
    }

    .nav-links a.active {
      background: linear-gradient(135deg, var(--pink-bright), var(--gold-sparkle));
      color: #ffffff;
      border-color: #ffffff;
      box-shadow: 0 6px 16px rgba(255, 111, 165, 0.35);
    }

    .main-wrap {
      flex: 1;
      padding: 32px 0 52px;
    }

    /* กรอบต้อนรับสไตล์สดใสกลิตเตอร์ */
    .hero {
      background: linear-gradient(135deg, #ff7eb3 0%, #ff9770 42%, #4cd49c 100%);
      color: #ffffff;
      border-radius: 28px;
      padding: 38px 30px;
      box-shadow: 0 14px 30px rgba(255, 111, 165, 0.25);
      margin-bottom: 32px;
      position: relative;
      overflow: hidden;
      border: 3px solid #ffffff;
      outline: 3px dashed rgba(255, 255, 255, 0.65);
      outline-offset: -8px;
    }

    .hero::after {
      content: "✦ ♥ ✦";
      position: absolute;
      right: 24px;
      bottom: 12px;
      font-size: 1.5rem;
      letter-spacing: 6px;
      color: rgba(255, 255, 255, 0.75);
      animation: twinkleBounce 2s ease-in-out infinite;
      pointer-events: none;
    }

    .badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: rgba(255, 255, 255, 0.28);
      border: 2px solid rgba(255, 255, 255, 0.75);
      padding: 5px 15px;
      border-radius: 999px;
      font-size: 0.88rem;
      font-weight: 700;
      margin-bottom: 12px;
    }

    .hero h1 {
      font-size: 1.95rem;
      margin-bottom: 8px;
      text-shadow: 0 2px 10px rgba(160, 35, 85, 0.22);
    }

    .slogan {
      font-size: 1.15rem;
      font-weight: 600;
      color: #fffdf9;
      margin-bottom: 22px;
    }

    .btn-row {
      display: flex;
      gap: 12px;
      flex-wrap: wrap;
    }

    /* ปุ่มกดน่ารักๆ ตอนชี้และตอนคลิก */
    .btn {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      text-decoration: none;
      border: none;
      cursor: pointer;
      padding: 11px 22px;
      border-radius: 999px;
      font-weight: 700;
      font-size: 0.96rem;
      transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.2s ease, filter 0.2s ease;
    }

    .btn:hover {
      transform: translateY(-3px) scale(1.04);
      box-shadow: 0 10px 20px rgba(217, 59, 120, 0.25);
      filter: brightness(1.03);
    }

    .btn:active {
      transform: translateY(1px) scale(0.92);
      box-shadow: 0 3px 8px rgba(217, 59, 120, 0.2);
    }

    .btn-white {
      background-color: #ffffff;
      color: var(--pink-deep);
      border: 2px solid #ffe0ec;
    }

    .btn-ghost {
      background-color: rgba(255, 255, 255, 0.22);
      color: #ffffff;
      border: 2px solid #ffffff;
    }

    .btn-sparkle {
      background: linear-gradient(135deg, var(--pink-bright), var(--gold-sparkle));
      color: #ffffff;
      border: 2px solid #ffffff;
      box-shadow: 0 6px 16px rgba(255, 111, 165, 0.28);
    }

    .btn-mint {
      background: linear-gradient(135deg, var(--mint-bright), #52dfa8);
      color: #ffffff;
      border: 2px solid #ffffff;
      box-shadow: 0 6px 16px rgba(36, 180, 126, 0.25);
    }

    /* ส่วนเนื้อหาและกริด */
    .section {
      margin-bottom: 34px;
    }

    .section-top {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      margin-bottom: 16px;
      gap: 12px;
      flex-wrap: wrap;
    }

    .section-top h2 {
      color: var(--pink-deep);
      font-size: 1.4rem;
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }

    .link-more {
      color: var(--pink-deep);
      font-weight: 700;
      text-decoration: none;
      background: #ffffff;
      padding: 6px 14px;
      border-radius: 999px;
      border: 1.5px solid var(--border-cute);
      transition: all 0.2s ease;
    }

    .link-more:hover {
      background: var(--pink-soft);
      transform: translateX(2px);
    }

    .stats-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 16px;
    }

    .cards-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 20px;
    }

    .two-col {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 22px;
    }

    /* กรอบการ์ดน่ารักแบบสองชั้น */
    .card {
      background: var(--card-bg);
      border: 2.5px solid #ffffff;
      outline: 2px dashed var(--border-cute);
      outline-offset: -6px;
      border-radius: var(--radius-card);
      padding: 22px;
      box-shadow: var(--shadow-cute);
      transition: transform 0.22s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.22s ease;
    }

    .card:hover {
      transform: translateY(-4px);
      box-shadow: 0 14px 30px rgba(255, 111, 165, 0.24);
    }

    .stat-card {
      text-align: center;
      background: linear-gradient(180deg, #ffffff 0%, #fff0f7 100%);
    }

    .stat-num {
      font-size: 1.7rem;
      font-weight: 700;
      color: var(--mint-deep);
      margin: 8px 0 4px;
    }

    .stat-name {
      color: var(--text-muted);
      font-size: 0.92rem;
      font-weight: 600;
    }

    .card h3 {
      color: var(--pink-deep);
      margin-bottom: 8px;
      font-size: 1.14rem;
    }

    .meta {
      color: var(--text-muted);
      font-size: 0.92rem;
      margin-bottom: 6px;
    }

    .status-tag {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      background-color: var(--lilac-soft);
      color: #6f35b5;
      border: 2px solid #dec7ff;
      border-radius: 999px;
      padding: 4px 13px;
      font-size: 0.83rem;
      font-weight: 700;
      margin-bottom: 10px;
    }

    .impact-box {
      background-color: var(--mint-soft);
      color: var(--mint-deep);
      border: 1.5px solid #9be7c6;
      border-radius: 16px;
      padding: 10px 13px;
      font-size: 0.92rem;
      margin: 10px 0 12px;
    }

    .revenue-box {
      background-color: #fff6df;
      border: 2px dashed #ffc952;
      border-radius: 18px;
      padding: 14px 16px;
      margin-top: 10px;
      color: #5e3d00;
    }

    .highlight-list {
      list-style: none;
      display: grid;
      gap: 10px;
    }

    .highlight-list li {
      background: #fff7fb;
      border: 2px solid var(--border-cute);
      padding: 10px 15px;
      border-radius: 16px;
      font-size: 0.95rem;
      font-weight: 600;
      display: flex;
      align-items: flex-start;
      gap: 8px;
    }

    /* ฟอร์มและกล่องยืนยัน */
    .form-group {
      margin-bottom: 14px;
    }

    .form-group label {
      display: block;
      font-weight: 700;
      color: var(--pink-deep);
      margin-bottom: 5px;
    }

    .form-group input,
    .form-group select,
    .form-group textarea {
      width: 100%;
      padding: 10px 15px;
      border: 2px solid var(--border-cute);
      border-radius: 16px;
      font-family: inherit;
      font-size: 0.95rem;
      background-color: #ffffff;
      color: var(--text-main);
      transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }

    .form-group input:focus,
    .form-group select:focus,
    .form-group textarea:focus {
      outline: none;
      border-color: var(--pink-bright);
      box-shadow: 0 0 0 4px rgba(255, 111, 165, 0.2);
    }

    .alert-ok {
      background-color: var(--mint-soft);
      border: 2.5px solid var(--mint-bright);
      color: var(--mint-deep);
      border-radius: var(--radius-card);
      padding: 18px 22px;
      margin-bottom: 22px;
      box-shadow: var(--shadow-cute);
    }

    /* ประกายกลิตเตอร์เล็กๆ ตอนกดคลิกหน้าเว็บ */
    .click-sparkle {
      position: fixed;
      pointer-events: none;
      font-size: 1.25rem;
      font-weight: 700;
      z-index: 9999;
      transform: translate(-50%, -50%) scale(0.5);
      animation: popSparkle 0.75s ease-out forwards;
      text-shadow: 0 0 8px rgba(255, 255, 255, 0.95);
    }

    @keyframes popSparkle {
      0% {
        opacity: 1;
        transform: translate(-50%, -50%) scale(0.5) rotate(0deg);
      }
      60% {
        opacity: 1;
        transform: translate(-50%, -95%) scale(1.25) rotate(18deg);
      }
      100% {
        opacity: 0;
        transform: translate(-50%, -135%) scale(0.8) rotate(32deg);
      }
    }

    /* ส่วนท้าย */
    .footer {
      background: linear-gradient(90deg, #ff7eb3 0%, #ffb36b 50%, #38c98e 100%);
      border-top: 3px solid #ffffff;
      color: #ffffff;
      padding: 20px 0;
      font-size: 0.92rem;
      font-weight: 600;
      text-shadow: 0 1px 4px rgba(0, 0, 0, 0.14);
    }

    .footer-inner {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }

    @media (max-width: 900px) {
      .stats-grid {
        grid-template-columns: repeat(2, 1fr);
      }
      .cards-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    @media (max-width: 600px) {
      .hero h1 {
        font-size: 1.55rem;
      }
      .stats-grid,
      .cards-grid,
      .two-col {
        grid-template-columns: 1fr;
      }
    }
  </style>
</head>
<body>
  <header class="navbar">
    <div class="container nav-inner">
      <a class="brand" href="{{ url_for('home') }}">
        <span class="bunny-ears" aria-hidden="true"><i>♥</i></span>
        <span>{{ info.name }}</span>
        <span class="glitter-twinkle" aria-hidden="true">✦</span>
      </a>
      <nav aria-label="เมนูหลัก">
        <ul class="nav-links">
          <li><a href="{{ url_for('home') }}" class="{% if active_page == 'home' %}active{% endif %}"><span class="glitter-heart">♥</span> หน้าแรก</a></li>
          <li><a href="{{ url_for('activities_page') }}" class="{% if active_page == 'activities' %}active{% endif %}"><span class="glitter-twinkle">✦</span> ภารกิจอาสา</a></li>
          <li><a href="{{ url_for('join_about_page') }}" class="{% if active_page == 'join_about' %}active{% endif %}"><span class="glitter-heart">♥</span> เกี่ยวกับหน่วย & สมัครอาสา</a></li>
        </ul>
      </nav>
    </div>
  </header>

  <main class="main-wrap">
    <div class="container">
      {% if active_page == 'home' %}
        <section class="hero">
          <span class="badge">
            <span class="glitter-twinkle">✦</span>
            <span>{{ info.category }}</span>
            <span class="glitter-heart">♥</span>
          </span>
          <h1>{{ info.name }}</h1>
          <p class="slogan">"{{ info.slogan }}"</p>
          <div class="btn-row">
            <a class="btn btn-white" href="{{ url_for('activities_page') }}">
              <span class="glitter-twinkle">✦</span>
              <span>ดูภารกิจอาสาทั้งหมด</span>
            </a>
            <a class="btn btn-ghost" href="{{ url_for('join_about_page') }}">
              <span class="glitter-heart">♥</span>
              <span>สมัครเข้าหน่วยอาสา / ติดต่อสนับสนุน</span>
            </a>
          </div>
        </section>

        <section class="section">
          <div class="section-top">
            <h2>
              <span class="glitter-twinkle">✦</span>
              <span>สถิติผลกระทบเชิงบวกต่อสิ่งแวดล้อม</span>
            </h2>
          </div>
          <div class="stats-grid">
            {% for stat in info.impact_stats %}
              <div class="card stat-card">
                <span class="bunny-ears" aria-hidden="true"><i>✦</i></span>
                <div class="stat-num">{{ stat.value }}</div>
                <div class="stat-name">{{ stat.label }}</div>
              </div>
            {% endfor %}
          </div>
        </section>

        <section class="section two-col">
          <div class="card">
            <h3><span class="glitter-twinkle">✦</span> รูปแบบการสร้างรายได้และทุนหมุนเวียน</h3>
            <p>{{ info.vision }}</p>
            <div class="revenue-box">
              <strong><span class="glitter-heart">♥</span> ช่องทางสร้างรายได้:</strong> {{ info.revenue_model }}
            </div>
          </div>

          <div class="card">
            <h3><span class="glitter-heart">♥</span> หลักการและจุดเด่นของหน่วยอาสาโคลเวอร์</h3>
            <ul class="highlight-list">
              {% for item in highlights %}
                <li><span class="glitter-twinkle">✦</span> <span>{{ item }}</span></li>
              {% endfor %}
            </ul>
          </div>
        </section>

        <section class="section">
          <div class="section-top">
            <h2><span class="glitter-heart">♥</span> ภารกิจอาสาแนะนำ</h2>
            <a class="link-more" href="{{ url_for('activities_page') }}">ดูภารกิจทั้งหมด <span class="glitter-twinkle">✦</span></a>
          </div>
          <div class="cards-grid">
            {% for act in featured_activities %}
              <article class="card">
                <span class="status-tag"><span class="glitter-twinkle">✦</span> {{ act.slots_status }}</span>
                <h3>{{ act.title }}</h3>
                <p class="meta"><strong>สถานที่:</strong> {{ act.location }}</p>
                <p class="meta"><strong>วันที่:</strong> {{ act.date_str }}</p>
                <p>{{ act.description }}</p>
                <div class="impact-box">
                  <strong><span class="glitter-heart">♥</span> ผลกระทบสิ่งแวดล้อม:</strong> {{ act.eco_impact }}
                </div>
                <p class="meta"><strong>ค่าสมัคร/สนับสนุน:</strong> {{ act.fee_or_support }}</p>
                <a class="btn btn-mint" href="{{ url_for('join_about_page') }}"><span class="glitter-heart">♥</span> รับภารกิจนี้</a>
              </article>
            {% endfor %}
          </div>
        </section>

      {% elif active_page == 'activities' %}
        <section class="section">
          <div class="section-top">
            <div>
              <h2><span class="glitter-twinkle">✦</span> รายการภารกิจอาสาและอนุรักษ์ธรรมชาติทั้งหมด</h2>
              <p class="meta">เลือกภารกิจที่ต้องการเข้าร่วม เพื่อร่วมปกป้องและฟื้นฟูธรรมชาติไปด้วยกัน</p>
            </div>
            <a class="btn btn-sparkle" href="{{ url_for('join_about_page') }}"><span class="glitter-heart">♥</span> ลงทะเบียนเข้าร่วม / สนับสนุน</a>
          </div>

          <div class="cards-grid">
            {% for act in activities %}
              <article class="card">
                <span class="status-tag"><span class="glitter-twinkle">✦</span> {{ act.slots_status }}</span>
                <h3>{{ act.title }}</h3>
                <p class="meta"><strong>รหัสภารกิจ:</strong> #{{ act.id }}</p>
                <p class="meta"><strong>สถานที่:</strong> {{ act.location }}</p>
                <p class="meta"><strong>วันที่จัด:</strong> {{ act.date_str }}</p>
                <p>{{ act.description }}</p>
                <div class="impact-box">
                  <strong><span class="glitter-heart">♥</span> ผลกระทบเชิงบวก:</strong> {{ act.eco_impact }}
                </div>
                <p class="meta"><strong>ค่าสมัคร / แพ็กเกจ:</strong> {{ act.fee_or_support }}</p>
                <a class="btn btn-mint" href="{{ url_for('join_about_page') }}"><span class="glitter-heart">♥</span> สมัครหรือสอบถามภารกิจนี้</a>
              </article>
            {% endfor %}
          </div>
        </section>

      {% elif active_page == 'join_about' %}
        {% if submitted_data %}
          <div class="alert-ok">
            <h3><span class="glitter-twinkle">✦</span> บันทึกภารกิจเรียบร้อยแล้ว! ยินดีต้อนรับสู่หน่วยอาสา {{ info.name }} <span class="glitter-heart">♥</span></h3>
            <p><strong>ผู้สมัคร / ผู้ติดต่อ:</strong> {{ submitted_data.full_name }} ({{ submitted_data.email }})</p>
            <p><strong>รูปแบบการเข้าร่วม:</strong> {{ submitted_data.role_type }}</p>
            <p><strong>ภารกิจที่สนใจ:</strong> {{ submitted_data.selected_activity }}</p>
            {% if submitted_data.message %}
              <p><strong>รายละเอียดเพิ่มเติม:</strong> {{ submitted_data.message }}</p>
            {% endif %}
          </div>
        {% endif %}

        <div class="two-col">
          <section class="card">
            <h2><span class="glitter-heart">♥</span> เกี่ยวกับ {{ info.name }}</h2>
            <p class="meta"><strong>ประเภทโครงการ:</strong> {{ info.category }}</p>
            <p class="meta"><strong>ผู้ก่อตั้ง:</strong> {{ info.founder }}</p>
            <p class="meta"><strong>ช่องทางติดต่อ:</strong> {{ info.contact_email }}</p>
            <hr style="margin: 14px 0; border: 0; border-top: 2px dashed var(--border-cute);" />
            <h3><span class="glitter-twinkle">✦</span> แนวคิดโครงการ</h3>
            <p style="margin-bottom: 12px;">{{ info.vision }}</p>
            <h3><span class="glitter-heart">♥</span> รูปแบบการสร้างรายได้</h3>
            <div class="revenue-box">{{ info.revenue_model }}</div>
          </section>

          <section class="card">
            <h2><span class="glitter-twinkle">✦</span> ฟอร์มสมัครเข้าหน่วยอาสา / ติดต่อสนับสนุน</h2>
            <p class="meta" style="margin-bottom: 14px;">กรอกข้อมูลเพื่อลงทะเบียนร่วมภารกิจหรือสอบถามแพ็กเกจ CSR</p>

            <form method="POST" action="{{ url_for('join_about_page') }}">
              <div class="form-group">
                <label for="full_name">ชื่อ-นามสกุล / ชื่อหน่วยงาน *</label>
                <input type="text" id="full_name" name="full_name" required placeholder="เช่น สุภัสสรา วิจบ หรือ ชมรมรักษ์ธรรมชาติ" />
              </div>

              <div class="form-group">
                <label for="email">อีเมลติดต่อ *</label>
                <input type="email" id="email" name="email" required placeholder="example@mail.com" />
              </div>

              <div class="form-group">
                <label for="role_type">รูปแบบการเข้าร่วม</label>
                <select id="role_type" name="role_type">
                  <option value="อาสาสมัครรายบุคคล (หน่วยโคลเวอร์)">อาสาสมัครรายบุคคล (หน่วยโคลเวอร์)</option>
                  <option value="กลุ่มนักเรียน/นักศึกษา/ชมรม">กลุ่มนักเรียน/นักศึกษา/ชมรม</option>
                  <option value="องค์กร/บริษัท (แพ็กเกจ CSR)">องค์กร/บริษัท (แพ็กเกจ CSR)</option>
                  <option value="ผู้สนับสนุนอุปกรณ์/ต้นกล้า">ผู้สนับสนุนอุปกรณ์/ต้นกล้า</option>
                </select>
              </div>

              <div class="form-group">
                <label for="selected_activity">เลือกภารกิจที่สนใจ</label>
                <select id="selected_activity" name="selected_activity">
                  {% for act in activities %}
                    <option value="{{ act.title }} ({{ act.date_str }})">{{ act.title }} — {{ act.date_str }}</option>
                  {% endfor %}
                </select>
              </div>

              <div class="form-group">
                <label for="message">ข้อความหรือรายละเอียดเพิ่มเติม</label>
                <textarea id="message" name="message" rows="3" placeholder="ระบุจำนวนผู้เข้าร่วม หรือสิ่งที่ต้องการสอบถาม"></textarea>
              </div>

              <button type="submit" class="btn btn-sparkle"><span class="glitter-heart">♥</span> ยืนยันการลงทะเบียนภารกิจ <span class="glitter-twinkle">✦</span></button>
            </form>
          </section>
        </div>
      {% endif %}
    </div>
  </main>

  <footer class="footer">
    <div class="container footer-inner">
      <div>
        <strong><span class="glitter-twinkle">✦</span> {{ info.name }}</strong> — {{ info.slogan }}<br />
        <span>ผู้ก่อตั้ง: {{ info.founder }}</span>
      </div>
      <div>
        <span><span class="glitter-heart">♥</span> ติดต่อ: {{ info.contact_email }}</span>
      </div>
    </div>
  </footer>

  <!-- เอฟเฟกต์หัวใจและดาวกลิตเตอร์วิบวับๆ ตอนกดคลิกบนหน้าเว็บ -->
  <script>
    (function () {
      const symbols = ["♥", "✦", "✧", "♡", "✿"];
      const colors = ["#ff4d8d", "#ffae00", "#18a974", "#9b5de5", "#ff75a0"];

      document.addEventListener("click", function (e) {
        const el = document.createElement("span");
        el.className = "click-sparkle";
        el.textContent = symbols[Math.floor(Math.random() * symbols.length)];
        el.style.left = e.clientX + "px";
        el.style.top = e.clientY + "px";
        el.style.color = colors[Math.floor(Math.random() * colors.length)];
        document.body.appendChild(el);

        setTimeout(function () {
          el.remove();
        }, 760);
      });
    })();
  </script>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(
        BASE_TEMPLATE,
        page_title="หน้าแรก",
        active_page="home",
        info=platform_info,
        highlights=highlights,
        featured_activities=activities[:3],
    )


@app.route("/activities")
def activities_page():
    return render_template_string(
        BASE_TEMPLATE,
        page_title="ภารกิจอาสาทั้งหมด",
        active_page="activities",
        info=platform_info,
        activities=activities,
    )


@app.route("/join-about", methods=["GET", "POST"])
def join_about_page():
    submitted_data = None
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip()
        if full_name and email:
            submitted_data = {
                "full_name": full_name,
                "email": email,
                "role_type": request.form.get("role_type", "").strip(),
                "selected_activity": request.form.get("selected_activity", "").strip(),
                "message": request.form.get("message", "").strip(),
            }

    return render_template_string(
        BASE_TEMPLATE,
        page_title="เกี่ยวกับหน่วยและสมัครอาสา",
        active_page="join_about",
        info=platform_info,
        activities=activities,
        submitted_data=submitted_data,
    )


if __name__ == "__main__":
    app.run(debug=True)