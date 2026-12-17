// ─── Auth ─────────────────────────────────────────────────────────────────
const user = JSON.parse(localStorage.getItem('ft_user') || 'null');
if (!user) { window.location.href = 'index.html'; }

// ─── Active nav ───────────────────────────────────────────────────────────
document.querySelectorAll('.nav-item').forEach(a => {
  if (a.getAttribute('href') === 'advisory.html') a.classList.add('active');
});

document.getElementById('userAvatar').textContent = user.name.charAt(0).toUpperCase();
function doLogout() { window.location.href = 'index.html'; }

// ─── Tips per category ────────────────────────────────────────────────────
const TIPS = {
  Food:          { icon:'🍽️', tip:'Food expenses are significant. Meal prepping and cooking at home can reduce costs by 30–40%.' },
  Transport:     { icon:'🚗', tip:'Transport costs are notable. Explore public transit, carpooling, or cycling for short trips.' },
  Shopping:      { icon:'🛍️', tip:'Shopping is high. Try the 30-day rule — wait before making any non-essential purchase.' },
  Bills:         { icon:'📋', tip:'Review subscriptions monthly. Cancel unused ones and negotiate better rates with providers.' },
  Entertainment: { icon:'🎮', tip:'Entertainment spend is noticeable. Look for free local events and library memberships.' },
  Other:         { icon:'📦', tip:'Track miscellaneous items more closely — uncategorised spending hides potential savings.' }
};



// ─── Analysis ─────────────────────────────────────────────────────────────
function analyzeSpending() {
  const btn      = document.getElementById('analyzeBtn');
  const expenses = JSON.parse(localStorage.getItem(`ft_expenses_${user.email}`) || '[]');
  const results  = document.getElementById('analysisResults');
  const list     = document.getElementById('insightsList');

  btn.textContent = '⏳ Analyzing...'; btn.disabled = true;

  setTimeout(() => {
    if (expenses.length === 0) {
      list.innerHTML = '<div class="analysis-item"><div class="icon">ℹ️</div><div class="text"><p>No expenses found. Add some expenses first to get personalised insights.</p></div></div>';
      results.classList.add('visible');
      btn.textContent = '🔍 Analyze My Spending'; btn.disabled = false;
      return;
    }

    const catTotals = {};
    expenses.forEach(e => { catTotals[e.category] = (catTotals[e.category] || 0) + e.amount; });
    const total   = expenses.reduce((s, e) => s + e.amount, 0);
    const topCats = Object.entries(catTotals).sort((a, b) => b[1] - a[1]);
    const fmt     = n => '₹' + Number(n).toLocaleString('en-IN', { minimumFractionDigits: 2 });

    const savingsRate = user.salary > 0 ? ((user.salary - total) / user.salary * 100).toFixed(1) : 0;

    list.innerHTML = topCats.map(([cat, amt]) => {
      const pct = ((amt / total) * 100).toFixed(0);
      const tip = TIPS[cat] || TIPS.Other;
      return `<div class="analysis-item">
        <div class="icon">${tip.icon}</div>
        <div class="text"><p><strong>${cat}:</strong> ${fmt(amt)} (${pct}% of spending). ${tip.tip}</p></div>
      </div>`;
    }).join('') + `<div class="analysis-item">
      <div class="icon">📈</div>
      <div class="text">
        <p><strong>Overall:</strong> Total spending is ${fmt(total)}. 
        ${user.salary > 0 ? `Your current savings rate is <strong>${savingsRate}%</strong>. ${parseFloat(savingsRate) >= 20 ? '✅ Great job!' : '⚠️ Aim for at least 20%.'}` : ''}
        Focus on reducing the top spending category first.</p>
      </div>
    </div>`;

    results.classList.add('visible');
    btn.textContent = '🔄 Re-Analyze'; btn.disabled = false;
  }, 800);
}

// ─── Chat ─────────────────────────────────────────────────────────────────
function sendChat() {
  const input = document.getElementById('chatInput');
  const msgs  = document.getElementById('chatMessages');
  const text  = input.value.trim();
  if (!text) return;

  const userMsg = document.createElement('div');
  userMsg.className = 'chat-msg user';
  userMsg.textContent = text;
  msgs.appendChild(userMsg);
  input.value = '';
  msgs.scrollTop = msgs.scrollHeight;

  // Real fetch from intelligent backend AI API
  fetch('/api/ai-assistant', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email: user.email, message: text })
  })
  .then(res => res.json())
  .then(data => {
    const botMsg = document.createElement('div');
    botMsg.className = 'chat-msg bot';
    botMsg.textContent = data.response;
    msgs.appendChild(botMsg);
    msgs.scrollTop = msgs.scrollHeight;
  })
  .catch(err => {
    console.error(err);
    const botMsg = document.createElement('div');
    botMsg.className = 'chat-msg bot';
    botMsg.textContent = "Something went wrong. Please check your internet connection or try again later.";
    msgs.appendChild(botMsg);
    msgs.scrollTop = msgs.scrollHeight;
  });
}

document.getElementById('chatInput').addEventListener('keydown', e => {
  if (e.key === 'Enter') sendChat();
});
