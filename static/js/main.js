// ── State ──────────────────────────────────────────────────────────────────────
let selectedLevel = "FY";
let selectedBranch = "Computer Engineering";
let selectedSubject = "";
let selectedCollege = "";
let collegeData = {};
let chatHistory = [];
let syllabus = {};

// ── Starfield ──────────────────────────────────────────────────────────────────
const canvas = document.getElementById("starfield");
const ctx = canvas.getContext("2d");
let stars = [];
function resizeCanvas() { canvas.width = window.innerWidth; canvas.height = window.innerHeight; }
function initStars() {
  stars = Array.from({ length: 160 }, () => ({
    x: Math.random() * canvas.width, y: Math.random() * canvas.height,
    r: Math.random() * 1.3 + 0.2, speed: Math.random() * 0.12 + 0.02,
    twinkle: Math.random() * Math.PI * 2, opacity: Math.random() * 0.6 + 0.2
  }));
}
function drawStars() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  stars.forEach(s => {
    s.twinkle += 0.012; s.y += s.speed;
    if (s.y > canvas.height) { s.y = 0; s.x = Math.random() * canvas.width; }
    const op = s.opacity * (0.7 + 0.3 * Math.sin(s.twinkle));
    ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
    ctx.fillStyle = `rgba(180,220,255,${op})`; ctx.fill();
  });
  requestAnimationFrame(drawStars);
}
window.addEventListener("resize", () => { resizeCanvas(); initStars(); });
resizeCanvas(); initStars(); drawStars();

// ── Load Data ──────────────────────────────────────────────────────────────────
async function loadData() {
  const [sylRes, colRes] = await Promise.all([fetch("/syllabus"), fetch("/colleges")]);
  syllabus = await sylRes.json();
  const colleges = await colRes.json();

  const select = document.getElementById("college-select");
  colleges.forEach(c => {
    collegeData[c.name] = c;
    const opt = document.createElement("option");
    opt.value = c.name;
    opt.textContent = c.name;
    select.appendChild(opt);
  });

  renderSubjects();
}

// ── College Change ─────────────────────────────────────────────────────────────
function onCollegeChange() {
  selectedCollege = document.getElementById("college-select").value;
  const badge = document.getElementById("college-badge");

  if (selectedCollege && collegeData[selectedCollege]) {
    const c = collegeData[selectedCollege];
    badge.style.display = "block";
    badge.textContent = `🏛️ ${c.short} · Est. ${c.established} · NAAC ${c.naac}`;
    badge.style.borderColor = c.color;
    badge.style.color = c.accent;
    badge.style.backgroundColor = c.color + "22";
    renderCollegePreview();
  } else {
    badge.style.display = "none";
    document.getElementById("assignment-college-preview").className = "college-preview";
  }

  updateContextBar();
  syncCollegeToForms();
}

function renderCollegePreview() {
  const preview = document.getElementById("assignment-college-preview");
  if (!selectedCollege || !collegeData[selectedCollege]) {
    preview.className = "college-preview"; return;
  }
  const c = collegeData[selectedCollege];
  preview.className = "college-preview visible";
  preview.innerHTML = `
    <div class="college-header-block" style="background: linear-gradient(135deg, ${c.color}33, ${c.color}11);">
      <div class="college-logo-circle" style="background:${c.color}; color:${c.accent};">${c.logo_text}</div>
      <div class="college-header-text">
        <div class="college-name-big" style="color:${c.accent}">${selectedCollege}</div>
        <div class="college-sub-text">Affiliated to Savitribai Phule Pune University (SPPU) | AICTE Approved</div>
        <div class="college-meta-row">
          <span class="college-meta-pill">📍 ${c.address}</span>
          <span class="college-meta-pill">📞 ${c.phone}</span>
          <span class="college-meta-pill">🏆 NAAC ${c.naac}</span>
          <span class="college-meta-pill">📅 Est. ${c.established}</span>
        </div>
      </div>
    </div>
  `;
}

function syncCollegeToForms() {
  // No need to fill a field — college is passed from state
}

// ── Branch & Level ─────────────────────────────────────────────────────────────
function onBranchChange() {
  selectedBranch = document.getElementById("branch-select").value;
  selectedSubject = "";
  renderSubjects();
  updateContextBar();
}

document.querySelectorAll(".level-card").forEach(card => {
  card.addEventListener("click", () => {
    document.querySelectorAll(".level-card").forEach(c => c.classList.remove("active"));
    card.classList.add("active");
    selectedLevel = card.dataset.level;
    selectedSubject = "";
    renderSubjects();
    updateContextBar();
  });
});

function renderSubjects() {
  const list = document.getElementById("subjects-list");
  const subjects = syllabus[selectedBranch]?.[selectedLevel] || [];
  list.innerHTML = subjects.map(s =>
    `<div class="subject-item ${s === selectedSubject ? 'active' : ''}" onclick="selectSubject('${s.replace(/'/g,"\'")}')">${s}</div>`
  ).join("");
}

function selectSubject(subject) {
  selectedSubject = subject;
  renderSubjects();
  updateContextBar();
  ["notes","assignment","report","doubt"].forEach(tab => {
    const el = document.getElementById(`${tab}-subject`);
    if (el) el.value = subject;
  });
}

function updateContextBar() {
  const bar = document.getElementById("context-bar");
  const col = selectedCollege ? collegeData[selectedCollege]?.short : "No college";
  bar.textContent = `🏛️ ${col} · 🎓 ${selectedBranch} · 📅 ${selectedLevel}${selectedSubject ? ' · 📖 ' + selectedSubject : ''}`;
}

// ── Tab Switching ──────────────────────────────────────────────────────────────
function switchTab(tab) {
  document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
  document.querySelectorAll(".tab-content").forEach(c => c.classList.remove("active"));
  document.querySelector(`[data-tab="${tab}"]`).classList.add("active");
  document.getElementById(`tab-${tab}`).classList.add("active");
}

// ── Chat ───────────────────────────────────────────────────────────────────────
async function sendChat() {
  const input = document.getElementById("question-input");
  const question = input.value.trim();
  if (!question) return;
  const btn = document.getElementById("send-btn");
  btn.disabled = true;
  input.value = ""; input.style.height = "auto";
  const messages = document.getElementById("messages");

  const userDiv = document.createElement("div");
  userDiv.className = "message user-message";
  userDiv.innerHTML = `<div class="avatar">👨‍🚀</div><div class="bubble"><div class="bubble-meta">You</div><div class="bubble-text">${escHtml(question)}</div></div>`;
  messages.appendChild(userDiv);

  const loadDiv = document.createElement("div");
  loadDiv.className = "message bot-message"; loadDiv.id = "loading-msg";
  loadDiv.innerHTML = `<div class="avatar">🛰️</div><div class="bubble"><div class="bubble-meta">OrbitMind</div><div class="loading-dots"><div class="dot"></div><div class="dot"></div><div class="dot"></div></div></div>`;
  messages.appendChild(loadDiv);
  scrollBottom();

  try {
    const res = await fetch("/chat", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question, level: selectedLevel, branch: selectedBranch, history: chatHistory })
    });
    const data = await res.json();
    document.getElementById("loading-msg")?.remove();
    const botDiv = document.createElement("div");
    botDiv.className = "message bot-message";
    const html = marked.parse(data.answer || data.error || "Something went wrong.");
    botDiv.innerHTML = `<div class="avatar">🛰️</div><div class="bubble"><div class="bubble-meta">OrbitMind · ${selectedBranch} ${selectedLevel}</div><div class="bubble-text">${html}</div></div>`;
    botDiv.querySelectorAll("pre code").forEach(el => hljs.highlightElement(el));
    messages.appendChild(botDiv);
    chatHistory.push({ role: "user", content: question });
    chatHistory.push({ role: "assistant", content: data.answer || "" });
    if (chatHistory.length > 20) chatHistory = chatHistory.slice(-20);
  } catch {
    document.getElementById("loading-msg")?.remove();
    const errDiv = document.createElement("div");
    errDiv.className = "message bot-message";
    errDiv.innerHTML = `<div class="avatar">⚠️</div><div class="bubble"><div class="bubble-meta">Error</div><div class="bubble-text error-bubble">Network error. Is Flask running?</div></div>`;
    messages.appendChild(errDiv);
  }
  btn.disabled = false;
  scrollBottom();
  input.focus();
}

function scrollBottom() { const m = document.getElementById("messages"); m.scrollTop = m.scrollHeight; }

// ── Generator ──────────────────────────────────────────────────────────────────
async function generate(type) {
  const subject = document.getElementById(`${type}-subject`).value.trim();
  const topic = document.getElementById(`${type}-topic`).value.trim();
  if (!subject || !topic) { alert("Please fill in both Subject and Topic!"); return; }

  const output = document.getElementById(`${type}-output`);
  const btn = document.querySelector(`#tab-${type} .gen-btn`);
  btn.disabled = true;
  output.className = "gen-output visible";
  output.innerHTML = `<div class="gen-loading"><div class="spin"></div> Generating AI content — please wait 10-20 seconds...</div>`;

  try {
    const res = await fetch(`/generate/${type}`, {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ subject, topic, level: selectedLevel, branch: selectedBranch, college: selectedCollege })
    });
    const data = await res.json();
    if (data.error) {
      output.innerHTML = `<div style="color:#ff8080">⚠️ ${escHtml(data.error)}</div>`;
    } else {
      const html = marked.parse(data.result);
      output.innerHTML = `<button class="copy-btn" onclick="copyOutput('${type}')">📋 Copy</button>${html}`;
      output.querySelectorAll("pre code").forEach(el => hljs.highlightElement(el));
    }
  } catch {
    output.innerHTML = `<div style="color:#ff8080">⚠️ Network error. Is Flask running?</div>`;
  }
  btn.disabled = false;
}

function copyOutput(type) {
  const output = document.getElementById(`${type}-output`);
  const text = output.innerText.replace("📋 Copy", "").trim();
  navigator.clipboard.writeText(text).then(() => {
    const btn = output.querySelector(".copy-btn");
    btn.textContent = "✅ Copied!";
    setTimeout(() => btn.textContent = "📋 Copy", 2000);
  });
}

// ── Utils ──────────────────────────────────────────────────────────────────────
function handleKey(e) { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); sendChat(); } }
function autoResize(el) { el.style.height = "auto"; el.style.height = Math.min(el.scrollHeight, 120) + "px"; }
function escHtml(t) { return t.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;"); }

function clearAll() {
  chatHistory = [];
  document.getElementById("messages").innerHTML = `
    <div class="message bot-message">
      <div class="avatar">🛰️</div>
      <div class="bubble"><div class="bubble-meta">OrbitMind</div>
      <div class="bubble-text"><p>Cleared! Ready for your next question 🚀</p></div></div>
    </div>`;
  ["notes","assignment","report","doubt"].forEach(t => {
    const o = document.getElementById(`${t}-output`);
    o.className = "gen-output"; o.innerHTML = "";
  });
}

// ── Init ───────────────────────────────────────────────────────────────────────
loadData();
document.getElementById("question-input").focus();
