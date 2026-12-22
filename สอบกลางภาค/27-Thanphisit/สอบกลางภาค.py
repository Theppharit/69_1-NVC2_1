# ===========================================================
# ข้อสอบกลางภาค : แพลตฟอร์มอาสาอนุรักษ์ธรรมชาติ
# ผู้จัดทำ : นาย ธัญพิสิษฐ์ หลงจันทร์พะเนา  รหัส 68219100027
# ===========================================================

from flask import Flask, render_template_string, request
app = Flask(__name__)


student_name = "ธัญพิสิษฐ์ หลงจันทร์พะเนา"
print("=== Nature volunteer platform ready ===")


def info(**detail):
    organization = {}
    organization["name"] = detail["name"]
    organization["slogan"] = detail["slogan"]
    organization["about"] = detail["about"]
    organization["location"] = detail["location"]
    return organization


organization = info(
    name="มูลนิธิ Green Film",
    slogan="รวมพลังอาสา ดูแลธรรมชาติให้ยั่งยืน",
    about="พื้นที่กลางสำหรับค้นหากิจกรรมอนุรักษ์ธรรมชาติและชวนคนในชุมชนมาลงมือทำสิ่งดี ๆ ไปด้วยกัน",
    location="อุทยานแห่งชาติเขาใหญ่ · นครราชสีมา"
)


def make_activity(activity_id, title, category, description, date, location,
                  spots, goal, image):
    return {
        "id": activity_id,
        "title": title,
        "category": category,
        "description": description,
        "date": date,
        "location": location,
        "spots": spots,
        "goal": goal,
        "image": image
    }


activities = [
    make_activity(
        "mangrove", "ฟื้นฟูผืนป่าด้วยไม้ท้องถิ่น", "ฟื้นฟูป่า",
        "เรียนรู้การฟื้นฟูป่าและร่วมดูแลกล้าไม้พื้นถิ่นในพื้นที่ที่ได้รับอนุญาต",
        "10 ม.ค. 2570", "อุทยานแห่งชาติเขาใหญ่ · นครราชสีมา", 18,
        "เป้าหมายปลูกกล้าไม้ 300 ต้น",
        "https://images.unsplash.com/photo-1511497584788-876760111969?auto=format&fit=crop&w=1000&q=85"
    ),
    make_activity(
        "river", "เก็บขยะ คืนความสะอาดให้เส้นทาง", "เก็บขยะ",
        "ร่วมเก็บและคัดแยกขยะบริเวณจุดที่กำหนด พร้อมเรียนรู้วิธีลดผลกระทบต่อผืนป่า",
        "17 ม.ค. 2570", "อุทยานแห่งชาติเขาใหญ่ · นครราชสีมา", 24,
        "เป้าหมายเก็บขยะ 20 กก.",
        "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=1000&q=85"
    ),
    make_activity(
        "forest", "สำรวจเส้นทาง เรียนรู้ชีวิตสัตว์ป่า", "ดูแลผืนป่า",
        "เดินสำรวจธรรมชาติและฝึกสังเกตสัตว์ป่าจากระยะปลอดภัย โดยไม่รบกวนถิ่นอาศัย",
        "24 ม.ค. 2570", "อุทยานแห่งชาติเขาใหญ่ · นครราชสีมา", 16,
        "เป้าหมายฟื้นฟูเส้นทาง 2 กม.",
        "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?auto=format&fit=crop&w=1000&q=85"
    )
]
activity_categories = list(dict.fromkeys(activity["category"] for activity in activities))

def calculate_impact(*numbers):
    total = 1
    for number in numbers:
        total *= number
    return total


total_spots = sum(activity["spots"] for activity in activities)
impacts = [
    {"title": "กิจกรรมที่เปิดรับ", "number": len(activities), "unit": "กิจกรรม"},
    {"title": "ที่นั่งอาสาสมัคร", "number": total_spots, "unit": "ที่"},
    {"title": "กล้าไม้ตามเป้าหมาย", "number": 300, "unit": "ต้น"},
    {"title": "ระยะทางฟื้นฟูเส้นทาง", "number": calculate_impact(1, 2), "unit": "กม."},
]


def build_team(hello, *members):
    team = []
    for mem in members:
        team.append(hello + mem)
    return team


team = build_team("พลังจาก", "อาสาสมัคร", "ชุมชน", "ธรรมชาติ")
SIGNUPS = []



PAGE = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="theme-color" content="#563a28">
    <title>{{ organization.name }} | เที่ยวเขาใหญ่และร่วมดูแลผืนป่า</title>
    <script>
        const savedTheme = localStorage.getItem("green-film-theme");
        document.documentElement.dataset.theme = savedTheme === "dark" ? "dark" : "light";
    </script>
    <style>
        :root {
            --forest: #183c2e;
            --forest-deep: #102b21;
            --leaf: #d7ed83;
            --paper: #fff;
            --ink: #20342b;
            --muted: #64736a;
            --line: #e4e9df;
            --white: #fff;
            --surface: #fff;
            --surface-soft: #f5f2ec;
            --input: #fcfcfa;
            --nav-bg: rgba(245, 246, 239, .94);
            --nav-link: #344b3f;
            --accent-ink: #557239;
            --muted-strong: #53645a;
            --input-border: #dce3da;
            --image-fallback: #dce5d8;
            --shadow: rgba(24, 60, 46, .10);
            --glow-left: rgba(206, 225, 178, .18);
            --glow-right: rgba(225, 232, 210, .26);
            --error-bg: #fff0ec;
            --error-ink: #963b26;
            --success-bg: #edf6df;
            --success-ink: #365921;
            --utility-bg: #fff;
            --utility-text: #506056;
            --park-nav: #563a28;
            --nav-text: #fff;
            --search-surface: #f5f6f1;
            color-scheme: light;
        }
        :root[data-theme="dark"] {
            --paper: #111a15;
            --ink: #e9efe9;
            --muted: #b0beb4;
            --line: #33463a;
            --surface: #1b2921;
            --surface-soft: #24372b;
            --input: #142019;
            --nav-bg: rgba(17, 26, 21, .94);
            --nav-link: #e0e9e1;
            --accent-ink: #c6df98;
            --muted-strong: #c1ccc3;
            --input-border: #45584b;
            --image-fallback: #293a2d;
            --shadow: rgba(0, 0, 0, .28);
            --glow-left: rgba(82, 117, 69, .18);
            --glow-right: rgba(56, 83, 61, .14);
            --error-bg: #432720;
            --error-ink: #ffd1c2;
            --success-bg: #263a26;
            --success-ink: #d6efbb;
            --utility-bg: #17231c;
            --utility-text: #d0dbd2;
            --park-nav: #32271f;
            --nav-text: #f7f3ed;
            --search-surface: #101914;
            color-scheme: dark;
        }
        * { box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        section[id] { scroll-margin-top: 132px; }
        body {
            margin: 0;
            background-color: var(--paper);
            background-image:
                radial-gradient(ellipse at 3% 9%, var(--glow-left), transparent 34rem),
                radial-gradient(ellipse at 98% 43%, var(--glow-right), transparent 38rem);
            color: var(--ink);
            font-family: "Leelawadee UI", Tahoma, sans-serif;
            line-height: 1.65;
        }
        a { color: inherit; }
        .wrap { width: min(1120px, calc(100% - 48px)); margin: 0 auto; }
        .topbar {
            position: sticky;
            top: 0;
            z-index: 5;
            background: var(--utility-bg);
            box-shadow: 0 5px 18px rgba(20, 33, 25, .08);
        }
        .utility-bar { border-bottom: 1px solid var(--line); }
        .utility-inner {
            min-height: 48px; display: flex; align-items: center; justify-content: space-between;
            gap: 20px; color: var(--utility-text); font-size: 12px;
        }
        .weather-widget { display: flex; align-items: center; gap: 10px; white-space: nowrap; }
        .weather-mark { color: var(--accent-ink); font-size: 20px; }
        .weather-widget strong { display: block; color: var(--ink); font-size: 12px; }
        .weather-widget small { display: block; color: var(--muted); font-size: 10px; }
        .global-search {
            flex: 0 1 350px; display: flex; align-items: center; gap: 9px;
            min-height: 36px; padding: 0 6px 0 13px; border: 1px solid var(--line);
            border-radius: 999px; background: var(--search-surface);
        }
        .global-search input {
            flex: 1; min-width: 0; border: 0; outline: 0; background: transparent;
            color: var(--ink); font: inherit; font-size: 12px;
        }
        .global-search:focus-within { border-color: var(--accent-ink); box-shadow: 0 0 0 3px var(--glow-left); }
        .global-search button {
            width: 28px; height: 28px; display: grid; place-items: center;
            border: 0; border-radius: 50%; background: var(--forest); color: var(--leaf);
            cursor: pointer; font-size: 15px;
        }
        .utility-region { white-space: nowrap; font-weight: 700; }
        .nav-shell { background: var(--park-nav); }
        .nav-shell .nav { min-height: 70px; }
        .nav-shell .brand-name { color: var(--nav-text); }
        .nav-shell .brand-mark {
            width: 48px; height: 48px; border: 2px solid var(--leaf);
            border-radius: 50%; box-shadow: 0 0 0 4px rgba(215,237,131,.14);
        }
        .nav-shell .nav-links a { color: var(--nav-text); }
        .nav-shell .nav-links a:hover { color: var(--leaf); }
        .nav-shell .nav-links a.button-dark,
        .nav-shell .nav-links a.button-dark:hover { color: var(--leaf); }
        .nav-shell .theme-toggle {
            border-color: rgba(255,255,255,.25);
            background: rgba(255,255,255,.08);
            color: var(--nav-text);
        }
        .nav-shell .theme-toggle:hover { background: rgba(255,255,255,.15); }
        .nav-shell .theme-icon { color: var(--leaf); }
        .nav {
            min-height: 76px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 24px;
        }
        .brand { display: flex; align-items: center; gap: 11px; text-decoration: none; }
        .brand-mark {
            width: 40px; height: 40px; display: grid; place-items: center;
            border-radius: 14px; background: var(--forest); color: var(--leaf);
            font-size: 22px;
        }
        .brand-name { font-size: 20px; font-weight: 800; letter-spacing: -.5px; }
        .brand-name { color: var(--ink); }
        .brand-name span { color: var(--accent-ink); }
        .nav-links { display: flex; align-items: center; gap: 30px; }
        .nav-links a { text-decoration: none; color: var(--nav-link); font-size: 15px; font-weight: 700; }
        .nav-links a:hover { color: var(--accent-ink); }
        .section-link { color: var(--accent-ink); }
        .theme-toggle {
            display: inline-flex; align-items: center; justify-content: center; gap: 8px;
            min-height: 42px; padding: 0 13px; border: 1px solid var(--line);
            border-radius: 999px; background: var(--surface); color: var(--ink);
            font: inherit; font-size: 13px; font-weight: 700; cursor: pointer;
            transition: border-color .2s, background .2s, transform .2s;
        }
        .theme-toggle:hover { border-color: var(--accent-ink); transform: translateY(-1px); }
        .theme-icon { color: var(--accent-ink); font-size: 17px; line-height: 1; }
        button:focus-visible, a:focus-visible,
        input:focus-visible, select:focus-visible {
            outline: 3px solid var(--accent-ink); outline-offset: 3px;
        }
        .button {
            display: inline-flex; align-items: center; justify-content: center; gap: 8px;
            min-height: 48px; padding: 0 21px; border: 0; border-radius: 999px;
            background: var(--leaf); color: var(--forest-deep); text-decoration: none;
            font: inherit; font-weight: 800; cursor: pointer; transition: transform .2s, background .2s;
        }
        .button:hover { background: #c9e76b; transform: translateY(-2px); }
        .button-dark { background: var(--forest); color: var(--white); }
        .button-dark:hover { background: #24543f; }
        .nav-links .button-dark { color: var(--leaf); }
        .nav-links .button-dark:hover { color: var(--leaf); }
        .hero { width: min(1440px, calc(100% - 32px)); padding: 24px 0 48px; }
        .hero-panel {
            min-height: 560px; overflow: hidden; position: relative; display: grid;
            grid-template-columns: 1.1fr .9fr; align-items: end; gap: 30px;
            padding: 58px 7%; border-radius: 10px; color: var(--white);
            background: var(--forest) center/cover no-repeat;
            background-image: url("https://images.unsplash.com/photo-1441974231531-c6227db76b6e?auto=format&fit=crop&w=1800&q=90");
            box-shadow: 0 22px 65px var(--shadow);
        }
        .hero-panel::before {
            content: ""; position: absolute; inset: 0;
            background: linear-gradient(90deg, rgba(19,38,28,.88) 0%, rgba(19,38,28,.58) 43%, rgba(19,38,28,.12) 100%);
        }
        .hero-copy, .hero-note { position: relative; z-index: 1; }
        .eyebrow {
            display: inline-flex; align-items: center; gap: 8px; margin: 0 0 20px;
            color: var(--leaf); font-size: 13px; font-weight: 800; letter-spacing: .7px;
            text-transform: uppercase;
        }
        .hero h1 {
            max-width: 590px; margin: 0; font-size: clamp(42px, 5vw, 65px);
            line-height: 1.12; letter-spacing: -2px;
        }
        .hero h1 { display: grid; }
        .hero-title-main, .hero-title-accent { display: block; }
        .hero-title-main { color: #fff; }
        .hero-title-accent { color: var(--leaf); }
        .hero-copy > p { max-width: 480px; margin: 20px 0 28px; color: #d3ddd4; font-size: 16px; }
        .hero-actions { display: flex; align-items: center; gap: 16px; flex-wrap: wrap; }
        .hero-controls { display: flex; align-items: center; gap: 8px; margin-top: 24px; }
        .slider-arrow, .slide-dot {
            display: grid; place-items: center; border: 1px solid rgba(255,255,255,.55);
            background: rgba(18,38,27,.45); color: #fff; cursor: pointer;
        }
        .slider-arrow { width: 34px; height: 34px; border-radius: 50%; font-size: 18px; }
        .slide-dot { width: 9px; height: 9px; padding: 0; border-radius: 50%; }
        .slide-dot[aria-pressed="true"] { width: 24px; border-radius: 99px; background: var(--leaf); }
        .slide-indicators { display: flex; align-items: center; gap: 8px; }
        .text-link { color: var(--white); font-size: 14px; text-decoration-color: #9eb4a3; text-underline-offset: 5px; }
        .hero-note {
            align-self: end; justify-self: end; width: min(280px, 100%); margin-bottom: 6px;
            padding: 18px 20px; border: 1px solid rgba(255,255,255,.25); border-radius: 18px;
            background: rgba(16,43,33,.72); backdrop-filter: blur(10px);
        }
        .hero-note strong { display: block; color: var(--leaf); font-size: 17px; }
        .hero-note span { color: #e0e8df; font-size: 13px; }
        .alert-strip {
            width: min(1120px, calc(100% - 48px)); margin: 18px auto 0;
            display: flex; align-items: center; gap: 12px; padding: 11px 16px;
            border-left: 4px solid #c39154; border-radius: 4px 12px 12px 4px;
            background: var(--surface-soft); color: var(--ink); font-size: 13px;
        }
        .alert-symbol { color: #a46b2f; font-size: 17px; }
        .alert-strip strong { flex: 0 0 auto; }
        .alert-strip a { margin-left: auto; color: var(--accent-ink); font-weight: 800; white-space: nowrap; }
        .section { padding: 70px 0; }
        .park-overview { padding: 42px 0 58px; }
        .park-card-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }
        .park-card {
            overflow: hidden; border: 1px solid var(--line); border-radius: 12px;
            background: var(--surface); box-shadow: 0 8px 26px var(--shadow);
        }
        .park-card img { display: block; width: 100%; height: 190px; object-fit: cover; background: var(--image-fallback); }
        .park-card-body { padding: 18px 20px 20px; }
        .park-card-body span { color: var(--accent-ink); font-size: 11px; font-weight: 800; letter-spacing: .7px; }
        .park-card h3 { margin: 6px 0; font-size: 19px; }
        .park-card p { margin: 0; color: var(--muted); font-size: 13px; }
        .planner-section { padding: 8px 0 58px; }
        .planner-panel {
            display: grid; grid-template-columns: .8fr 1.2fr; gap: 24px;
            padding: 24px; border: 1px solid var(--line); border-radius: 22px;
            background: var(--surface); box-shadow: 0 14px 40px var(--shadow);
        }
        .planner-controls { display: grid; align-content: start; gap: 14px; }
        .planner-controls label { display: block; margin-bottom: 5px; font-size: 13px; font-weight: 800; }
        .planner-controls select, .search-box input {
            width: 100%; min-height: 45px; padding: 9px 12px;
            border: 1px solid var(--input-border); border-radius: 10px;
            background: var(--input); color: var(--ink); font: inherit;
        }
        .planner-note { margin: 0; color: var(--muted); font-size: 12px; }
        .planner-result {
            min-height: 250px; padding: 21px; border-radius: 16px;
            background: var(--surface-soft);
        }
        .plan-empty { display: grid; min-height: 205px; place-content: center; text-align: center; color: var(--muted); }
        .plan-empty span { margin-bottom: 8px; color: var(--accent-ink); font-size: 30px; }
        .plan-title { margin: 0 0 14px; font-size: 19px; }
        .plan-list { display: grid; gap: 12px; margin: 0; padding: 0; list-style: none; }
        .plan-stop { display: grid; grid-template-columns: 73px 1fr; gap: 11px; }
        .plan-time { color: var(--accent-ink); font-size: 12px; font-weight: 800; }
        .plan-stop strong { display: block; font-size: 14px; }
        .plan-stop p { margin: 2px 0 0; color: var(--muted); font-size: 12px; }
        .planner-disclaimer { margin: 15px 0 0; padding-top: 12px; border-top: 1px solid var(--line); color: var(--muted); font-size: 11px; }
        .section-heading {
            display: flex; align-items: end; justify-content: space-between; gap: 24px;
            margin-bottom: 28px;
        }
        .section-heading h2 { margin: 0; font-size: clamp(29px, 3.5vw, 40px); line-height: 1.2; letter-spacing: -1px; }
        .section-heading p { max-width: 490px; margin: 9px 0 0; color: var(--muted); }
        .section-kicker { color: var(--accent-ink); font-size: 12px; font-weight: 800; letter-spacing: 1px; }
        .activity-toolbar { display: grid; gap: 13px; margin: 0 0 22px; }
        .activity-tools-row { display: flex; align-items: center; justify-content: space-between; gap: 14px; flex-wrap: wrap; }
        .search-box { flex: 1 1 250px; position: relative; }
        .search-box input { padding-left: 40px; }
        .search-icon { position: absolute; top: 8px; left: 13px; color: var(--muted); font-size: 18px; }
        .sr-only {
            position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px;
            overflow: hidden; clip: rect(0, 0, 0, 0); white-space: nowrap; border: 0;
        }
        .filter-list { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
        .filter-chip, .saved-filter {
            min-height: 36px; padding: 0 13px; border: 1px solid var(--line);
            border-radius: 999px; background: var(--surface); color: var(--ink);
            font: inherit; font-size: 12px; font-weight: 700; cursor: pointer;
        }
        .filter-chip[aria-pressed="true"], .saved-filter[aria-pressed="true"] {
            border-color: var(--forest); background: var(--forest); color: var(--white);
        }
        .saved-filter { color: var(--accent-ink); }
        .activity-count { margin: 0; color: var(--muted); font-size: 12px; }
        .activity-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }
        .activity-card {
            overflow: hidden; border: 1px solid var(--line); border-radius: 19px;
            background: var(--surface); box-shadow: 0 8px 26px var(--shadow);
            transition: transform .2s, box-shadow .2s;
        }
        .activity-card:hover { transform: translateY(-5px); box-shadow: 0 18px 35px var(--shadow); }
        .activity-image { height: 190px; position: relative; background: var(--image-fallback); }
        .activity-image img { width: 100%; height: 100%; object-fit: cover; display: block; }
        .favorite-button {
            position: absolute; top: 12px; right: 12px; width: 38px; height: 38px;
            display: grid; place-items: center; border: 1px solid rgba(255,255,255,.55);
            border-radius: 50%; background: rgba(16,43,33,.78); color: #fff;
            font-size: 20px; cursor: pointer; backdrop-filter: blur(7px);
        }
        .favorite-button[aria-pressed="true"] { background: #fff; color: #bd4d4d; }
        .tag {
            position: absolute; top: 14px; left: 14px; padding: 5px 11px; border-radius: 999px;
            background: var(--leaf); color: var(--forest-deep); font-size: 12px; font-weight: 800;
        }
        .activity-content { padding: 19px 20px 20px; }
        .activity-content h3 { margin: 0 0 8px; font-size: 20px; line-height: 1.35; }
        .activity-content > p { min-height: 52px; margin: 0; color: var(--muted); font-size: 13px; }
        .activity-meta { display: grid; gap: 7px; margin: 17px 0; color: var(--muted-strong); font-size: 13px; }
        .activity-meta span { display: flex; align-items: flex-start; gap: 8px; }
        .goal { padding-top: 13px; border-top: 1px solid var(--line); color: var(--accent-ink); font-size: 12px; font-weight: 700; }
        .activity-footer { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-top: 15px; }
        .spots { color: var(--muted); font-size: 12px; }
        .activity-footer a { color: var(--accent-ink); font-size: 13px; font-weight: 800; text-decoration: none; }
        .empty-state { padding: 28px; border: 1px dashed var(--line); border-radius: 16px; color: var(--muted); text-align: center; }
        .empty-state[hidden] { display: none; }
        .impact-band { padding: 34px 0; background: var(--surface-soft); }
        .impact-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; }
        .impact-item { padding: 8px 20px; border-left: 1px solid var(--line); }
        .impact-item:first-child { border-left: 0; }
        .impact-num { color: var(--accent-ink); font-size: 34px; font-weight: 800; letter-spacing: -1px; line-height: 1.2; }
        .impact-item p { margin: 7px 0 0; color: var(--muted); font-size: 13px; }
        .about-grid { display: grid; grid-template-columns: .9fr 1.1fr; gap: 70px; align-items: center; }
        .about-grid h2 { margin: 8px 0 16px; font-size: clamp(30px, 3.4vw, 42px); line-height: 1.2; letter-spacing: -1px; }
        .about-grid p { color: var(--muted); }
        .steps { display: grid; gap: 15px; }
        .step { display: flex; align-items: flex-start; gap: 15px; padding: 17px; border: 1px solid var(--line); border-radius: 15px; background: var(--surface); }
        .step-number {
            flex: 0 0 35px; height: 35px; display: grid; place-items: center;
            border-radius: 12px; background: var(--surface-soft); color: var(--accent-ink); font-weight: 800;
        }
        .step h3 { margin: 0 0 3px; font-size: 16px; }
        .step p { margin: 0; font-size: 13px; }
        .join-section { padding: 0 0 76px; }
        .join-panel {
            display: grid; grid-template-columns: 1fr .85fr; gap: 40px; align-items: center;
            padding: 42px 5%; border-radius: 24px; background: var(--forest); color: var(--white);
            box-shadow: 0 24px 70px var(--shadow);
        }
        .join-panel h2 { margin: 7px 0 12px; font-size: clamp(29px, 3.5vw, 40px); line-height: 1.2; }
        .join-panel p { margin: 0; color: #d0ddd3; }
        .join-form { padding: 22px; border: 1px solid var(--line); border-radius: 17px; background: var(--surface); color: var(--ink); }
        .join-form label { display: block; margin: 0 0 6px; font-size: 13px; font-weight: 800; }
        .join-form input, .join-form select {
            width: 100%; min-height: 46px; margin: 0 0 14px; padding: 10px 12px;
            border: 1px solid var(--input-border); border-radius: 9px; background: var(--input);
            color: var(--ink); font: inherit;
        }
        .join-form input:focus, .join-form select:focus { outline: 2px solid #a9c674; outline-offset: 1px; }
        .join-form .button { width: 100%; }
        .notice { margin: 12px 0 0 !important; color: var(--muted) !important; font-size: 11px; }
        .message { margin: 0 0 13px; padding: 10px 12px; border-radius: 9px; font-size: 13px; }
        .message-error { background: var(--error-bg); color: var(--error-ink); }
        .message-success { background: var(--success-bg); color: var(--success-ink); }
        footer { padding: 25px 0; border-top: 1px solid var(--line); color: var(--muted); font-size: 12px; }
        .footer-inner { display: flex; align-items: center; justify-content: space-between; gap: 15px; }
        .footer-inner strong { color: var(--accent-ink); }
        @media (max-width: 800px) {
            .utility-region { display: none; }
            .global-search { flex-basis: 260px; }
            .nav-links { gap: 15px; }
            .nav-links a:nth-child(2), .nav-links a:nth-child(3) { display: none; }
            .hero-panel { min-height: 450px; grid-template-columns: 1fr; padding: 45px 7%; }
            .hero-panel::before { background: linear-gradient(180deg, rgba(19,38,28,.25), rgba(19,38,28,.88)); }
            .hero-note { justify-self: start; }
            .alert-strip { align-items: flex-start; flex-wrap: wrap; }
            .alert-strip a { margin-left: 29px; }
            .planner-panel { grid-template-columns: 1fr; }
            .park-card-grid { grid-template-columns: repeat(2, 1fr); }
            .park-card:last-child { grid-column: span 2; }
            .activity-grid { grid-template-columns: repeat(2, 1fr); }
            .activity-card:last-child { grid-column: span 2; }
            .activity-card:last-child .activity-image { height: 220px; }
            .about-grid { grid-template-columns: 1fr; gap: 25px; }
            .join-panel { grid-template-columns: 1fr; gap: 24px; }
        }
        @media (max-width: 560px) {
            .wrap { width: min(100% - 32px, 1120px); }
            .utility-inner { min-height: 44px; gap: 9px; }
            .weather-widget { gap: 6px; }
            .weather-widget small, .utility-region { display: none; }
            .global-search { flex: 1; min-height: 34px; padding-left: 10px; }
            .global-search button { width: 25px; height: 25px; }
            .nav-shell .nav { min-height: 58px; gap: 6px; }
            .nav-links { gap: 6px; }
            .nav-links a:first-child { display: none; }
            .nav .button { min-height: 34px; padding: 0 8px; font-size: 11px; }
            .nav-shell .brand-mark { width: 36px; height: 36px; }
            .brand { gap: 8px; }
            .brand-name { font-size: 13px; }
            .theme-toggle { width: 34px; min-height: 34px; padding: 0; }
            .theme-label { display: none; }
            .hero { padding: 25px 0 43px; }
            .hero-panel { min-height: 500px; padding: 34px 25px; border-radius: 8px; }
            .hero h1 { font-size: 43px; letter-spacing: -1.5px; }
            .hero-copy > p { font-size: 14px; }
            .alert-strip { width: calc(100% - 32px); font-size: 12px; }
            .alert-strip strong { flex-basis: calc(100% - 34px); }
            .alert-strip a { margin-left: 29px; }
            .section { padding: 48px 0; }
            .section-heading { align-items: flex-start; flex-direction: column; gap: 8px; }
            .planner-section { padding-bottom: 38px; }
            .park-overview { padding: 28px 0 38px; }
            .park-card-grid { grid-template-columns: 1fr; }
            .park-card:last-child { grid-column: auto; }
            .planner-panel { padding: 16px; }
            .planner-result { padding: 15px; }
            .activity-tools-row { align-items: stretch; }
            .search-box { flex-basis: 100%; }
            .activity-grid { grid-template-columns: 1fr; }
            .activity-card:last-child { grid-column: auto; }
            .activity-card:last-child .activity-image { height: 190px; }
            .impact-grid { grid-template-columns: repeat(2, 1fr); gap: 16px 8px; }
            .impact-item { padding: 8px 12px; }
            .impact-item:nth-child(3) { border-left: 0; }
            .impact-num { font-size: 29px; }
            .join-section { padding-bottom: 48px; }
            .join-panel { padding: 27px 20px; border-radius: 20px; }
            .join-form { padding: 17px; }
            .footer-inner { align-items: flex-start; flex-direction: column; }
        }
        @media (prefers-reduced-motion: reduce) {
            html { scroll-behavior: auto; }
            *, *::before, *::after { transition-duration: .01ms !important; }
        }
    </style>
</head>
<body>
    <div class="topbar">
        <div class="utility-bar">
            <div class="utility-inner wrap">
                <div class="weather-widget">
                    <span class="weather-mark" aria-hidden="true">☼</span>
                    <span><strong>เขาใหญ่ · นครราชสีมา</strong><small>ตรวจสอบสภาพอากาศก่อนเดินทาง</small></span>
                </div>
                <div class="global-search" role="search">
                    <label class="sr-only" for="activity-search">ค้นหากิจกรรมอาสา</label>
                    <input id="activity-search" type="search" placeholder="ค้นหากิจกรรม..." autocomplete="off">
                    <button id="quick-search-submit" type="button" aria-label="ค้นหากิจกรรม">⌕</button>
                </div>
                <span class="utility-region">TH · NATURE GUIDE</span>
            </div>
        </div>
        <div class="nav-shell">
            <nav class="nav wrap" aria-label="เมนูหลัก">
                <a class="brand" href="#" aria-label="{{ organization.name }} หน้าแรก">
                    <span class="brand-mark" aria-hidden="true">✳</span>
                    <span class="brand-name">{{ organization.name }}</span>
                </a>
                <div class="nav-links">
                    <a href="#explore">สำรวจเขาใหญ่</a>
                    <a href="#planner">วางแผนเที่ยว</a>
                    <a href="#activities">กิจกรรมอาสา</a>
                    <button class="theme-toggle" id="theme-toggle" type="button"
                            aria-label="เปลี่ยนเป็นธีมมืด" aria-pressed="false">
                        <span class="theme-icon" aria-hidden="true">☾</span>
                        <span class="theme-label">ธีมมืด</span>
                    </button>
                    <a class="button button-dark" href="#join">มีส่วนร่วม <span aria-hidden="true">↗</span></a>
                </div>
            </nav>
        </div>
    </div>
    <aside class="alert-strip wrap" role="note">
        <span class="alert-symbol" aria-hidden="true">◆</span>
        <strong>ก่อนออกเดินทาง</strong>
        <span>ตรวจสอบประกาศ เส้นทาง และจุดบริการจากอุทยานก่อนทุกครั้ง</span>
        <a href="https://khaoyainationalpark.com/" target="_blank" rel="noopener noreferrer">ข้อมูลจากอุทยาน ↗</a>
    </aside>

    <main>
        <section class="hero wrap">
            <div class="hero-panel" id="hero-panel">
                <div class="hero-copy">
                    <p class="eyebrow"><span aria-hidden="true">✳</span> <span id="hero-eyebrow">ผืนป่ามรดกโลก</span></p>
                    <h1><span class="hero-title-main" id="hero-title-main">ธรรมชาติที่ชวนให้</span><span class="hero-title-accent" id="hero-title-accent">ค้นพบ</span></h1>
                    <p id="hero-description">สูดอากาศสดชื่น เรียนรู้ระบบนิเวศ และค้นพบวิธีเที่ยวเขาใหญ่อย่างเคารพธรรมชาติ</p>
                    <div class="hero-actions">
                        <a class="button" href="#planner">วางแผนการเดินทาง <span aria-hidden="true">↓</span></a>
                        <a class="text-link" href="#activities">ดูกิจกรรมอาสา</a>
                    </div>
                    <div class="hero-controls" aria-label="เลือกภาพแนะนำ">
                        <button class="slider-arrow" id="hero-previous" type="button" aria-label="ภาพก่อนหน้า">‹</button>
                        <div class="slide-indicators">
                            <button class="slide-dot" type="button" data-slide-index="0" aria-label="ภาพที่ 1" aria-pressed="true"></button>
                            <button class="slide-dot" type="button" data-slide-index="1" aria-label="ภาพที่ 2" aria-pressed="false"></button>
                            <button class="slide-dot" type="button" data-slide-index="2" aria-label="ภาพที่ 3" aria-pressed="false"></button>
                        </div>
                        <button class="slider-arrow" id="hero-next" type="button" aria-label="ภาพถัดไป">›</button>
                    </div>
                </div>
                <div class="hero-note">
                    <strong>เที่ยวป่าอย่างรับผิดชอบ</strong>
                    <span>ไม่ให้อาหารสัตว์ · ไม่ทิ้งขยะ · ทำตามคำแนะนำเจ้าหน้าที่</span>
                </div>
            </div>
        </section>

        <section class="park-overview wrap" id="explore">
            <div class="section-heading">
                <div>
                    <span class="section-kicker">EXPLORE THE WILD</span>
                    <h2>ทำความรู้จักผืนป่า ก่อนออกเดินทาง</h2>
                    <p>เก็บแรงบันดาลใจและเตรียมตัวให้พร้อมสำหรับการเที่ยวธรรมชาติอย่างรับผิดชอบ</p>
                </div>
            </div>
            <div class="park-card-grid">
                <article class="park-card">
                    <img src="https://images.unsplash.com/photo-1511497584788-876760111969?auto=format&fit=crop&w=900&q=85" alt="แนวป่าเขียวชอุ่ม" loading="lazy">
                    <div class="park-card-body">
                        <span>ระบบนิเวศ</span>
                        <h3>เรียนรู้ผืนป่า</h3>
                        <p>เดินชมธรรมชาติบนเส้นทางที่เปิดให้บริการ และสังเกตความหลากหลายโดยไม่เก็บหรือทำลาย</p>
                    </div>
                </article>
                <article class="park-card">
                    <img src="https://images.unsplash.com/photo-1444464666168-49d633b86797?auto=format&fit=crop&w=900&q=85" alt="นกป่าเกาะอยู่บนกิ่งไม้" loading="lazy">
                    <div class="park-card-body">
                        <span>สัตว์ป่า</span>
                        <h3>ชมอย่างเคารพ</h3>
                        <p>รักษาระยะห่าง งดให้อาหาร และไม่ส่งเสียงหรือใช้แสงรบกวนสัตว์ป่า</p>
                    </div>
                </article>
                <article class="park-card">
                    <img src="https://images.unsplash.com/photo-1470770841072-f978cf4d019e?auto=format&fit=crop&w=900&q=85" alt="ภูเขาและธรรมชาติในยามเช้า" loading="lazy">
                    <div class="park-card-body">
                        <span>เตรียมตัว</span>
                        <h3>เที่ยวอย่างปลอดภัย</h3>
                        <p>เช็กประกาศและสภาพอากาศ เตรียมอุปกรณ์ให้เหมาะสม และทำตามคำแนะนำเจ้าหน้าที่</p>
                    </div>
                </article>
            </div>
        </section>

        <section class="planner-section wrap" id="planner">
            <div class="section-heading">
                <div>
                    <span class="section-kicker">YOUR PARK DAY</span>
                    <h2>วางแผนวันเที่ยวในแบบคุณ</h2>
                    <p>เลือกสไตล์และระยะเวลา แล้วรับไอเดียแผนเที่ยวเบื้องต้นสำหรับเขาใหญ่</p>
                </div>
            </div>
            <div class="planner-panel">
                <div class="planner-controls">
                    <div>
                        <label for="trip-interest">วันนี้อยากสัมผัสอะไร</label>
                        <select id="trip-interest">
                            <option value="forest">เดินป่าและเรียนรู้ธรรมชาติ</option>
                            <option value="waterfall">น้ำตกและจุดชมวิว</option>
                            <option value="wildlife">สังเกตสัตว์ป่าอย่างปลอดภัย</option>
                        </select>
                    </div>
                    <div>
                        <label for="trip-length">ระยะเวลาเดินทาง</label>
                        <select id="trip-length">
                            <option value="one">เที่ยว 1 วัน</option>
                            <option value="two">เที่ยว 2 วัน</option>
                        </select>
                    </div>
                    <button class="button button-dark" id="build-plan" type="button">สร้างแผนเที่ยว <span aria-hidden="true">✦</span></button>
                    <p class="planner-note">แผนนี้เป็นไอเดียตัวอย่าง โปรดตรวจสอบประกาศ เส้นทาง และพื้นที่เปิดให้บริการจากอุทยานก่อนเดินทาง</p>
                </div>
                <div class="planner-result" id="trip-result" aria-live="polite">
                    <div class="plan-empty"><span aria-hidden="true">⌖</span><strong>แผนเที่ยวของคุณจะแสดงตรงนี้</strong><small>เลือกสไตล์ที่ชอบแล้วกด “สร้างแผนเที่ยว”</small></div>
                </div>
            </div>
        </section>

        <section class="section wrap" id="activities">
            <div class="section-heading">
                <div>
                    <span class="section-kicker">ลงมือทำไปด้วยกัน</span>
                    <h2>กิจกรรมอาสาในเขาใหญ่</h2>
                    <p>เลือกสิ่งที่ใช่สำหรับคุณ แล้วมาร่วมสร้างผลลัพธ์ที่ดีให้พื้นที่ธรรมชาติ</p>
                </div>
                <a class="text-link section-link" href="#join">ดูวิธีเข้าร่วม ↓</a>
            </div>
            <p class="planner-note" style="margin: -14px 0 20px;">กิจกรรม วันเวลา และจำนวนรับอาสาเป็นข้อมูลตัวอย่าง ไม่ใช่ประกาศจากอุทยาน โปรดยืนยันรายละเอียดก่อนเดินทาง</p>
            <div class="activity-toolbar">
                <div class="activity-tools-row">
                    <span class="activity-count">เลือกประเภทกิจกรรม หรือค้นหาจากแถบด้านบน</span>
                    <button class="saved-filter" id="show-favorites" type="button" aria-pressed="false">♡ รายการที่บันทึก <span id="saved-count">0</span></button>
                </div>
                <div class="filter-list" role="group" aria-label="กรองตามประเภทกิจกรรม">
                    <button class="filter-chip" type="button" data-filter="all" aria-pressed="true">ทั้งหมด</button>
                    {% for category in activity_categories %}
                    <button class="filter-chip" type="button" data-filter="{{ category }}" aria-pressed="false">{{ category }}</button>
                    {% endfor %}
                </div>
                <p class="activity-count" id="activity-count" aria-live="polite"></p>
            </div>
            <div class="activity-grid" id="activity-grid">
                {% for activity in activities %}
                <article class="activity-card" data-category="{{ activity.category }}" data-search="{{ activity.title }} {{ activity.description }} {{ activity.location }} {{ activity.category }}">
                    <div class="activity-image">
                        <img src="{{ activity.image }}" alt="ธรรมชาติในกิจกรรม{{ activity.category }}" loading="lazy">
                        <span class="tag">{{ activity.category }}</span>
                        <button class="favorite-button" type="button" data-favorite="{{ activity.id }}"
                                aria-label="บันทึกกิจกรรมนี้" aria-pressed="false">♡</button>
                    </div>
                    <div class="activity-content">
                        <h3>{{ activity.title }}</h3>
                        <p>{{ activity.description }}</p>
                        <div class="activity-meta">
                            <span><span aria-hidden="true">◷</span> {{ activity.date }}</span>
                            <span><span aria-hidden="true">⌖</span> {{ activity.location }}</span>
                        </div>
                        <div class="goal">{{ activity.goal }}</div>
                        <div class="activity-footer">
                            <span class="spots">รับอาสา {{ activity.spots }} คน</span>
                            <a href="#join" data-activity="{{ activity.id }}">ร่วมกิจกรรม ↗</a>
                        </div>
                    </div>
                </article>
                {% endfor %}
            </div>
            <p class="empty-state" id="activity-empty" hidden>ไม่พบกิจกรรมที่ตรงกับคำค้นหา ลองเปลี่ยนคำค้นหรือประเภทกิจกรรม</p>
        </section>

        <section class="impact-band" id="impact">
            <div class="impact-grid wrap">
                {% for item in impacts %}
                <div class="impact-item">
                    <div class="impact-num">{{ item.number }} <span style="font-size: 15px;">{{ item.unit }}</span></div>
                    <p>{{ item.title }}</p>
                </div>
                {% endfor %}
            </div>
        </section>

        <section class="section wrap" id="about">
            <div class="about-grid">
                <div>
                    <span class="section-kicker">เกี่ยวกับ{{ organization.name }}</span>
                    <h2>พื้นที่กลางที่เชื่อมคน กับธรรมชาติ</h2>
                    <p>{{ organization.about }} เราเชื่อว่าการดูแลธรรมชาติเริ่มต้นได้จากทุกคน ไม่ว่าคุณจะมีประสบการณ์มากน้อยแค่ไหน</p>
                    <p><strong>พื้นที่กิจกรรม:</strong> {{ organization.location }}</p>
                </div>
                <div class="steps">
                    {% for mem in team %}
                    <div class="step">
                        <span class="step-number">{{ loop.index }}</span>
                        <div>
                            <h3>{{ mem }}</h3>
                            <p>{% if loop.index == 1 %}เลือกกิจกรรมให้เหมาะกับเวลาและความสนใจ{% elif loop.index == 2 %}ชวนคนรอบตัว แล้วลงทะเบียนร่วมกิจกรรม{% else %}ลงมือดูแลธรรมชาติและแบ่งปันเรื่องราว{% endif %}</p>
                        </div>
                    </div>
                    {% endfor %}
                </div>
            </div>
        </section>

        <section class="join-section wrap" id="join">
            <div class="join-panel">
                <div>
                    <span class="eyebrow">เริ่มต้นได้เลย</span>
                    <h2>ธรรมชาติกำลังรอ<br>เพื่อนร่วมทีมอย่างคุณ</h2>
                    <p>เลือกกิจกรรมที่สนใจ แล้วฝากชื่อไว้เพื่อร่วมเป็นส่วนหนึ่งของชุมชนอาสา</p>
                </div>
                <form class="join-form" action="/join" method="post">
                    {% if form_error %}
                    <p class="message message-error" role="alert">{{ form_error }}</p>
                    {% endif %}
                    {% if success_message %}
                    <p class="message message-success" role="status">{{ success_message }}</p>
                    {% endif %}
                    <label for="name">ชื่อที่ใช้ติดต่อ</label>
                    <input id="name" name="name" type="text" maxlength="80" autocomplete="name" placeholder="กรอกชื่อของคุณ" required>
                    <label for="activity">กิจกรรมที่สนใจ</label>
                    <select id="activity" name="activity_id" required>
                        <option value="">เลือกกิจกรรม</option>
                        {% for activity in activities %}
                        <option value="{{ activity.id }}" {% if selected_activity == activity.id %}selected{% endif %}>{{ activity.title }}</option>
                        {% endfor %}
                    </select>
                    <button class="button button-dark" type="submit">ส่งความสนใจ <span aria-hidden="true">↗</span></button>
                    <p class="notice">เว็บไซต์ตัวอย่าง: รายชื่อจะอยู่ในหน่วยความจำของเซิร์ฟเวอร์ชั่วคราว และไม่ถูกส่งต่อ</p>
                </form>
            </div>
        </section>
    </main>

    <footer>
        <div class="footer-inner wrap">
            <strong>{{ organization.name }} · {{ organization.slogan }}</strong>
            <span>จัดทำโดย {{ student_name }} · {{ organization.location }}</span>
        </div>
    </footer>
    <script>
        const themeToggle = document.getElementById("theme-toggle");
        const themeIcon = themeToggle.querySelector(".theme-icon");
        const themeLabel = themeToggle.querySelector(".theme-label");

        function updateThemeControl(theme) {
            const isDark = theme === "dark";
            themeToggle.setAttribute("aria-pressed", String(isDark));
            themeToggle.setAttribute(
                "aria-label",
                isDark ? "เปลี่ยนเป็นธีมสว่าง" : "เปลี่ยนเป็นธีมมืด"
            );
            themeIcon.textContent = isDark ? "☀" : "☾";
            themeLabel.textContent = isDark ? "ธีมสว่าง" : "ธีมมืด";
        }

        updateThemeControl(document.documentElement.dataset.theme);
        themeToggle.addEventListener("click", function () {
            const nextTheme = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
            document.documentElement.dataset.theme = nextTheme;
            localStorage.setItem("green-film-theme", nextTheme);
            updateThemeControl(nextTheme);
        });

        const heroSlides = [
            {
                eyebrow: "ผืนป่ามรดกโลก",
                title: "ธรรมชาติที่ชวนให้",
                accent: "ค้นพบ",
                description: "สูดอากาศสดชื่น เรียนรู้ระบบนิเวศ และค้นพบวิธีเที่ยวเขาใหญ่อย่างเคารพธรรมชาติ",
                image: "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?auto=format&fit=crop&w=1800&q=90"
            },
            {
                eyebrow: "บ้านของสัตว์ป่า",
                title: "เว้นระยะให้",
                accent: "ชีวิตป่า",
                description: "สังเกตความมหัศจรรย์ของผืนป่าอย่างเงียบสงบ โดยไม่ให้อาหารและไม่รบกวนสัตว์",
                image: "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?auto=format&fit=crop&w=1800&q=90"
            },
            {
                eyebrow: "ร่วมเป็นพลังเล็ก ๆ",
                title: "เที่ยวอย่างใส่ใจ",
                accent: "ดูแลเขาใหญ่",
                description: "วางแผนทริปให้พอดี แล้วแบ่งเวลาเพื่อร่วมดูแลธรรมชาติไปพร้อมกัน",
                image: "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=1800&q=90"
            }
        ];
        let currentSlide = 0;
        const heroPanel = document.getElementById("hero-panel");
        const slideDots = Array.from(document.querySelectorAll(".slide-dot"));

        function showHeroSlide(index) {
            currentSlide = (index + heroSlides.length) % heroSlides.length;
            const slide = heroSlides[currentSlide];
            heroPanel.style.backgroundImage = 'url("' + slide.image + '")';
            document.getElementById("hero-eyebrow").textContent = slide.eyebrow;
            document.getElementById("hero-title-main").textContent = slide.title;
            document.getElementById("hero-title-accent").textContent = slide.accent;
            document.getElementById("hero-description").textContent = slide.description;
            slideDots.forEach(function (dot, dotIndex) {
                dot.setAttribute("aria-pressed", String(dotIndex === currentSlide));
            });
        }

        document.getElementById("hero-previous").addEventListener("click", function () {
            showHeroSlide(currentSlide - 1);
        });
        document.getElementById("hero-next").addEventListener("click", function () {
            showHeroSlide(currentSlide + 1);
        });
        slideDots.forEach(function (dot) {
            dot.addEventListener("click", function () {
                showHeroSlide(Number(dot.dataset.slideIndex));
            });
        });

        const tripPlans = {
            forest: {
                one: {
                    title: "หนึ่งวันในเส้นทางสีเขียว",
                    stops: [
                        ["เริ่มต้น", "แวะศูนย์บริการนักท่องเที่ยว", "ตรวจสอบประกาศและขอคำแนะนำเรื่องเส้นทางที่เปิดให้บริการ"],
                        ["ช่วงเช้า", "เดินเส้นทางศึกษาธรรมชาติ", "เลือกเส้นทางให้เหมาะกับสภาพร่างกายและเดินตามป้ายแนะนำ"],
                        ["ช่วงบ่าย", "พักและเก็บภาพความทรงจำ", "พักในจุดที่อนุญาต และนำขยะทั้งหมดออกจากพื้นที่"]
                    ]
                },
                two: {
                    title: "สองวันสำหรับคนรักผืนป่า",
                    stops: [
                        ["วันแรก", "เริ่มที่ศูนย์บริการนักท่องเที่ยว", "เช็กประกาศล่าสุด แล้วเลือกเส้นทางธรรมชาติที่เปิดให้เข้าชม"],
                        ["วันที่สอง", "ออกสำรวจอย่างไม่รบกวน", "สังเกตพรรณไม้และสัตว์จากระยะปลอดภัย พร้อมทำตามคำแนะนำเจ้าหน้าที่"],
                        ["ก่อนกลับ", "ทบทวนร่องรอยของเรา", "เก็บขยะให้ครบและตรวจของใช้ก่อนออกจากพื้นที่"]
                    ]
                }
            },
            waterfall: {
                one: {
                    title: "วันพักใจไปกับสายน้ำ",
                    stops: [
                        ["เริ่มต้น", "เช็กจุดหมายและสภาพอากาศ", "สอบถามเจ้าหน้าที่ว่าน้ำตกหรือจุดชมวิวใดเปิดให้บริการ"],
                        ["ช่วงกลางวัน", "เที่ยวชมตามเส้นทางที่กำหนด", "สวมรองเท้าที่เหมาะสม ไม่ลงเล่นน้ำในจุดห้ามหรือช่วงที่ไม่ปลอดภัย"],
                        ["ก่อนกลับ", "พักในพื้นที่ที่จัดไว้", "เก็บขยะและออกจากเส้นทางก่อนเวลาเย็น"]
                    ]
                },
                two: {
                    title: "สองวันช้า ๆ ใกล้ชิดธรรมชาติ",
                    stops: [
                        ["วันแรก", "เลือกจุดชมธรรมชาติที่เปิด", "ตรวจประกาศก่อนเดินทางและทำตามคำแนะนำของอุทยาน"],
                        ["วันที่สอง", "เดินชมเส้นทางใกล้สายน้ำ", "อยู่บนทางเดิน ไม่ทิ้งสิ่งของลงแหล่งน้ำ"],
                        ["ก่อนกลับ", "แวะจุดบริการนักท่องเที่ยว", "ตรวจสอบสัมภาระและนำขยะกลับออกไป"]
                    ]
                }
            },
            wildlife: {
                one: {
                    title: "หนึ่งวันเรียนรู้ชีวิตสัตว์ป่า",
                    stops: [
                        ["เริ่มต้น", "เรียนรู้กติกาการชมสัตว์", "สอบถามเจ้าหน้าที่เรื่องพื้นที่และช่วงเวลาที่เหมาะสม"],
                        ["ช่วงสังเกต", "ชมจากจุดที่อนุญาตเท่านั้น", "ไม่ให้อาหาร ไม่ส่งเสียงดัง และไม่เข้าใกล้สัตว์ป่า"],
                        ["ก่อนกลับ", "บันทึกสิ่งที่พบอย่างรับผิดชอบ", "ถ่ายภาพจากระยะปลอดภัยและไม่เปิดเผยตำแหน่งสัตว์หายาก"]
                    ]
                },
                two: {
                    title: "สองวันเปิดโลกธรรมชาติ",
                    stops: [
                        ["วันแรก", "ทำความรู้จักระบบนิเวศ", "เริ่มจากนิทรรศการหรือข้อมูลที่ศูนย์บริการนักท่องเที่ยว"],
                        ["วันที่สอง", "สังเกตธรรมชาติจากระยะปลอดภัย", "อยู่ในพื้นที่ที่กำหนดและปฏิบัติตามคำแนะนำเจ้าหน้าที่"],
                        ["ก่อนกลับ", "แบ่งปันความรู้ ไม่รบกวนถิ่นอาศัย", "หลีกเลี่ยงการเผยแพร่พิกัดสัตว์ป่าที่อาจเสี่ยงต่อความปลอดภัย"]
                    ]
                }
            }
        };

        document.getElementById("build-plan").addEventListener("click", function () {
            const interest = document.getElementById("trip-interest").value;
            const length = document.getElementById("trip-length").value;
            const plan = tripPlans[interest][length];
            const result = document.getElementById("trip-result");
            const title = document.createElement("h3");
            const list = document.createElement("ol");
            const disclaimer = document.createElement("p");

            title.className = "plan-title";
            title.textContent = plan.title;
            list.className = "plan-list";
            plan.stops.forEach(function (stop) {
                const item = document.createElement("li");
                const time = document.createElement("span");
                const details = document.createElement("div");
                const name = document.createElement("strong");
                const description = document.createElement("p");

                item.className = "plan-stop";
                time.className = "plan-time";
                time.textContent = stop[0];
                name.textContent = stop[1];
                description.textContent = stop[2];
                details.append(name, description);
                item.append(time, details);
                list.append(item);
            });
            disclaimer.className = "planner-disclaimer";
            disclaimer.textContent = "แผนตัวอย่างเท่านั้น โปรดตรวจสอบประกาศและข้อมูลการเดินทางจากอุทยานก่อนออกเดินทาง";
            result.replaceChildren(title, list, disclaimer);
        });

        const activityCards = Array.from(document.querySelectorAll(".activity-card"));
        const searchInput = document.getElementById("activity-search");
        const filterButtons = Array.from(document.querySelectorAll("[data-filter]"));
        const showFavoritesButton = document.getElementById("show-favorites");
        const savedCount = document.getElementById("saved-count");
        const activityCount = document.getElementById("activity-count");
        const emptyState = document.getElementById("activity-empty");
        let activeCategory = "all";
        let favoritesOnly = false;
        const savedActivities = new Set();

        function updateActivityList() {
            const query = searchInput.value.trim().toLocaleLowerCase();
            let visibleCount = 0;
            activityCards.forEach(function (card) {
                const matchesText = card.dataset.search.toLocaleLowerCase().includes(query);
                const matchesCategory = activeCategory === "all" || card.dataset.category === activeCategory;
                const matchesFavorite = !favoritesOnly || savedActivities.has(card.querySelector("[data-favorite]").dataset.favorite);
                card.hidden = !(matchesText && matchesCategory && matchesFavorite);
                if (!card.hidden) visibleCount += 1;
            });
            activityCount.textContent = "แสดงกิจกรรม " + visibleCount + " รายการ";
            emptyState.hidden = visibleCount > 0;
        }

        function updateSavedActivities() {
            activityCards.forEach(function (card) {
                const button = card.querySelector("[data-favorite]");
                const activityId = button.dataset.favorite;
                const isSaved = savedActivities.has(activityId);
                button.textContent = isSaved ? "♥" : "♡";
                button.setAttribute("aria-pressed", String(isSaved));
                button.setAttribute("aria-label", isSaved ? "นำกิจกรรมออกจากรายการบันทึก" : "บันทึกกิจกรรมนี้");
            });
            savedCount.textContent = String(savedActivities.size);
            showFavoritesButton.setAttribute("aria-pressed", String(favoritesOnly));
            updateActivityList();
        }

        activityCards.forEach(function (card) {
            const button = card.querySelector("[data-favorite]");
            const activityId = button.dataset.favorite;
            const storageKey = "green-film-favorite-" + activityId;
            if (localStorage.getItem(storageKey) === "1") savedActivities.add(activityId);
            button.addEventListener("click", function () {
                if (savedActivities.has(activityId)) {
                    savedActivities.delete(activityId);
                    localStorage.removeItem(storageKey);
                } else {
                    savedActivities.add(activityId);
                    localStorage.setItem(storageKey, "1");
                }
                updateSavedActivities();
            });
        });

        filterButtons.forEach(function (button) {
            button.addEventListener("click", function () {
                activeCategory = button.dataset.filter;
                filterButtons.forEach(function (filter) {
                    filter.setAttribute("aria-pressed", String(filter === button));
                });
                updateActivityList();
            });
        });
        searchInput.addEventListener("input", updateActivityList);
        document.getElementById("quick-search-submit").addEventListener("click", function () {
            document.getElementById("activities").scrollIntoView({ behavior: "smooth" });
            searchInput.focus();
        });
        searchInput.addEventListener("keydown", function (event) {
            if (event.key === "Enter") {
                event.preventDefault();
                document.getElementById("activities").scrollIntoView({ behavior: "smooth" });
            }
        });
        showFavoritesButton.addEventListener("click", function () {
            favoritesOnly = !favoritesOnly;
            updateSavedActivities();
        });
        updateSavedActivities();

        document.querySelectorAll("[data-activity]").forEach(function (link) {
            link.addEventListener("click", function () {
                document.getElementById("activity").value = link.dataset.activity;
            });
        });
    </script>
</body>
</html>
"""


def render_page(form_error=None, success_message=None, selected_activity=""):
    return render_template_string(
        PAGE,
        organization=organization,
        activities=activities,
        activity_categories=activity_categories,
        impacts=impacts,
        team=team,
        student_name=student_name,
        form_error=form_error,
        success_message=success_message,
        selected_activity=selected_activity
    )


@app.route("/")
def index():
    return render_page()


@app.route("/join", methods=["POST"])
def join():
    name = request.form.get("name", "").strip()
    activity_id = request.form.get("activity_id", "")
    selected_activity = next(
        (activity for activity in activities if activity["id"] == activity_id),
        None
    )

    if not name or len(name) > 80:
        form_error = "กรุณากรอกชื่อไม่เกิน 80 ตัวอักษร"
        success_message = None
    elif selected_activity is None:
        form_error = "กรุณาเลือกกิจกรรมจากรายการ"
        success_message = None
    else:
        SIGNUPS.append({"name": name, "activity_id": activity_id})
        form_error = None
        success_message = f"ขอบคุณคุณ{name} ที่สนใจ “{selected_activity['title']}”"

    return render_template_string(
        PAGE,
        organization=organization,
        activities=activities,
        activity_categories=activity_categories,
        impacts=impacts,
        team=team,
        student_name=student_name,
        form_error=form_error,
        success_message=success_message,
        selected_activity=activity_id
    )

if __name__ == "__main__":
    app.run(debug=True)