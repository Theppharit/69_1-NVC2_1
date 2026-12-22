from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """


<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title> {{web_name}}</title>
</head>

<style>
*{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}
html {
    scroll-behavior: smooth;
}
body {
    font-family: "Saraban", "Tahoma" , sans-serif;
    color: #140202;
    line-height: 1.6;
}

/* เมนูด้านบน */
nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: #f75555;
    padding: 1rem 2rem;
    position: sticky;
    top: 0;
    z-index: 1000;
}
nav .logo {
    color: #5b0e0e;
    font-size: 1.5rem;
    font-weight: bold;
}
nav a {
    color: #010000;
    text-decoration: none;
    margin-left: 1rem;
}
nav a:hover {
    color: #f80000;
}

/* ส่วน หัวข้อใหญ่ */
.hero {
    background: linear-gradient(135deg, #8d3f3f, #f75555);
    color: #1e0606;
    text-align: center;
    padding: 100px 20px;
}
.hero h1 {
    font-size: 2.5rem;
    margin-bottom: 10px;
}
.hero a {
    display: inline-block;
    margin-top: 24px;
    padding: 12px 28px;
    background-color: #a21e1e;
    color: #020000;
    text-decoration: none;
    font-weight: bold;
    border-radius: 30px;
}
/* เนื้อหาเเต่ละส่วน */
section {
    max-width: 960px;
    margin: 0 auto;
    padding: 60px 20px;
}

section h2 {
    text-align: center;
    margin-bottom: 30px;
    color: #5b0e0e;
}

/* การ์ดบริการ */
.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 20px;

}

.card {
    background-color: #dc5b5b;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}
.card h3 {
    margin-bottom: 10px;
    color: #5b0e0e;
}

/* ส่วนท้าย */
footer {
    background-color: #f75555;
    color: #1e0606;
    text-align: center;
    padding: 24px;
}

</style>

 <body>

    <nav>
        <span class="logo">{{web_name}}</span>
        <div class="">
            <a href="#home">หน้าเเรก</a>
            <a href="#about">เกี่ยวกับเรา</a>
            <a href="#services">บริการ</a>
            <a href="#contact">ติดต่อเรา</a>
        </div>
    </nav>


    <div class="hero" id="home">
        <h1>ยินดีต้อนรับสู่{{web_name}}!</h1>
        <p>{{slogan}}</p>
        <a href="#services">ดูบริการของเรา</a>
    </div>

    <section id="services">
        <h2>บริการของเรา</h2>
        <div class="cards">
        
        {% for c in courses %}
            <div class="card">
                <h3>{{c.title}}</h3>
                <p class="">{{c.desc}}</p>
            </div>
            
    {%endfor%}
        
        </div>
    </section>

    <section id="contact">
        <h2>ติดต่อเรา</h2>
        <p>อีเมล: {{email}}</p>
    </section>

    <footer>
        <p>&copy; 2026 {{web_name}}. ทีฆทัศน์ ประทีปะเสน 68219100039.</p>
    </footer>

</body>
</html>



"""

@app.route("/")
def index():
    courese = [
        {"title": "ฟังเพลงสากล" , "desc":"เพลงสากลต่่างๆ ที่คุณชื่นชอบ"},
        {"title": "ฟังเพลงไทย" , "desc":"เพลงไทยต่่างๆ ที่คุณชื่นชอบ"},
        {"title": "ฟังเพลงลูกทุ่ง" , "desc":"เพลงลูกทุ่งต่่างๆ ที่คุณชื่นชอบ"},
    ]
    return render_template_string(
        PAGE,
        web_name="music revive",
        slogan="ฟังเพลงเพราะๆ ได้ทุกที่ทุกเวลา ฟรีๆ",
        courses=courese,
        email="lantaolnwza007@gmail.com"
    )

if __name__ == "__main__":
    app.run(debug=True)
        
    