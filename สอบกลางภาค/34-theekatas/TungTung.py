
from flask import Flask

app = Flask(__name__)

# ข้อมูลร้านค้า
Shopname = "Gamelnwza"
Title = "THE WORLD OF GAMING"
Description = "ค้นพบโลกแห่งเกมที่คุณชื่นชอบ"

@app.route("/")
def home():

    content = f"""
    <!DOCTYPE html>
    <html lang="th">

    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <title>{Shopname}</title>

        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}

            body {{
                background-color: #100d18;
                color: white;
                font-family: Arial, sans-serif;
            }}

            header {{
                background: #211331;
                text-align: center;
                padding: 30px;
            }}

            header h1 {{
                color: #bd83ff;
                font-size: 38px;
            }}

            header p {{
                color: #cccccc;
                margin-top: 10px;
            }}

            nav {{
                background: #190f29;
                padding: 18px;
                text-align: center;
            }}

            nav a {{
                color: white;
                text-decoration: none;
                margin: 15px;
            }}

            nav a:hover {{
                color: #bd83ff;
            }}

            .banner {{
                background: linear-gradient(135deg, #42146b, #100d18);
                text-align: center;
                padding: 90px 20px;
            }}

            .banner h2 {{
                color: #d5aaff;
                font-size: 35px;
                margin-bottom: 15px;
            }}

            .banner p {{
                color: #dddddd;
                font-size: 18px;
            }}

            .games {{
                padding: 50px 20px;
                text-align: center;
            }}

            .games h2 {{
                color: #bd83ff;
                margin-bottom: 15px;
            }}

            .game-list {{
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 20px;
                margin-top: 30px;
            }}

            .game-card {{
                background: #241b33;
                border: 1px solid #713bb0;
                border-radius: 15px;
                padding: 25px;
                width: 230px;
                transition: 0.3s;
            }}

            .game-card:hover {{
                transform: translateY(-8px);
                box-shadow: 0 5px 20px #713bb055;
            }}

            .game-card h3 {{
                color: #d5aaff;
                margin-bottom: 12px;
            }}

            .game-card p {{
                color: #cccccc;
                margin: 8px;
            }}

            .price {{
                color: #bd83ff !important;
                font-weight: bold;
            }}

            .about {{
                background: #1b1427;
                padding: 45px 20px;
                text-align: center;
            }}

            .about h2 {{
                color: #bd83ff;
                margin-bottom: 15px;
            }}

            footer {{
                background: #0b0810;
                padding: 22px;
                text-align: center;
                color: #aaaaaa;
            }}

            @media (max-width: 600px) {{
                nav a {{
                    display: inline-block;
                    margin: 8px;
                }}

                .banner h2 {{
                    font-size: 27px;
                }}
            }}
        </style>
    </head>

    <body>

        <header>
            <h1>🎮 {Shopname}</h1>
            <p>{Title}</p>
        </header>

        <nav>
            <a href="#">หน้าแรก</a>
            <a href="#games">เกมทั้งหมด</a>
            <a href="#about">เกี่ยวกับเรา</a>
        </nav>

        <section class="banner">
            <h2>WELCOME TO {Shopname}</h2>
            <p>{Description}</p>
            <p>รวมเกมสนุก ๆ สำหรับเหล่าเกมเมอร์</p>
        </section>

        <section class="games" id="games">
            <h2>🔥 POPULAR GAMES</h2>
            <p>เกมยอดนิยมที่คุณไม่ควรพลาด</p>

            <div class="game-list">

                <div class="game-card">
                    <h3>Minecraft</h3>
                    <p>Adventure / Survival</p>
                    <p class="price">399 บาท</p>
                </div>

                <div class="game-card">
                    <h3>Stardew Valley</h3>
                    <p>Simulation / RPG</p>
                    <p class="price">250 บาท</p>
                </div>

                <div class="game-card">
                    <h3>Terraria</h3>
                    <p>Adventure / Action</p>
                    <p class="price">180 บาท</p>
                </div>

                <div class="game-card">
                    <h3>Among Us</h3>
                    <p>Party / Multiplayer</p>
                    <p class="price">120 บาท</p>
                </div>

                <div class="game-card">
                    <h3>Hollow Knight</h3>
                    <p>Action / Adventure</p>
                    <p class="price">280 บาท</p>
                </div>

                <div class="game-card">
                    <h3>Portal 2</h3>
                    <p>Puzzle / Adventure</p>
                    <p class="price">150 บาท</p>
                </div>

            </div>
        </section>

        <section class="about" id="about">
            <h2>ABOUT US</h2>
            <p>ยินดีต้อนรับสู่ {Shopname}</p>
            <p>เว็บไซต์รวบรวมเกมสำหรับคนรักเกมทุกประเภท</p>
        </section>

        <footer>
            <p>© 2026 {Shopname} | ALL RIGHTS RESERVED</p>
        </footer>

    </body>
    </html>
    """

    return content


if __name__ == "__main__":
    app.run(debug=True)
