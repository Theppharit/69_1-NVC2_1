from flask import Flask, render_template_string, abort
app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ web_name }}</title>
</head>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}
html {
    scroll-behavior: smooth;
}
body {
    font-family: Saraban, Tahoma, sans-serif;
    color: #2F3E46;
    background-color: #F6F4EF;
    line-height: 1.6;
}
nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: #155ecc;
    padding: 1rem 2rem;
    position: sticky;
    top: 0;
    z-index: 1000;
}
nav .logo {
    color: #fff;
    font-size: 1.2rem;
    font-weight: bold;
}
nav a {
    color: #fff;
    text-decoration: none;  
    margin-left: 1rem;
}
nav a:hover {
    color: #84A98C;
}
/* ส่วนหัวข้อใหญ่ */
.hero {
    background: linear-gradient(135deg, #881212, #84A98C);
    color: #5015d8;
    padding: 100px 20px;
    text-align: center;
}
.hero h1 {
    font-size: 2.5rem;
    margin-bottom: 10px;
}

.hero a {
    display: inline-block;
    margin-top: 24px;
    padding: 12px 28px;
    background-color: #d60e62;
    color: #fff;
    text-decoration: none;
    font-weight: bold;
    border-radius: 30px;
}
section {
    max-width: 960px;
    margin: 0 auto;
    padding: 60px 20px;
}
section h2 {
    margin-bottom: 30px;
    color: #4f5235;
    text-align: center;
}
/* การ์ด */
.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 20px;
}
.card {
    background-color: #fff;
    padding: 24px;
    border-radius: 12px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}
.card h3 {
    margin-bottom: 8px;
    color: #f0720b;
}
/* ส่วนท้าย */
footer {
    background-color: #f3013d;
    color: #fff;
    text-align: center;
    padding: 24px;
}

.hero{
    background: linear-gradient(135deg, #28dd7a 0%, #a46fd4 100%);
    color: #ffffff;
    padding: 100px 20px;
    text-align: center;
}
.hero h1 {
    font-size: 2.5rem;
    margin-bottom: 20px;
}
.hero a{
    display: inline-block;
    margin-top: 20px;
    padding: 10px 20px;
    background-color: #ffffff;
    color: #000000;
    text-decoration: none;
    font-weight: bold;
    border-radius: 5px;
}

/* เนื้อหาเเค่ละส่วน */
section {
    max-width: 800px;
    margin: 50px auto;
    padding: 20px;
}

section h2 {
    text-align: center;
    margin-bottom: 20px;
    color: #0d47a1;
}
.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
}

.card {
    background-color: #0d9c9c;
    padding: 20px;
    border-radius: 10px;
   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
   
}
.card h3 {
    margin-bottom: 10px;
    color: #000000;
}

footer {
    background-color: #005be4;
    color: #ffffff;
    text-align: center;
    padding: 20px 0;
}
</style>

<body>

<nav><span class="logo">{{ web_name }}</span>
<div class="">
    <a href="home">หน้าแรก</a>
    <a href="about">เกี่ยวกับเรา</a>
    <a href="service">บริการ</a>
    <a href="contact">ติดต่อเรา</a>
</div>
ื</nav>

<div class="hero" id="home">
    <h1>ยินดีต้อนรับสู่ {{ web_name }}</h1>
    <p>{{ slogan }}</p>
    <a href="#service">ดูบริการของเรา</a>
</div>

<section id="service">
    <h2>บริการของเรา</h2>
    <div class="cards">
    {% for c in courses %}
        <div class="card">
            <h3>{{ c.title }}</h3>
            <p class="lorem">{{ c.desc }}</p>
        </div>
    {% endfor %}
    </div>
</section>

<section id="contact">
    <h2>ติดต่อเรา</h2>
    <p>อีเมล: {{ email }}</p>
</section>

<footer>
    <p>&copy; 2026 {{ web_name }} pongphiphat 68219100033</p>
</footer>


</body>
</html>
"""
@app.route("/")
def index():
    courses = [
        {"title": "python เบื้องต้น","desc": " เรียนพื้นฐานไปด้วยกัน."},
        {"title": "JavaScript เบื้องต้น","desc": " มาเรียนด้วยกัน."},
        {"title": "C## เบื้องต้น","desc": " มาเรียนด้วยกัน."},
        {"title": "C## เบื้องต้น","desc": " มาเรียนด้วยกัน."}
        
    ]
    return render_template_string(
                                PAGE,
        web_name="ห้องเรียนของนาย เบิร์ด",
        slogan="เรียนรู้การเขียนโปรเเกรมจากศูนย์ ",
        courses=courses,
        email="pongphiphatyy@gmail.com"
    )
if __name__ == "__main__":
    app.run(debug=True)