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
    margin:auto;
    padding:0;
    box-sizing:border-box;
}
html{
    scroll-behavior:auto;
}
body{
    font-family: 'Poppins', sans-serif;
    line-height:1.6;
    color:#333;
}
nav{
    display:flex;
    justify-content:space-between;
    align-items:center;
    padding:1rem 2rem;
    background-color:#f8f8f8;
    padding: 1rem 2rem;
    position:sticky;
    top:0;
    z-index:1000;

}

nav .logo{
    color:blue;
    font-size:1.5rem;
    font-weight:bold;

} 

nav a{
    color:rgb(25, 10, 238);
    text-decoration:none;
    margin-left:1rem;
}

nav a:hover{
    color:blue;
}

/*ส่วนหัวข้อใหญ่*/
.hero{
    background: linear-gradient(135deg, #217ce6);
    color:#d6bdc4;
    padding: 100px 20px;
    text-align:center;
}
.hero h1{
    font: size 2.5rem;
    margin: bottom 10px;
}
.hero a{
    display:inline-block;
    margin-top :20px;
    padding:10px 20px;
    background-color:#c0c2ca;
    color:#0a070c;
    text-decoration:none;
    border-radius:5px;
}

/* เนื้อหาแต่ละส่วน */
section{
    max-width:800px;
    margin: 0 auto;
    padding: 50px 20px;
}
section h2{
    text-align:center;
    margin-bottom:30px;
    color:rgb(20, 138, 206);
    
}

/* การ์ด */
.cards{
    display:grid;
    grid-template-columns:repeat(auto-fit, minmax(250px, 1fr));
    gap:20px;
}
.card{
    background-color:#f8f8f8;
    padding:20px;
    border-radius:12px;
    box-shadow:0 2px 5px rgba(0,0,0,0.1);
}

.card h3{
    margin-bottom:8px;
    color:rgb(20, 138, 206);
}
/* ส่วนท้าย */
footer{
    background-color:#f8f8f8;
    color:#050404;
    text-align:center;
    padding: 24px;
    
}
</style>

<body>


    <nav>
        <span class="logo"> {{ web_name }}</span>
        <div class="">
            <a href="#home">หน้าแรก</a>
            <a href="#about">เกี่ยวกับเรา</a>
            <a href="#services">บริการ</a>
            <a href="#contact">ติดต่อเรา</a>
        </div>
    </nav>

    <div class="hero" id="home">
        <h1>ยินดีต้อนรับสู่{{ web_name }}</h1>
        <p>{{slogan}}</p>
        <a href="#services">ดูบริการของเรา</a>
    </div>

<section id="services">
    <h2>บริการของเรา</h2>
    <div class="cards">

    {% for course in courses %}
        <div class="card">
            <h3>{{course.title}}</h3>
            <p class="">{{course.desc}}</p>
        </div>
        {% endfor %}
    </div>
</section>

<section id="contact">
    <h2>ติดต่อเรา</h2>
    <p>อีเมล: {{email}}</p>
</section>

<footer>
    <p>&copy; 2026 {{web_name}}thanicha68219100031.</p>
</footer>

</body>

</html> 
"""

@app.route("/")
def index():
    courses = [

        {"title": "Phython เบื้องต้น","desc": "เรียนพื้นฐานไปด้วยกัน"},
        {"title": "PHP เบื้องต้น","desc": "เรียนพื้นฐานไปด้วยกัน"},
        {"title": "Java Script เบื้องต้น","desc": "เรียนพื้นฐานไปด้วยกัน"},
    ]
    return render_template_string(
PAGE,
 web_name="thanicha",
 slogan="เรียนรู้การเขียนโปรแกรมจากศูนย์",
courses=courses,
email="thanicha714@gmail.com"
    )

if __name__ == "__main__":
    app.run(debug=True)