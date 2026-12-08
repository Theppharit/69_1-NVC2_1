form fiak import Flask, render_template_string 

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
boby {
    font-family: "saraban", "Tahoma", sans-serif;
    color: #d4315a;
    line-height: 1.6;
}

/*เมนูด้านบน*/
ืnav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: #d88ad2
    padding: 1rem 2rem;
    position: sticky;
    top: 0;
    z-index: 1000;
}
nav .logo {
    color: #be59dd;
    font-size: 1.2rem;
    font-weight: bold;
}
nav a {
    color: #d45cce79;
    text-decoration: none;
    margin-left: 1rem;
}
nav a:hover {
    color: #007bff;
}

/*ส่วนหัวข้อใหญ่ */
.hero {
    background: linear-gradient(135deg, #d140b2 0%, #3796b3 100%);
    color: #fff;
    padding: 100px 20px;
    text-align: center;
}
.hero h1 {
    font-size: 2.5rem;
    margin-bottom: 1rem;
}
.hero a {
    display: block;
    margin-top: 24px;
    padding: 12px 28px;
    background-color: #9ac7d8;
    color: #6a11cb;
    text-decoration: none;
    font-weight: bold;
    border-radius: 30px;
}

/*เนื้อหาเเต่ละส่วน */
section {
    max-width: 960px;
    margin: 0 auto;
    padding: 60px 20px;
}
section h2 {
    text-align: center;
    margin-bottom: 30px;
    color: #60c8cf;
}
  
/* การ์ด */
.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 20px;
}
.card {
    background-color: #dba2e2;
    padding: 24px;
    border-radius: 12px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}
.card h3 {
    margin-bottom: 8px;
    color: #6da4c9;
}

/*ส่วนท้าย */
footer {
    background-color: #d140b2;
    color: #cba3f1d7;
    text-align: center;
    padding: 24px 0;
}

</style>
<body>
    
</body>

<nav>
    <span class="logo">{{web_name}}</span>
    <div class="">
         <a href="home">หน้าแรก</a>
         <a href="about">เกี่ยวกับเรา</a></a>
         <a href="services">บริการ</a></a>
         <a href="contact">ติดต่อเรา</a></a>
    </div>
</nav>
<div class="hero" id="home">
    <h1>ยินดีต้อนรับสู่{{web_name}}</h1>
    <p>Loem ipsum, dolor sit amet consectetur adipisicing elit. 
    Laudantium quas eos accusamus facere, aspernatur, voluptates, eveniet doloribus nobis eaque dicta.</p>
    
    <a href="#services">ดูบริการของเรา</a>
</div>
<section id="services">
    <h2>บริการของเรา</h2>
    <div class="cards ">
        <div class="card">
            <h3>ข้อความต้อนรับ</h3>
            <p class="">Lorem, ipsum dolor sit amet consectetur   adipisicing elit. Odit dolor inventore ullam provident
                        ipsum velit amet doloribus consectetur ut quibsdam
                        corruupti recusandae deleniti omnis, evenite iste eaque
                        exercitationem? Est, aspernatur.</p>
          
        </div>
     </div>
</section>


<section id="contact">
    <h2>ติดต่อเรา</h2>
    <p>อีเมล: {{email}}</p>
</section>

<footer>
    <p>&copy; 2026 เปิดโลก. สงวนลิขสิทธิ์.</p>
</footer>

</body>

</html> 
"""

@app.route("/")
def index():
    courses = [
        {"name": "Python เบื้องต้น","desc": "เรียนพื้นฐานไปด้วยกัน" }
    ]
    return render_template_string(
        PAGE,
        web_name="ปิยฉัตร ",
        slogan="เรียนรู้การเขียนโปรแกรมจากศูนย์",
        courses=courses,
        email="theppharit@gmail.com"
 )


if __name__ == "__main__":
    app.run(debug=True)
