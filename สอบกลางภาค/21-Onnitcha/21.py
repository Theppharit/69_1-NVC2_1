from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

# 1. ตัวแปรข้อมูลธุรกิจ (Business Data Variables)
BRAND_INFO = {
    "name": "EcoLife Zero Waste",
    "tagline": "เปลี่ยนทุกการช้อป ให้โลกน่าอยู่ขึ้นกว่าเดิม",
    "description": "ร้านค้าปลีกไร้ขยะและสถานีเติมผลิตภัณฑ์ออร์แกนิก (Refill Station) เพื่อลดการใช้บรรจุภัณฑ์พลาสติกแบบใช้ครั้งเดียวทิ้ง สร้างรายได้ควบคู่กับการฟื้นฟูสิ่งแวดล้อมอย่างยั่งยืน",
    "founder": "ทีมผู้ก่อตั้ง EcoLife Thailand",
    "location": "123 ถนนมิตรภาพ ตำบลในเมือง อำเภอเมือง จังหวัดนครราชสีมา 30000",
    "contact_email": "hello@ecolife-zerowaste.co.th",
    "contact_phone": "044-123-456"
}

# 2. ตัวแปรสถิติผลกระทบเชิงบวกต่อสิ่งแวดล้อม (Environmental Impact)
IMPACT_STATS = [
    {"label": "ขวดพลาสติกที่ลดได้", "value": "14,850", "unit": "ใบ", "icon": "♻️"},
    {"label": "ลดการปล่อยก๊าซคาร์บอน", "value": "3,240", "unit": "kgCO2e", "icon": "🌱"},
    {"label": "ลูกค้าที่ร่วมเปลี่ยนโลก", "value": "1,920", "unit": "คน", "icon": "💚"},
    {"label": "ต้นไม้ที่ปลูกคืนสู่ป่า", "value": "450", "unit": "ต้น", "icon": "🌳"}
]

# 3. ตัวแปรรายการสินค้ารักษ์โลก (Products List)
PRODUCTS = [
    {
        "id": 1,
        "name": "ชุดแปรงสีฟันไม้ไผ่ออร์แกนิก (4 ด้าม)",
        "category": "ของใช้ส่วนตัว",
        "price": 180,
        "plastic_saved_grams": 80,
        "badge": "ขายดี",
        "image": "https://images.unsplash.com/photo-1607613009820-a29f7bb81c04?auto=format&fit=crop&w=600&q=80",
        "description": "ด้ามทำจากไม้ไผ่ธรรมชาติ 100% ย่อยสลายได้เองตามธรรมชาติ ขนแปรงนุ่มผสมผงถ่านไม้ไผ่"
    },
    {
        "id": 2,
        "name": "น้ำยาล้างจานสูตรมะกรูดออร์แกนิก (Refill 1 ลิตร)",
        "category": "ผลิตภัณฑ์เติม (Refill)",
        "price": 95,
        "plastic_saved_grams": 120,
        "badge": "ลดขยะ 100%",
        "image": "https://images.unsplash.com/photo-1585421514738-01798e348b17?auto=format&fit=crop&w=600&q=80",
        "description": "นำขวดมาเติมที่ร้านหรือสั่งแบบถุงเติมชีวภาพ ไร้สารเคมีตกค้าง เป็นมิตรต่อแหล่งน้ำ"
    },
    {
        "id": 3,
        "name": "ถุงผ้าฝ้ายดิบอเนกประสงค์ (ไซส์ใหญ่)",
        "category": "ไลฟ์สไตล์",
        "price": 150,
        "plastic_saved_grams": 250,
        "badge": "แนะนำ",
        "image": "https://images.unsplash.com/photo-1597484661643-2f5fef640dd1?auto=format&fit=crop&w=600&q=80",
        "description": "ผ้าฝ้ายทอมือไม่ฟอกสี ทนทาน รับน้ำหนักได้ถึง 15 กก. ใช้แทนถุงพลาสติกได้มากกว่า 500 ครั้ง"
    },
    {
        "id": 4,
        "name": "ชุดหลอดสแตนเลสพร้อมแปรงล้างและซองผ้า",
        "category": "ของใช้ส่วนตัว",
        "price": 120,
        "plastic_saved_grams": 150,
        "badge": "พกพาสะดวก",
        "image": "https://images.unsplash.com/photo-1572635196237-14b3f281503f?auto=format&fit=crop&w=600&q=80",
        "description": "สแตนเลสเกรดอาหาร (Food Grade 304) ไม่เป็นสนิม ใช้ซ้ำได้ตลอดชีวิต"
    },
    {
        "id": 5,
        "name": "สบู่แชมพูก้อนธรรมชาติ (Shampoo Bar)",
        "category": "ของใช้ส่วนตัว",
        "price": 220,
        "plastic_saved_grams": 95,
        "badge": "ไร้ขวดพลาสติก",
        "image": "https://images.unsplash.com/photo-1600857062241-98e5dba7f214?auto=format&fit=crop&w=600&q=80",
        "description": "สกัดจากน้ำมันมะพร้าวและอัญชัน 1 ก้อนใช้ได้นานเทียบเท่าแชมพูขวด 2 ขวด"
    },
    {
        "id": 6,
        "name": "กล่องข้าวเยื่อไผ่ธรรมชาติ พร้อมช้อนส้อม",
        "category": "บรรจุภัณฑ์อาหาร",
        "price": 290,
        "plastic_saved_grams": 300,
        "badge": "รักษ์โลก",
        "image": "https://images.unsplash.com/photo-1584346133934-a3afd2a33c4c?auto=format&fit=crop&w=600&q=80",
        "description": "ทนความร้อน เข้าไมโครเวฟได้ ปลอดสาร BPA ลดขยะกล่องโฟมและกล่องพลาสติกใส่อาหาร"
    }
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="th" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ brand.name }} - {{ brand.tagline }}</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        body { font-family: 'Prompt', sans-serif; }
    </style>
</head>
<body class="bg-stone-50 text-stone-800">
    <nav class="bg-emerald-900/95 backdrop-blur-md text-white sticky top-0 z-50 shadow-md">
        <div class="max-w-6xl mx-auto px-4 py-3.5 flex justify-between items-center">
            <a href="#" class="flex items-center gap-2.5">
                <span class="text-2xl">🌿</span>
                <div>
                    <span class="font-bold text-lg tracking-wide text-emerald-300 block leading-none">{{ brand.name }}</span>
                    <span class="text-[11px] text-emerald-100/80">Zero Waste & Refill Store</span>
                </div>
            </a>
            <div class="hidden md:flex items-center gap-6 text-sm font-medium text-emerald-100">
                <a href="#about" class="hover:text-amber-300 transition">พันธกิจของเรา</a>
                <a href="#impact" class="hover:text-amber-300 transition">ผลกระทบเชิงบวก</a>
                <a href="#products" class="hover:text-amber-300 transition">สินค้ารักษ์โลก</a>
                <a href="#contact" class="hover:text-amber-300 transition">ติดต่อเรา</a>
            </div>
            <button onclick="toggleCart()" class="relative bg-emerald-700 hover:bg-emerald-600 px-4 py-2 rounded-full text-sm font-medium flex items-center gap-2 transition shadow">
                <span>🛒 ตะกร้า</span>
                <span id="cart-count" class="bg-amber-400 text-emerald-950 font-bold text-xs px-2 py-0.5 rounded-full">0</span>
            </button>
        </div>
    </nav>

    <header class="relative bg-gradient-to-br from-emerald-950 via-emerald-900 to-teal-800 text-white py-16 md:py-24 overflow-hidden">
        <div class="max-w-6xl mx-auto px-4 grid md:grid-cols-2 gap-10 items-center relative z-10">
            <div>
                <span class="inline-block bg-emerald-800/80 border border-emerald-500/40 text-emerald-200 text-xs font-medium px-3.5 py-1.5 rounded-full mb-4">
                    🌍 ธุรกิจเพื่อสิ่งแวดล้อม (Social Enterprise)
                </span>
                <h1 class="text-3xl md:text-5xl font-bold leading-tight mb-4">{{ brand.tagline }}</h1>
                <p class="text-emerald-100/90 text-sm md:text-base leading-relaxed mb-8">{{ brand.description }}</p>
                <div class="flex flex-wrap gap-3">
                    <a href="#products" class="bg-amber-400 hover:bg-amber-300 text-emerald-950 font-semibold px-6 py-3 rounded-xl shadow-lg transition">เลือกช้อปสินค้ารักษ์โลก</a>
                    <a href="#impact" class="bg-white/10 hover:bg-white/20 text-white border border-white/20 font-medium px-6 py-3 rounded-xl transition">ดูผลลัพธ์ด้านสิ่งแวดล้อม</a>
                </div>
            </div>
            <div class="hidden md:block">
                <div class="relative rounded-3xl overflow-hidden shadow-2xl border-4 border-emerald-700/50">
                    <img src="https://images.unsplash.com/photo-1542601906990-b4d3fb778b09?auto=format&fit=crop&w=800&q=80" alt="Zero Waste Lifestyle" class="w-full h-80 object-cover">
                    <div class="absolute bottom-0 inset-x-0 bg-gradient-to-t from-black/80 to-transparent p-5">
                        <p class="text-sm font-medium text-emerald-300">ทุกการสั่งซื้อ = ร่วมสมทบทุนปลูกป่า 5% ของกำไร</p>
                    </div>
                </div>
            </div>
        </div>
    </header>

    <section id="impact" class="max-w-6xl mx-auto px-4 -mt-10 relative z-20">
        <div class="grid grid-cols-2 md:grid-cols-4 gap-4">
            {% for stat in impact_stats %}
            <div class="bg-white rounded-2xl p-5 shadow-md border border-stone-100 text-center">
                <div class="text-3xl mb-2">{{ stat.icon }}</div>
                <div class="text-2xl md:text-3xl font-bold text-emerald-800">{{ stat.value }} <span class="text-sm font-normal text-stone-500">{{ stat.unit }}</span></div>
                <p class="text-xs md:text-sm text-stone-600 mt-1">{{ stat.label }}</p>
            </div>
            {% endfor %}
        </div>
    </section>

    <section id="about" class="max-w-6xl mx-auto px-4 py-16">
        <div class="bg-emerald-50/80 border border-emerald-200/70 rounded-3xl p-6 md:p-10 grid md:grid-cols-3 gap-8 items-center">
            <div class="md:col-span-2">
                <h2 class="text-2xl font-bold text-emerald-950 mb-3">โมเดลธุรกิจสร้างรายได้ควบคู่การรักษ์โลก</h2>
                <p class="text-stone-700 text-sm md:text-base leading-relaxed mb-4">
                    <strong>{{ brand.name }}</strong> ก่อตั้งโดย <em>{{ brand.founder }}</em> เพื่อแก้ปัญหาขยะพลาสติกในชุมชนเมือง 
                    เราจำหน่ายผลิตภัณฑ์ทดแทนพลาสติกที่ย่อยสลายได้ และให้บริการจุดเติมน้ำยาทำความสะอาด (Refill) ในราคาที่ประหยัดกว่าท้องตลาด 20%
                </p>
                <div class="grid sm:grid-cols-3 gap-3 text-xs font-medium text-emerald-900">
                    <div class="bg-white p-3 rounded-xl shadow-sm">✅ ลดขยะพลาสติกตั้งแต่ต้นทาง</div>
                    <div class="bg-white p-3 rounded-xl shadow-sm">✅ สนับสนุนวิสาหกิจชุมชนท้องถิ่น</div>
                    <div class="bg-white p-3 rounded-xl shadow-sm">✅ จัดส่งแบบไร้พลาสติก</div>
                </div>
            </div>
            <div class="bg-white p-6 rounded-2xl shadow-sm border border-emerald-100">
                <h3 class="font-bold text-emerald-900 mb-2">🌱 เครื่องคำนวณการลดขยะ</h3>
                <p class="text-xs text-stone-500 mb-4">คำนวณปริมาณขยะพลาสติกที่คุณช่วยลดได้ทันทีเมื่อเลือกสินค้า</p>
                <div class="bg-emerald-900 text-white p-4 rounded-xl text-center">
                    <span class="text-xs text-emerald-200 block">ขยะพลาสติกที่คุณลดได้ในตะกร้านี้</span>
                    <span id="live-plastic-saved" class="text-2xl font-bold text-amber-300">0</span> <span class="text-xs">กรัม</span>
                </div>
            </div>
        </div>
    </section>

    <section id="products" class="max-w-6xl mx-auto px-4 pb-20">
        <div class="flex flex-col md:flex-row md:items-end justify-between mb-8 gap-4">
            <div>
                <span class="text-emerald-700 font-semibold text-xs uppercase tracking-wider">Eco-Friendly Catalog</span>
                <h2 class="text-2xl md:text-3xl font-bold text-stone-900 mt-1">สินค้ารักษ์โลก & จุดเติมผลิตภัณฑ์</h2>
            </div>
            <div class="flex flex-wrap gap-2">
                <button onclick="filterCategory('ALL')" class="bg-emerald-800 text-white px-4 py-1.5 rounded-full text-xs font-medium">ทั้งหมด</button>
                <button onclick="filterCategory('ของใช้ส่วนตัว')" class="bg-white text-stone-600 border border-stone-200 px-4 py-1.5 rounded-full text-xs font-medium">ของใช้ส่วนตัว</button>
                <button onclick="filterCategory('ผลิตภัณฑ์เติม (Refill)')" class="bg-white text-stone-600 border border-stone-200 px-4 py-1.5 rounded-full text-xs font-medium">ผลิตภัณฑ์เติม (Refill)</button>
                <button onclick="filterCategory('บรรจุภัณฑ์อาหาร')" class="bg-white text-stone-600 border border-stone-200 px-4 py-1.5 rounded-full text-xs font-medium">บรรจุภัณฑ์อาหาร</button>
            </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
            {% for item in products %}
            <div class="product-card bg-white rounded-2xl overflow-hidden shadow-sm border border-stone-200/80 flex flex-col justify-between" data-category="{{ item.category }}">
                <div>
                    <div class="relative h-52 bg-stone-200">
                        <img src="{{ item.image }}" alt="{{ item.name }}" class="w-full h-full object-cover">
                        <span class="absolute top-3 left-3 bg-emerald-800/90 text-white text-[11px] font-medium px-2.5 py-1 rounded-lg">{{ item.badge }}</span>
                        <span class="absolute bottom-3 right-3 bg-white/95 text-emerald-900 text-[11px] font-semibold px-2.5 py-1 rounded-lg shadow-sm">♻️ ลดขยะ {{ item.plastic_saved_grams }} ก.</span>
                    </div>
                    <div class="p-5">
                        <span class="text-xs text-emerald-700 font-medium">{{ item.category }}</span>
                        <h3 class="font-bold text-stone-900 text-base mt-1 mb-2">{{ item.name }}</h3>
                        <p class="text-xs text-stone-500 leading-relaxed">{{ item.description }}</p>
                    </div>
                </div>
                <div class="px-5 pb-5 pt-3 border-t border-stone-100 flex items-center justify-between">
                    <div>
                        <span class="text-xs text-stone-400 block">ราคา</span>
                        <span class="text-lg font-bold text-emerald-800">฿{{ item.price }}</span>
                    </div>
                    <button onclick="addToCart({{ item.id }}, '{{ item.name }}', {{ item.price }}, {{ item.plastic_saved_grams }})" class="bg-emerald-800 hover:bg-emerald-700 text-white text-xs font-medium px-4 py-2.5 rounded-xl transition">
                        + เพิ่มลงตะกร้า
                    </button>
                </div>
            </div>
            {% endfor %}
        </div>
    </section>

    <footer id="contact" class="bg-stone-900 text-stone-300 py-12">
        <div class="max-w-6xl mx-auto px-4 grid md:grid-cols-3 gap-8 text-sm">
            <div>
                <h4 class="text-white font-bold text-lg mb-3">🌿 {{ brand.name }}</h4>
                <p class="text-stone-400 text-xs leading-relaxed">{{ brand.description }}</p>
            </div>
            <div>
                <h4 class="text-white font-semibold mb-3">ข้อมูลติดต่อหน้าร้าน</h4>
                <p class="text-xs text-stone-400 mb-1">📍 {{ brand.location }}</p>
                <p class="text-xs text-stone-400 mb-1">📞 โทร: {{ brand.contact_phone }}</p>
                <p class="text-xs text-stone-400">✉️ อีเมล: {{ brand.contact_email }}</p>
            </div>
            <div>
                <h4 class="text-white font-semibold mb-3">พัฒนาด้วยเทคโนโลยี</h4>
                <p class="text-xs text-stone-400">พัฒนาด้วยภาษา Python (Flask Framework), HTML5 และ CSS (Tailwind CSS)</p>
            </div>
        </div>
    </footer>

    <div id="cart-modal" class="fixed inset-0 bg-black/60 backdrop-blur-sm z-50 hidden flex items-center justify-center p-4">
        <div class="bg-white rounded-3xl max-w-md w-full p-6 shadow-2xl">
            <div class="flex justify-between items-center border-b border-stone-100 pb-3 mb-4">
                <h3 class="font-bold text-lg text-stone-900">🛒 ตะกร้าสินค้ารักษ์โลก</h3>
                <button onclick="toggleCart()" class="text-stone-400 hover:text-stone-700 text-xl font-bold">&times;</button>
            </div>
            <div id="cart-items" class="space-y-3 max-h-60 overflow-y-auto mb-4 text-sm">
                <p class="text-center text-stone-400 py-6">ยังไม่มีสินค้าในตะกร้า</p>
            </div>
            <div class="bg-emerald-50 rounded-2xl p-4 mb-4 space-y-1.5 text-sm">
                <div class="flex justify-between text-emerald-900">
                    <span>ขยะพลาสติกที่ลดได้รวม:</span>
                    <span class="font-bold"><span id="modal-plastic">0</span> กรัม</span>
                </div>
                <div class="flex justify-between text-stone-900 font-bold text-base pt-1 border-t border-emerald-200/60">
                    <span>ยอดชำระทั้งหมด:</span>
                    <span class="text-emerald-800">฿<span id="modal-total">0</span></span>
                </div>
            </div>
            <button onclick="checkoutOrder()" class="w-full bg-emerald-800 hover:bg-emerald-700 text-white font-semibold py-3 rounded-xl shadow transition">ยืนยันการสั่งซื้อ</button>
        </div>
    </div>

    <script>
        let cart = [];
        function addToCart(id, name, price, plastic) {
            const existing = cart.find(item => item.id === id);
            if (existing) { existing.qty += 1; } else { cart.push({ id, name, price, plastic, qty: 1 }); }
            updateCartUI();
        }
        function removeFromCart(id) {
            cart = cart.filter(item => item.id !== id);
            updateCartUI();
        }
        function updateCartUI() {
            const countEl = document.getElementById('cart-count');
            const itemsEl = document.getElementById('cart-items');
            const totalEl = document.getElementById('modal-total');
            const plasticEl = document.getElementById('modal-plastic');
            const livePlasticEl = document.getElementById('live-plastic-saved');
            let totalQty = 0, totalPrice = 0, totalPlastic = 0;
            if (cart.length === 0) {
                itemsEl.innerHTML = '<p class="text-center text-stone-400 py-6">ยังไม่มีสินค้าในตะกร้า</p>';
            } else {
                itemsEl.innerHTML = '';
                cart.forEach(item => {
                    totalQty += item.qty;
                    totalPrice += item.price * item.qty;
                    totalPlastic += item.plastic * item.qty;
                    itemsEl.innerHTML += `
                        <div class="flex justify-between items-center bg-stone-50 p-3 rounded-xl">
                            <div>
                                <p class="font-medium text-stone-800 text-xs">${item.name}</p>
                                <p class="text-xs text-emerald-700">฿${item.price} x ${item.qty} (ลดขยะ ${item.plastic * item.qty} ก.)</p>
                            </div>
                            <button onclick="removeFromCart(${item.id})" class="text-rose-500 text-xs font-medium">ลบ</button>
                        </div>`;
                });
            }
            countEl.innerText = totalQty;
            totalEl.innerText = totalPrice.toLocaleString();
            plasticEl.innerText = totalPlastic.toLocaleString();
            livePlasticEl.innerText = totalPlastic.toLocaleString();
        }
        function toggleCart() { document.getElementById('cart-modal').classList.toggle('hidden'); }
        function filterCategory(category) {
            document.querySelectorAll('.product-card').forEach(card => {
                card.classList.toggle('hidden', category !== 'ALL' && card.dataset.category !== category);
            });
        }
        function checkoutOrder() {
            if (cart.length === 0) return;
            fetch('/api/order', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ items: cart })
            })
            .then(res => res.json())
            .then(data => {
                document.getElementById('cart-items').innerHTML = `
                    <div class="bg-emerald-100 border border-emerald-300 text-emerald-900 p-4 rounded-xl text-center">
                        <p class="font-bold text-base mb-1">🎉 สั่งซื้อสำเร็จ!</p>
                        <p class="text-xs">${data.message}</p>
                    </div>`;
                cart = [];
                document.getElementById('cart-count').innerText = '0';
                document.getElementById('live-plastic-saved').innerText = '0';
            });
        }
    </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE, brand=BRAND_INFO, impact_stats=IMPACT_STATS, products=PRODUCTS)

@app.route("/api/order", methods=["POST"])
def create_order():
    data = request.get_json()
    items = data.get("items", [])
    total_amount = sum(item["price"] * item["qty"] for item in items)
    total_plastic_saved = sum(item["plastic"] * item["qty"] for item in items)
    return jsonify({
        "status": "success",
        "message": f"ขอบคุณที่ร่วมรักษ์โลก! ยอดสั่งซื้อ ฿{total_amount:,} ช่วยลดขยะพลาสติกได้ {total_plastic_saved:,} กรัม"
    })

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)