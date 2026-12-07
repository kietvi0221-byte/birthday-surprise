from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os
import webbrowser
import threading

ROOT = Path(__file__).resolve().parent
HTML_FILE = ROOT / "index.html"

PAGE = r"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#fbe1e9">
<title>A Little Birthday Surprise 🎀</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --pink: #fbe1e9;
    --dark: #c87999;
    --cream: #fff8ef;
    --brown: #76555e;
    --white: #fffdfb;
}

* { box-sizing: border-box; }

body {
    margin: 0;
    min-height: 100vh;
    color: var(--brown);
    background:
        radial-gradient(circle at 10% 20%, #ffffffaa 0 3px, transparent 4px),
        linear-gradient(135deg, #fbe1e9, #fff1e5);
    font-family: 'Quicksand', sans-serif;
}

button, input { font: inherit; }

button { cursor: pointer; }

.toolbar {
    position: fixed;
    z-index: 10;
    top: 14px;
    right: 14px;
    display: flex;
    gap: 7px;
}

.toolbar button {
    border: 1px solid #eccbd5;
    background: #fffaf8;
    color: var(--brown);
    padding: 9px 12px;
    border-radius: 25px;
    font-size: 12px;
}

.screen {
    display: none;
    min-height: 100vh;
    padding: 80px 16px 35px;
    align-items: center;
    justify-content: center;
}

.screen.active {
    display: flex;
    animation: appear .4s ease;
}

@keyframes appear {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}

.paper {
    width: min(100%, 600px);
    padding: 42px 28px;
    text-align: center;
    background: #fffdfbf2;
    border: 1px solid #f2dce2;
    border-radius: 25px;
    box-shadow: 0 18px 55px #9e68751c;
}

.welcome { max-width: 460px; }

h1 {
    color: #b96f8c;
    font-family: 'Playfair Display', serif;
    font-size: clamp(30px, 6vw, 43px);
    margin: 15px 0;
}

.small {
    color: #bd8a9c;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
}

.bow { font-size: 43px; }

.gift {
    font-size: 100px;
    margin: 25px 0;
    animation: float 2.5s ease-in-out infinite;
}

@keyframes float {
    50% { transform: translateY(-9px); }
}

.primary {
    padding: 14px 30px;
    color: white;
    font-weight: 700;
    background: var(--dark);
    border: 0;
    border-radius: 30px;
    box-shadow: 0 5px 16px #d98eaa44;
    transition: .2s;
}

.primary:hover { transform: translateY(-3px); }
.primary:active { transform: scale(.96); }
.primary:disabled { opacity: .6; cursor: wait; }

.secondary {
    display: block;
    margin: 18px auto 0;
    border: 0;
    color: var(--dark);
    background: transparent;
}

.cards {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
    margin: 25px 0;
}

.card {
    padding: 18px 10px;
    background: #fff0f3;
    border: 1px solid #f3d6df;
    border-radius: 16px;
}

.card .emoji { font-size: 26px; }
.card p { margin-bottom: 0; font-size: 13px; }

.question {
    max-width: 450px;
    margin: 25px auto;
    line-height: 1.9;
    font-size: 17px;
}

.clue-area {
    margin: 15px auto;
    color: #e2c4ce;
}

.clue-button {
    border: 0;
    padding: 5px 10px;
    color: #e2c4ce;
    background: transparent;
    font-size: 22px;
}

.hint {
    padding: 13px;
    border-radius: 13px;
    background: #fff0f3;
    font-size: 14px;
    line-height: 1.7;
}

.hidden { display: none !important; }

input {
    display: block;
    width: min(100%, 370px);
    margin: 20px auto;
    padding: 14px;
    text-align: center;
    color: var(--brown);
    background: #fffaf9;
    border: 1px solid #eacbd5;
    border-radius: 13px;
    outline: none;
}

input:focus { border-color: var(--dark); }

.feedback {
    min-height: 25px;
    font-weight: 700;
    font-size: 14px;
}

.letter {
    text-align: left;
    line-height: 2;
    margin-top: 25px;
}

.signature {
    color: #bd7792;
    font-weight: 700;
    text-align: right;
}

.heart {
    color: #d98eaa;
    font-size: 25px;
    margin-top: 20px;
}

.progress {
    width: 100%;
    height: 7px;
    background: #f6e4e9;
    border-radius: 10px;
    overflow: hidden;
    margin: 15px 0 25px;
}

.progress span {
    display: block;
    height: 100%;
    background: #d98eaa;
    transition: width .4s;
}

.shake { animation: shake .3s; }

@keyframes shake {
    25% { transform: translateX(-5px); }
    75% { transform: translateX(5px); }
}

.sparkle { animation: sparkle .6s; }

@keyframes sparkle {
    50% { box-shadow: 0 0 35px #f3b9cf; }
}

@media(max-width:500px) {
    .paper { padding: 35px 19px; }
    .toolbar { top: 8px; right: 8px; }
    .toolbar button { font-size: 10px; padding: 8px; }
    .gift { font-size: 82px; }
    .cards { gap: 8px; }
}
</style>
</head>
<body>

<div class="toolbar">
    <button id="music">♫ Nhạc: Tắt</button>
    <button id="sound">♪ Âm thanh: Bật</button>
</div>

<section id="welcome" class="screen active">
    <div class="paper welcome">
        <div class="bow">🎀</div>
        <p class="small">A LITTLE SURPRISE FOR</p>
        <h1>Chị Thư ♡</h1>
        <p>Chúc mừng sinh nhật!</p>
        <div class="gift">🎁</div>
        <button class="primary" id="start">MỞ QUÀ 🎀</button>
    </div>
</section>

<section id="journal" class="screen">
    <div class="paper">
        <p class="small">A LITTLE MEMORY BOOK</p>
        <h1>Cuốn nhật ký nhỏ ♡</h1>
        <p>Bốn món quà nhỏ đang chờ chị khám phá.</p>
        <div class="progress"><span id="bar" style="width:0%"></span></div>
        <div class="cards" id="cards"></div>
        <button class="primary" id="continue">TIẾP TỤC KHÁM PHÁ</button>
        <button class="secondary" id="reset">Chơi lại từ đầu</button>
    </div>
</section>

<section id="puzzle" class="screen">
    <div class="paper" id="puzzlePaper">
        <p class="small" id="number"></p>
        <h1 id="title"></h1>
        <p class="question" id="question"></p>
        <div class="clue-area">
            <span>✿</span>
            <button class="clue-button" id="clue" aria-label="Mở gợi ý bí mật">·</button>
        </div>
        <p id="hint" class="hint hidden"></p>
        <input id="answer" placeholder="Nhập câu trả lời..." autocomplete="off">
        <button class="primary" id="check">KIỂM TRA ♡</button>
        <p class="feedback" id="feedback"></p>
        <button class="secondary" id="back">← Quay lại</button>
    </div>
</section>

<section id="finalGift" class="screen">
    <div class="paper">
        <p class="small">YOU DID IT!</p>
        <h1>Chị đã mở được món quà cuối cùng! ♡</h1>
        <div class="gift">🎁</div>
        <p>Một chút yêu thương được gói lại dành cho chị.</p>
        <button class="primary" id="openLetter">MỞ LÁ THƯ 💌</button>
    </div>
</section>

<section id="letter" class="screen">
    <div class="paper">
        <div class="bow">💌</div>
        <h1>Gửi chị Thư ♡</h1>
        <div class="letter">
            <p>Chúc mừng sinh nhật chị!</p>
            <p>Chúc chị tuổi mới luôn vui vẻ, bình an, gặp thật nhiều may mắn và luôn giữ nụ cười trên môi.</p>
            <p>Mong rằng mọi điều tốt đẹp sẽ đến với chị. Dù có chuyện gì xảy ra, hãy luôn nhớ rằng chị có một đứa em luôn yêu thương chị nhé!</p>
            <p class="signature">Thương chị rất nhiều ♡</p>
        </div>
        <div class="heart">♡ ✿ ♡</div>
    </div>
</section>

<script>
const puzzles = [
    {
        title: "Điều không thể quay lại",
        question: "Thứ gì luôn trôi về phía trước, chẳng bao giờ dừng lại, dù chị có muốn níu giữ?",
        answer: "THỜI GIAN",
        hint: "Nó được đo bằng giây, phút và giờ.",
        secret: "Hãy nhìn chiếc đồng hồ. Mỗi khoảnh khắc trôi qua đều trở thành kỷ niệm."
    },
    {
        title: "Món quà vô hình",
        question: "Có khi đến bất ngờ, có khi khiến một ngày bình thường trở nên đặc biệt. Đó là gì?",
        answer: "MAY MẮN",
        hint: "Điều mà ai cũng mong gặp trong cuộc sống.",
        secret: "Cỏ bốn lá thường được xem là biểu tượng của điều này."
    },
    {
        title: "Điều khiến ngày vui hơn",
        question: "Không mất tiền để trao đi, nhưng có thể làm người khác cảm thấy ấm áp. Đó là gì?",
        answer: "NỤ CƯỜI",
        hint: "Một biểu cảm thường xuất hiện khi chị vui.",
        secret: "Hãy thử cong nhẹ khóe môi. Đáp án nằm ngay trên gương mặt."
    },
    {
        title: "Món quà quý giá",
        question: "Có thể đến từ gia đình, bạn bè và những điều giản dị. Càng sẻ chia, nó càng lớn lên. Đó là gì?",
        answer: "HẠNH PHÚC",
        hint: "Một cảm giác mà ai cũng muốn có.",
        secret: "Hãy ghép những điều đẹp đẽ từ ba câu đố trước lại với nhau."
    }
];

const $ = id => document.getElementById(id);
const KEY = "little_birthday_progress_v1";

let solved = JSON.parse(localStorage.getItem(KEY) || "[]");
let current = 0;
let soundEnabled = true;
let musicEnabled = false;
let musicTimer = null;
let audioContext = null;

function audio() {
    if (!audioContext) {
        audioContext = new (window.AudioContext || window.webkitAudioContext)();
    }
    if (audioContext.state === "suspended") audioContext.resume();
    return audioContext;
}

function tone(freq=600, duration=.12) {
    if (!soundEnabled) return;
    const ctx = audio();
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.frequency.value = freq;
    gain.gain.setValueAtTime(.06, ctx.currentTime);
    gain.gain.exponentialRampToValueAtTime(.001, ctx.currentTime + duration);
    osc.connect(gain);
    gain.connect(ctx.destination);
    osc.start();
    osc.stop(ctx.currentTime + duration);
}

function successSound() {
    tone(523,.15);
    setTimeout(()=>tone(659,.15),140);
    setTimeout(()=>tone(784,.24),280);
}

function show(id) {
    document.querySelectorAll(".screen").forEach(x=>x.classList.remove("active"));
    $(id).classList.add("active");
    window.scrollTo({top:0,behavior:"smooth"});
}

function save() {
    localStorage.setItem(KEY, JSON.stringify(solved));
}

function renderCards() {
    $("cards").innerHTML = puzzles.map((p,i)=>`
        <div class="card">
            <div class="emoji">${solved.includes(i) ? "💗" : "🎀"}</div>
            <strong>Món quà ${i+1}</strong>
            <p>${solved.includes(i) ? "Đã khám phá" : "Đang chờ chị"}</p>
        </div>
    `).join("");

    $("bar").style.width = (solved.length / puzzles.length * 100) + "%";
}

function openPuzzle() {
    const index = puzzles.findIndex((p,i)=>!solved.includes(i));

    if (index === -1) {
        show("finalGift");
        return;
    }

    current = index;
    const p = puzzles[current];

    $("number").textContent = "MÓN QUÀ SỐ " + (current+1);
    $("title").textContent = p.title;
    $("question").textContent = p.question;
    $("answer").value = "";
    $("feedback").textContent = "";
    $("hint").textContent = p.hint;
    $("hint").classList.add("hidden");

    show("puzzle");
}

function normalize(value) {
    return value.trim()
        .normalize("NFD")
        .replace(/[\u0300-\u036f]/g,"")
        .replace(/đ/gi,"d")
        .toUpperCase()
        .replace(/[^A-Z]/g,"");
}

$("start").onclick = () => {
    tone();
    renderCards();
    show("journal");
};

$("continue").onclick = () => {
    tone();
    openPuzzle();
};

$("clue").onclick = () => {
    tone(800,.1);
    $("hint").textContent = puzzles[current].secret;
    $("hint").classList.remove("hidden");
};

$("check").onclick = () => {
    const value = normalize($("answer").value);
    const expected = normalize(puzzles[current].answer);

    if (!value) {
        $("feedback").textContent = "Chị thử nhập câu trả lời nhé ♡";
        return;
    }

    if (value === expected) {
        successSound();
        $("puzzlePaper").classList.remove("sparkle");
        void $("puzzlePaper").offsetWidth;
        $("puzzlePaper").classList.add("sparkle");

        $("feedback").textContent = "Chính xác rồi! Một món quà đã được mở 💗";

        if (!solved.includes(current)) solved.push(current);
        save();

        setTimeout(()=>{
            renderCards();
            if (solved.length === puzzles.length) show("finalGift");
            else show("journal");
        },1200);
    } else {
        tone(240,.2);
        $("answer").classList.remove("shake");
        void $("answer").offsetWidth;
        $("answer").classList.add("shake");
        $("feedback").textContent = "Chưa đúng rồi, chị thử lại nhé! ♡";
    }
};

$("answer").addEventListener("keydown",e=>{
    if (e.key === "Enter") $("check").click();
});

$("back").onclick = () => {
    tone();
    renderCards();
    show("journal");
};

$("openLetter").onclick = () => {
    successSound();
    show("letter");
};

$("reset").onclick = () => {
    if (confirm("Bạn có chắc muốn xóa tiến trình và chơi lại từ đầu?")) {
        solved = [];
        save();
        renderCards();
        tone();
    }
};

$("sound").onclick = () => {
    soundEnabled = !soundEnabled;
    $("sound").textContent = soundEnabled ? "♪ Âm thanh: Bật" : "♪ Âm thanh: Tắt";
    if (soundEnabled) tone();
};

$("music").onclick = () => {
    musicEnabled = !musicEnabled;
    $("music").textContent = musicEnabled ? "♫ Nhạc: Bật" : "♫ Nhạc: Tắt";

    if (musicEnabled) {
        const notes = [392,440,523,440,349,392];
        let i = 0;
        musicTimer = setInterval(()=>{
            if (musicEnabled) tone(notes[i++ % notes.length],.3);
        },650);
    } else {
        clearInterval(musicTimer);
    }
};

renderCards();
</script>
</body>
</html>
"""

HTML_FILE.write_text(PAGE, encoding="utf-8")

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def log_message(self, format, *args):
        print("[Web]", format % args)

def open_browser():
    webbrowser.open("http://127.0.0.1:8000")

if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8000), Handler)

    print("=" * 48)
    print(" A LITTLE BIRTHDAY SURPRISE")
    print("=" * 48)
    print("Game: http://localhost:8000")
    print("Nhan Ctrl + C de dung may chu.")
    print("=" * 48)

    threading.Timer(1, open_browser).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDa dung may chu.")
        server.server_close()
