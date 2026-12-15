import re
from flask import Flask, render_template, request

app = Flask(__name__)

# ข้อมูลที่เดิมเขียนไว้ใน JavaScript ย้ายมาเก็บฝั่ง Python
MATERIALS = [
    {"n": "ขวดพลาสติก PET",   "c": "var(--blue)",   "p": 3,   "co": 1.5, "t": "ล้าง ถอดฝาและฉลาก"},
    {"n": "กระป๋องอลูมิเนียม", "c": "var(--yellow)", "p": 12,  "co": 9,   "t": "เทน้ำออก บีบให้แบน"},
    {"n": "แก้วและขวดแก้ว",    "c": "var(--green)",  "p": 1,   "co": 0.3, "t": "ล้างสะอาด ไม่ปนแก้วแตก"},
    {"n": "กระดาษและกล่อง",    "c": "var(--red)",    "p": 1.5, "co": 1.0, "t": "พับแบน เก็บให้แห้ง"},
]

REWARDS = [
    {"n": "ส่วนลดกาแฟ", "p": 20},
    {"n": "กล้าไม้ 1 ต้น", "p": 30},
    {"n": "ถุงผ้า", "p": 60},
    {"n": "คูปองรีฟิล", "p": 100},
    {"n": "ชุดปลูกผัก", "p": 250},
]

AREAS = ["ปทุมวัน", "บางรัก", "จตุจักร", "วัฒนา", "ห้วยขวาง", "เขตอื่นๆ"]

SIGNUPS = []  # เก็บในหน่วยความจำเพื่อสาธิต (งานจริงใช้ฐานข้อมูล เช่น SQLite)


@app.route("/")
def index():
    return render_template("index.html", materials=MATERIALS,
                           rewards=REWARDS, areas=AREAS)


@app.route("/join", methods=["POST"])
def join():
    name = request.form.get("name", "").strip()
    tel = re.sub(r"\D", "", request.form.get("tel", ""))
    area = request.form.get("area", "")

    error = None
    if not name:
        error = "กรอกชื่อก่อนส่ง"
    elif not re.fullmatch(r"0\d{8,9}", tel):
        error = "เบอร์โทรต้องขึ้นต้นด้วย 0 และมี 9 ถึง 10 หลัก"
    elif area not in AREAS:
        error = "เลือกเขตที่อยู่อาศัย"

    if error is None:
        SIGNUPS.append({"name": name, "tel": tel, "area": area})

    return render_template("index.html", materials=MATERIALS,
                           rewards=REWARDS, areas=AREAS,
                           error=error, success_name=name if not error else None,
                           success_area=area)


if __name__ == "__main__":
    app.run(debug=True)


<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8">
<title>วนกลับ | แลกขยะเป็นแต้ม</title>
<meta name="claude:search" content="เว็บไซต์ธุรกิจเพื่อสิ่งแวดล้อมชื่อ วนกลับ ที่รับขยะรีไซเคิลจากครัวเรือนในกรุงเทพฯ แล้วให้แต้มไปแลกของรางวัล มีเครื่องคำนวณแต้มและคาร์บอนที่ลดได้ ตารางอัตรารับซื้อ โมเดลรายได้ และแบบฟอร์มสมัครรอบรับขยะ ดีไซน์แบ่งสีตามถังรีไซเคิล คล้ายแอปแต้มสะสมหรือบริการรับซื้อของเก่า">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Mitr:wght@400;500;600&family=IBM+Plex+Sans+Thai+Looped:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#F1F4F0; --surface:#FFFFFF; --ink:#10242B; --muted:#4E6168; --line:#D3DCD6;
  --blue:#2457C5; --yellow:#F2C230; --green:#1F8A4C; --red:#D4452F; --accent:#1F8A4C; --on-accent:#FFFFFF;
  --hero:#10242B; --on-hero:#F1F4F0;
  box-sizing:border-box; padding-top:env(safe-area-inset-top,0px); padding-bottom:env(safe-area-inset-bottom,0px);
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --bg:#0C1A1F; --surface:#142A31; --ink:#E9F0EC; --muted:#9DB1B8; --line:#26414A;
    --blue:#6F9BFF; --yellow:#F2C230; --green:#4FCB85; --red:#FF8A73; --accent:#4FCB85; --on-accent:#0C1A1F;
    --hero:#07120F; --on-hero:#E9F0EC; color-scheme:dark;
  }
}
:root[data-theme="dark"]{
  --bg:#0C1A1F; --surface:#142A31; --ink:#E9F0EC; --muted:#9DB1B8; --line:#26414A;
  --blue:#6F9BFF; --yellow:#F2C230; --green:#4FCB85; --red:#FF8A73; --accent:#4FCB85; --on-accent:#0C1A1F;
  --hero:#07120F; --on-hero:#E9F0EC; color-scheme:dark;
}
html{scroll-padding-top:env(safe-area-inset-top,0px);scroll-behavior:smooth}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"IBM Plex Sans Thai Looped","Noto Sans Thai",system-ui,sans-serif;line-height:1.75;font-size:17px}
h1,h2,h3{font-family:Mitr,"Noto Sans Thai",system-ui,sans-serif;font-weight:500;line-height:1.3;margin:0}
h2{font-size:clamp(26px,4vw,38px);margin-bottom:12px}
h3{font-size:20px}
p{margin:0 0 12px}
a{color:inherit}
:focus-visible{outline:3px solid var(--blue);outline-offset:2px}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
section{padding:72px 0}
.lead{color:var(--muted);max-width:60ch}
nav{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--bg);border-bottom:1px solid var(--line)}
nav .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;height:58px}
.logo{font-family:Mitr,sans-serif;font-size:22px;text-decoration:none;display:flex;gap:8px;align-items:center}
.logo i{display:inline-flex;gap:3px}
.logo i b{width:9px;height:9px;border-radius:50%;display:block}
nav ul{display:flex;gap:22px;list-style:none;margin:0;padding:0;font-size:15px}
nav ul a{text-decoration:none;color:var(--muted)}
nav ul a:hover{color:var(--ink)}
@media(max-width:700px){nav ul{display:none}}
.btn{display:inline-block;background:var(--accent);color:var(--on-accent);border:0;border-radius:10px;padding:12px 22px;font:inherit;font-weight:600;cursor:pointer;text-decoration:none}
.btn.alt{background:transparent;color:inherit;border:2px solid currentColor}

/* hero */
.hero{background:var(--hero);color:var(--on-hero);padding:64px 0}
.hero .wrap{display:grid;grid-template-columns:1.05fr 1fr;gap:40px;align-items:center}
@media(max-width:860px){.hero .wrap{grid-template-columns:1fr}}
.hero h1{font-size:clamp(34px,6vw,58px)}
.hero p{color:color-mix(in srgb,var(--on-hero) 78%,transparent);max-width:46ch;margin:18px 0 26px}
.hero .btn{background:var(--yellow);color:#10242B}
.calc{background:var(--surface);color:var(--ink);border-radius:16px;padding:24px}
.calc h3{margin-bottom:4px}
.calc small{color:var(--muted)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0}
.chip{border:2px solid var(--line);background:transparent;color:var(--ink);border-radius:999px;padding:6px 14px;font:inherit;font-size:15px;cursor:pointer;display:flex;align-items:center;gap:8px}
.chip span{width:12px;height:12px;border-radius:50%;display:block}
.chip[aria-pressed="true"]{border-color:var(--ink);background:var(--ink);color:var(--bg)}
.calc label{display:flex;justify-content:space-between;font-weight:500}
input[type=range]{width:100%;accent-color:var(--accent);margin:8px 0 16px}
.out{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.out div{background:var(--bg);border-radius:12px;padding:14px}
.out strong{display:block;font-family:Mitr,sans-serif;font-size:30px;font-weight:500;line-height:1.2}
.out small{display:block}
.reward-hint{margin-top:14px;font-size:15px;color:var(--muted);min-height:26px}

/* steps */
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:32px;counter-reset:s;padding:0;list-style:none}
@media(max-width:800px){.steps{grid-template-columns:1fr}}
.steps li{counter-increment:s;border-top:4px solid var(--ink);padding-top:14px}
.steps li:nth-child(1){border-color:var(--blue)}
.steps li:nth-child(2){border-color:var(--yellow)}
.steps li:nth-child(3){border-color:var(--green)}
.steps li::before{content:counter(s);font-family:Mitr,sans-serif;font-size:34px;color:var(--muted);display:block;line-height:1.2}
.steps p{color:var(--muted)}

/* rates */
.tablebox{overflow-x:auto;margin-top:24px;background:var(--surface);border-radius:14px;border:1px solid var(--line)}
table{border-collapse:collapse;width:100%;min-width:520px}
th,td{text-align:left;padding:14px 18px;border-bottom:1px solid var(--line)}
tr:last-child td{border-bottom:0}
th{font-weight:600;color:var(--muted);font-size:15px}
td .dot{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:10px;vertical-align:middle}
.note{font-size:14px;color:var(--muted);margin-top:12px}

/* rewards + model */
.two{display:grid;grid-template-columns:1fr 1fr;gap:40px}
@media(max-width:800px){.two{grid-template-columns:1fr}}
.rewards{list-style:none;padding:0;margin:20px 0 0}
.rewards li{display:flex;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px solid var(--line)}
.rewards b{font-family:Mitr,sans-serif;font-weight:500}
.model{margin-top:20px;display:grid;gap:14px}
.model div{background:var(--surface);border:1px solid var(--line);border-left:6px solid var(--blue);border-radius:10px;padding:14px 18px}
.model div:nth-child(2){border-left-color:var(--yellow)}
.model div:nth-child(3){border-left-color:var(--green)}
.model h3{font-size:18px;margin-bottom:2px}
.model p{margin:0;color:var(--muted);font-size:15.5px}

/* impact */
.impact{background:var(--hero);color:var(--on-hero)}
.goals{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:28px}
@media(max-width:800px){.goals{grid-template-columns:1fr}}
.goals div{border-top:1px solid color-mix(in srgb,var(--on-hero) 30%,transparent);padding-top:14px}
.goals strong{font-family:Mitr,sans-serif;font-size:38px;font-weight:500;display:block;line-height:1.2}
.goals span{color:color-mix(in srgb,var(--on-hero) 75%,transparent);font-size:15.5px}
.impact .note{color:color-mix(in srgb,var(--on-hero) 65%,transparent)}

/* form */
form{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:24px;display:grid;gap:14px}
form label{display:grid;gap:4px;font-weight:500;font-size:15.5px}
input[type=text],input[type=tel],select{font:inherit;padding:11px 12px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink)}
.ok{display:none;background:var(--bg);border-left:6px solid var(--green);padding:14px 18px;border-radius:8px}
.err{color:var(--red);font-size:14.5px;min-height:20px;margin:0}
footer{border-top:1px solid var(--line);padding:28px 0;color:var(--muted);font-size:14.5px}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style>
</head>
<body>
<nav>
  <div class="wrap">
    <a class="logo" href="#top"><i aria-hidden="true"><b style="background:var(--blue)"></b><b style="background:var(--yellow)"></b><b style="background:var(--green)"></b></i>วนกลับ</a>
    <ul>
      <li><a href="#how">วิธีทำงาน</a></li>
      <li><a href="#rates">อัตรารับซื้อ</a></li>
      <li><a href="#rewards">ของรางวัล</a></li>
      <li><a href="#impact">ผลลัพธ์</a></li>
    </ul>
    <a class="btn" href="#join" style="padding:8px 16px">สมัครรอบรับขยะ</a>
  </div>
</nav>

<header class="hero" id="top">
  <div class="wrap">
    <div>
      <h1>ขยะที่แยกไว้ ควรได้อะไรกลับคืน</h1>
      <p>วนกลับรับขยะรีไซเคิลถึงหน้าบ้านในกรุงเทพฯ ชั่งน้ำหนักให้ดูทันที แปลงเป็นแต้ม และส่งต่อให้โรงงานรีไซเคิลที่ตรวจสอบได้ ลองคำนวณแต้มของคุณได้เลย</p>
      <a class="btn" href="#join">จองรอบรับครั้งแรก</a>
    </div>
    <div class="calc" aria-labelledby="calc-title">
      <h3 id="calc-title">คำนวณแต้มของคุณ</h3>
      <small>เลือกประเภทขยะที่แยกไว้ แล้วเลื่อนใส่น้ำหนัก</small>
      <div class="chips" id="chips" role="group" aria-label="ประเภทขยะ"></div>
      <label for="kg"><span>น้ำหนัก</span><span><output id="kgOut">5</output> กก.</span></label>
      <input type="range" id="kg" min="1" max="30" value="5">
      <div class="out" aria-live="polite">
        <div><strong id="pts">0</strong><small>แต้มที่ได้</small></div>
        <div><strong id="co2">0</strong><small>กก.CO₂e ที่ลดได้ (ประมาณ)</small></div>
      </div>
      <p class="reward-hint" id="hint"></p>
    </div>
  </div>
</header>

<section id="how">
  <div class="wrap">
    <h2>สามขั้นตอน ไม่ต้องไปจุดรับเอง</h2>
    <p class="lead">แยกขยะที่บ้านตามประเภท ล้างให้สะอาดพอสมควร แล้วปล่อยให้เราจัดการต่อ</p>
    <ol class="steps">
      <li><h3>จองรอบรับ</h3><p>เลือกวันและช่วงเวลาที่สะดวกในแอปหรือเว็บ รับขั้นต่ำ 3 กก. ต่อรอบ</p></li>
      <li><h3>ชั่งต่อหน้า</h3><p>พนักงานชั่งแยกประเภทที่หน้าบ้าน แต้มเข้าบัญชีสมาชิกทันที พร้อมใบสรุปน้ำหนัก</p></li>
      <li><h3>แลกของรางวัล</h3><p>ใช้แต้มแลกส่วนลดจากร้านพันธมิตร กล้าไม้ หรือบริจาคแต้มให้โครงการปลูกป่า</p></li>
    </ol>
  </div>
</section>

<section id="rates" style="background:var(--bg);padding-top:0">
  <div class="wrap">
    <h2>อัตรารับซื้อและแต้ม</h2>
    <p class="lead">1 แต้มมีมูลค่าราว 1 บาทเมื่อแลกกับร้านพันธมิตร อัตราอาจปรับตามราคารับซื้อวัสดุในตลาด</p>
    <div class="tablebox">
      <table>
        <thead><tr><th>ประเภท</th><th>แต้มต่อ กก.</th><th>CO₂e ที่ลดได้ต่อ กก. (ประมาณ)</th><th>ข้อควรเตรียม</th></tr></thead>
        <tbody id="rows"></tbody>
      </table>
    </div>
    <p class="note">ค่าคาร์บอนเป็นตัวเลขประมาณเพื่อการเรียนรู้ ธุรกิจจริงต้องอ้างอิงค่าสัมประสิทธิ์จากแหล่งที่เผยแพร่ เช่น องค์การบริหารจัดการก๊าซเรือนกระจก (อบก.)</p>
  </div>
</section>

<section id="rewards" style="padding-top:0">
  <div class="wrap two">
    <div>
      <h2>แต้มแลกอะไรได้บ้าง</h2>
      <p class="lead">ของรางวัลเลือกจากสิ่งที่คนแยกขยะใช้จริงทุกวัน และบางส่วนช่วยต่อยอดผลกระทบ</p>
      <ul class="rewards">
        <li><span>ส่วนลดกาแฟแก้วส่วนตัว</span><b>20 แต้ม</b></li>
        <li><span>กล้าไม้พื้นเมือง 1 ต้น (ปลูกให้)</span><b>30 แต้ม</b></li>
        <li><span>ถุงผ้าจากผ้าเหลือใช้</span><b>60 แต้ม</b></li>
        <li><span>คูปองร้านรีฟิลน้ำยาซักผ้า</span><b>100 แต้ม</b></li>
        <li><span>ชุดปลูกผักในกระถาง</span><b>250 แต้ม</b></li>
      </ul>
    </div>
    <div>
      <h2>เราหารายได้อย่างไร</h2>
      <p class="lead">บริการรับถึงบ้านมีต้นทุน เราจึงออกแบบรายได้ให้ผู้ใช้ไม่ต้องจ่ายเงินสด</p>
      <div class="model">
        <div><h3>ขายวัสดุคัดแยกแล้ว</h3><p>ขวด PET กระป๋อง และกระดาษที่แยกสะอาด ขายให้โรงรีไซเคิลได้ราคาดีกว่าขยะรวม</p></div>
        <div><h3>แพ็กเกจองค์กร</h3><p>ออฟฟิศและคอนโดจ่ายรายเดือนเพื่อรับขยะประจำ พร้อมรายงานน้ำหนักสำหรับ ESG</p></div>
        <div><h3>ร้านพันธมิตร</h3><p>ร้านที่รับแต้มจ่ายค่าธรรมเนียมต่อการแลก และได้ลูกค้าที่ใส่ใจสิ่งแวดล้อม</p></div>
      </div>
    </div>
  </div>
</section>

<section class="impact" id="impact">
  <div class="wrap">
    <h2>เป้าหมายผลกระทบปีแรก</h2>
    <p class="lead" style="color:color-mix(in srgb,var(--on-hero) 75%,transparent)">เราจะรายงานตัวเลขจริงทุกไตรมาส ตัวเลขด้านล่างคือเป้าหมายตามแผนธุรกิจ</p>
    <div class="goals">
      <div><strong>1,000 ครัวเรือน</strong><span>สมาชิกที่แยกขยะสม่ำเสมอ</span></div>
      <div><strong>60 ตัน</strong><span>วัสดุรีไซเคิลที่ส่งกลับเข้าระบบ แทนการฝังกลบ</span></div>
      <div><strong>2,000 ต้น</strong><span>กล้าไม้ที่ปลูกจากการแลกแต้มและแต้มบริจาค</span></div>
    </div>
    <p class="note">เป้าหมายสมมติเพื่อประกอบโครงงานเว็บไซต์ ยังไม่ใช่ผลที่เกิดขึ้นจริง</p>
  </div>
</section>

<section id="join">
  <div class="wrap two">
    <div>
      <h2>สมัครรอบรับขยะ</h2>
      <p class="lead">กรอกข้อมูลสั้นๆ ทีมงานจะติดต่อกลับภายใน 2 วันทำการเพื่อยืนยันวันรับ</p>
      <p>ช่วงเปิดให้บริการ: จันทร์ถึงเสาร์ 09:00 ถึง 17:00</p>
    </div>
    <div>
      <form id="form" novalidate>
        <label>ชื่อ<input type="text" id="name" autocomplete="name"></label>
        <label>เบอร์โทร<input type="tel" id="tel" autocomplete="tel" placeholder="08x xxx xxxx"></label>
        <label>เขตที่อยู่อาศัย
          <select id="area">
            <option value="">เลือกเขต</option>
            <option>ปทุมวัน</option><option>บางรัก</option><option>จตุจักร</option><option>วัฒนา</option><option>ห้วยขวาง</option><option>เขตอื่นๆ</option>
          </select>
        </label>
        <p class="err" id="err" role="alert"></p>
        <button class="btn" type="submit">ส่งข้อมูลสมัคร</button>
      </form>
      <div class="ok" id="ok" role="status"></div>
    </div>
  </div>
</section>

<footer>
  <div class="wrap">วนกลับ: ธุรกิจตัวอย่างเพื่อการเรียนการสอน ข้อมูลที่กรอกในแบบฟอร์มจะไม่ถูกส่งหรือจัดเก็บที่ใด</div>
</footer>

<script>
const M=[
  {n:"ขวดพลาสติก PET",c:"var(--blue)",p:3,co:1.5,t:"ล้าง ถอดฝาและฉลาก"},
  {n:"กระป๋องอลูมิเนียม",c:"var(--yellow)",p:12,co:9,t:"เทน้ำออก บีบให้แบน"},
  {n:"แก้วและขวดแก้ว",c:"var(--green)",p:1,co:0.3,t:"ล้างสะอาด ไม่ปนแก้วแตก"},
  {n:"กระดาษและกล่อง",c:"var(--red)",p:1.5,co:1.0,t:"พับแบน เก็บให้แห้ง"}
];
const R=[
  {n:"ส่วนลดกาแฟ",p:20},{n:"กล้าไม้ 1 ต้น",p:30},{n:"ถุงผ้า",p:60},{n:"คูปองรีฟิล",p:100},{n:"ชุดปลูกผัก",p:250}
];
let cur=1;
const $=id=>document.getElementById(id);
$("rows").innerHTML=M.map(m=>`<tr><td><span class="dot" style="background:${m.c}"></span>${m.n}</td><td>${m.p}</td><td>${m.co}</td><td>${m.t}</td></tr>`).join("");
function drawChips(){
  $("chips").innerHTML=M.map((m,i)=>`<button type="button" class="chip" data-i="${i}" aria-pressed="${i===cur}"><span style="background:${m.c}"></span>${m.n}</button>`).join("");
}
function calc(){
  const kg=+$("kg").value, m=M[cur];
  const pts=Math.round(kg*m.p), co=(kg*m.co).toFixed(1);
  $("kgOut").textContent=kg; $("pts").textContent=pts; $("co2").textContent=co;
  const got=R.filter(r=>r.p<=pts).pop();
  const next=R.find(r=>r.p>pts);
  $("hint").textContent=got?`แลก${got.n}ได้แล้ว`+(next?` และอีก ${next.p-pts} แต้มจะแลก${next.n}ได้`:""):`อีก ${R[0].p-pts} แต้มจะแลก${R[0].n}ได้`;
}
$("chips").addEventListener("click",e=>{
  const b=e.target.closest("button"); if(!b)return;
  cur=+b.dataset.i; drawChips(); calc();
});
$("kg").addEventListener("input",calc);
drawChips(); calc();

$("form").addEventListener("submit",e=>{
  e.preventDefault();
  const n=$("name").value.trim(), t=$("tel").value.replace(/\D/g,""), a=$("area").value;
  const err=$("err");
  if(!n){err.textContent="กรอกชื่อก่อนส่ง";return}
  if(!/^0\d{8,9}$/.test(t)){err.textContent="เบอร์โทรต้องขึ้นต้นด้วย 0 และมี 9 ถึง 10 หลัก";return}
  if(!a){err.textContent="เลือกเขตที่อยู่อาศัย";return}
  err.textContent="";
  $("form").style.display="none";
  const ok=$("ok"); ok.style.display="block";
  ok.textContent=`ขอบคุณคุณ${n} เราบันทึกคำขอรอบรับขยะเขต${a}แล้ว ทีมงานจะโทรยืนยันภายใน 2 วันทำการ`;
});
</script>
</body>

</html>