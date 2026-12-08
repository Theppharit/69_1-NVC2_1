from flask import Flask, render_template, request


app =Flask(__name__)

page = """"""


<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{web_name}}</title>
</head>

<style>
* {
    margin:0;
    padding:0;
    box-sizing: border-box;
}
html {
    scroll-behavior: smooth;
}
body {
    font-family: "sarabun",sans-serif;
    color: #d16d6d;
    line-height: 1.6;
}


/*เมนูด้านบน*/
nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: #965757;
    padding: 1rem 2rem;
    position: fixed;
    width: 100%;
    top: 0;
    z-index: 1000;
}
nav .Logo {
    color: #917592;
    font-size: 1.5rem;
    font-weight: bold;
}
nav a {
    color: #000000;
    text-decoration: none;
    margin-left: 1rem;
}
nav a:hover {
    color: #000000;
}
/*ส่วนหัวข้อใหญ่*/
hero {
    background: linear-gradient(135deg, #dd90f5, #ffffff);
    color: #da73af;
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
    background-color: #cc94c8;
    color: #200a0a;
    text-decoration: none;
    border-radius: 30px;
}


/*เนื้อหาแต่ละส่วน*/
section {
    max-width: 960px;
    padding: 60px 20px;
    text-align: 0 auto;
}
section h2 {
    text-align: center;
    margin-bottom: 20px;    
    color: #000000;
}
/*การ์ดบริการ*/
.cards {
    display: flex;
    justify-content: repeat(auto-fit, minmax(300px, 1fr));
    gap: 20px;
}
.card {
    background-color: #eeeeee;
    padding: 20px;
    border-radius: 8px;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.card h3 {
    margin-bottom: 10px;
    color: #d63434;
}
/*ส่วนท้าย*/
footer {
    background-color: #965757;
    color: #f5a0a0;
    text-align: center;
    padding: 20px;
}

</style>
<body>
    

<nav>
        <span class="Logo">{{web_name}}</span>
        <div class="nav-links">
            <a href="#home">home</a>หน้าแรก
            <a href="#about">about</a>เกี่ยวกับเรา
            <a href="#services">services</a>บริการ
            <a href="#contact">contact</a>ติดต่อเรา
        </div>
</nav>

<div class="hero" id="home">
    <h1>ยินดีต้อนรับเข้าสู่{{YHANCHANOK}}</h1>
    <p>{{Slogan}}</p>
    <a href="#services">ดูบริการ</a>
</div>

<section id="services">
    <h2>บริการของเรา</h2>
    <div class="cards">



{% for  s in courses %}
        <div class="card">
            <h3>{{s.title}}</h3>
            <p class="">{{s.desc}}</p>
        </div>
{% endfor %}
    </div>
</section>


<section id="contact">
    <h2>ติดต่อเรา</h2>
    <p>อีเมล: {{THANCHANOK@GMAIL.COM}}</p>
</section>

<footer>
    <p>&copy;2026 {{THANCHANOK}}.สงวนสิทธิ์ </p>
</footer>

</html>

"""""
    @app.route('/')
    def index():
        courses = [
           {"title": "Python เบื้องต้น", "desc":
             "เรียนรู้พื้นฐานไปด้วยกัน"},
        ]
        return render_template_string(
        page, 
        web_name="ห้องเรียนโค้ดดิ่ง",
        Slogan="เรียนรู้การเขียนโปรแกรมจากศูนย์",
        courses=courses,
        email="thepphar@gmail.com"
        )
IF __name__ == '__main__':
    app.run(debug=True)