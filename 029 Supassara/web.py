from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{web_name}}</title>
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
    font-family: "Saraban", "Tahome", sans-serif;
    color: #333;
    line-height: 1.6;
}

/* เมนูด้านบน */
nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: #f8f8f8;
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
    color: #d5d5d5;
    text-decoration: none;
    margin-left: 1rem;
}
nav a:hover {
    color: #ffd580;
}

/*ส่วนหัวข้อใหญ่*/
.hero {
    background: linear-gradient(135deg, #5427cf, #8e26e2);
    color: #fff;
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
    background-color: #7e61ff;
    color: #ffffff;
    text-decoration: none;
    font-weight: bold;
    border-radius: 30px;
}

/*เนื้อหาแต่ละส่วน*/
section {
    max-width: 960px;
    margin: 0 auto;
    padding: 60px 20px;
}
section h2 {
    text-align: center;
    margin-bottom: 30px;
    color: #83249b;
}

/* การ์ด */
.cards { 
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 20px;
}
.card {
    background-color: #d77efa;
    padding: 20px;
    border-radius: 10px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.card h3 {
    margin-bottom: 8px;
    color: #a50cd3;
}

/*ส่วนท้าย*/
footer {
    background-color: #4113ac;
    color: #ffffff;
    text-align: center;
    padding: 24px;
}
   
</style>

<body>
    
<nev>
    <span class="logo">{{web_name}}</span>
    <div class="">
        <a href="#home">หน้าแรก</a>
        <a href="#about">เกี่ยวกับเรา</a>
        <a href="#services">บริการ</a>
        <a href="#contact">ติดต่อเรา</a>
    </div>
</nev>

<div class="hero" id="home">
    <h1>ยินดีต้อนรับสู่ {{web_name}}</h1>
    <p>Lorem ipsum dolor, sit amet consectetur adipisicing elit. Nihil dolorem minus quidem. Sint minus a doloribus, veniam ut ducimus quia architecto dolorem, aliquam porro id qui necessitatibus. Quos, modi recusandae?</p>
    <a href="#services">ดูบริการของเรา</a>
</div>

<section id="services">
    <h2>บริการของเรา</h2>
    <div class="cards">
    {% for c.title in courses %}
    
        <div class="card">
            <h3>{{ c.title }}</h3>
            <p class="">lorem ipsum dolor sit amet consectetur adipisicing elit. Nihil dolorem minus quidem. Sint minus a doloribus, veniam ut ducimus quia architecto dolorem, aliquam porro id qui necessitatibus. Quos, modi recusandae?</p>
        </div>
    {% endfor%}
        
    </div>
</section>

<section id="contact">
    <h2>ติดต่อเรา</h2>
    <p>อีเมล</p>
</section>

<footer>
    <p>&copy; 2023 Twinkle Twinkle. สงวนลิขสิทธิ์.</p>
</footer>

</body>
</html>

"""

@app.route('/')
def home():
    course = [
        {"title": "Phython เบื้องต้น","desc":
            "เรียนพื้นฐานไปด้วยกัน"}
    ]
    return render_template_string(
        PAGE,
        web_name="ห้องเรียนโค้ดดิ้ง",
        slogan="เรียนรู้การเขียนโปรแกรมจากศูนย์"
        course=courses,
        email="wijobsupatsara@gmail.com"
    )
    if __name__ == '__main__':
        app.run(debug=True)