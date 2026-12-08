from flask import Flask, render_template_string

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
    font-family: "Saraban", "Tahoma",  "sans-serif";
    color: #000000;
    line-height: 1.6;
}

/* เมนูด้านบน */
nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: #ff9696;
    padding: 1rem 2rem;
    position: sticky;
    top: 0;
    z-index: 1000;
}
nav .logo {
    font-size: 1.5rem;
    font-weight: bold;
    color: #6200ff;
}
nav a {
    color: #203015;
    text-decoration: none;
    margin-left: 1rem;
}
nav a:hover {
    color: #d60a0a;
}

/* ส่วนหัว */
.hero {
    background: linear-gradient(135deg, #3d0af5, #00fad0);
    color: #fff;
    text-align: center;
    padding: 100px 20px;
}
.hero h1 {
    font-size: 2.5rem;
    margin-bottom: 10px;
}
.hero a {
    display: inline-block;
    margin-top: 20px;
    padding: 12px 30px;
    background-color: #ffffff;
    color: #6200ff;
    text-decoration: none;
    border-radius: 30px;
}

/* เนื้อหาแต่ละส่วน */
section {
    max-width: 960px;
    margin: 0 auto;
    padding: 60px 20px;
}
section h2 {
    font-size: center;
    margin-bottom: 3%;
    color: #6200ff;
}

/* การ์ด */
.cards {
    display: flex;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 20px;
}
.card {
    background-color: #b3abab;
    padding: 24px;
    border-radius: 12px;
    box-shadow: 0 4px 8px rgba(10, 30, 214, 0.1);
}
.card h3 {
    margin-bottom: 10px;
    color: #1c78ad;
}

/* ส่วนท้าย */
footer {
    background-color: #4c0edb;
    color: #ffffff;
    text-align: center;
    padding: 24px 0;
}

</style>

<body>
    
ื<nav>
    <span class="logo">{{ web_name }}</span>
    <div class="">
        <a href="#home">หน้าแรก</a>
        <a href="#about">เกี่ยวกับเรา</a>
        <a href="#services">บริการ</a>
        <a href="#contact">ติดต่อเรา</a>
    </div>
</nav>

<div class="hero" id="home">
    <h1>ยินดีต้อนรับสู่{{ web_name }}</h1>
    <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Porro sit neque libero error fuga necessitatibus ut ducimus veritatis aliquam omnis totam, praesentium aperiam, exercitationem in repellendus perspiciatis. Tempora, perferendis vel!</p>
    <a href="#services">ดูบริการของเรา</a>
</div>

<section id="services">
    <h2>บริการของเรา</h2>
    <div class="cards">
        <div class="card">
            <h3>ข้อความยินดีต้อนรับ</h3>
            <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Porro sit neque libero error fuga necessitatibus ut ducimus veritatis aliquam omnis totam, praesentium aperiam, exercitationem in repellendus perspiciatis. Tempora, perferendis vel!</p>
        </div>
    </div>
</section>

<section id="contact">
    <h2>ติดต่อเรา</h2>
    <p>อีเมล</p>
</section>

<footer>
    <p>&copy; 2023 Film shop. All rights reserved.</p>
</footer>

</body>
</html>

"""

@app.route("/")
def index():
    course = [
        {"title": "Python" "เบื่องต้น" , "desc": "ค่าขายไปด้วยกัน"}
    ]
    return render_template_string(
        PAGE, 
        web_name="Film shop",
        slogan="ทำการขายไปด้วยกันตั้งแต่ศูนย์"
        course=course,
        email="oza07630@gmail.com"
    )

if __name__ == "__main__":
    app.run(debug=True)
