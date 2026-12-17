// ─── Auth ─────────────────────────────────────────────────────────────────
const user = JSON.parse(localStorage.getItem('ft_user') || 'null');
if (!user) { window.location.href = 'index.html'; }

// ─── Helpers ──────────────────────────────────────────────────────────────
const fmt = n => '₹' + Number(n).toLocaleString('en-IN', { minimumFractionDigits: 2 });

// ─── Active nav ───────────────────────────────────────────────────────────
document.querySelectorAll('.nav-item').forEach(a => {
  if (a.getAttribute('href') === 'savings.html') a.classList.add('active');
});

document.getElementById('userAvatar').textContent = user.name.charAt(0).toUpperCase();
function doLogout() { window.location.href = 'index.html'; }

// ─── Slider preview ───────────────────────────────────────────────────────
const monthsSlider  = document.getElementById('months');
const monthsLabel   = document.getElementById('monthsLabel');
const targetInput   = document.getElementById('targetAmount');
const previewEl     = document.getElementById('monthlyPreview');
const monthlyAmtEl  = document.getElementById('monthlyAmount');

function updatePreview() {
  const target = parseFloat(targetInput.value) || 0;
  const months = parseInt(monthsSlider.value) || 1;
  monthsLabel.textContent = months + (months === 1 ? ' month' : ' months');
  if (target > 0) {
    monthlyAmtEl.textContent = fmt(target / months);
    previewEl.classList.add('visible');
  } else {
    previewEl.classList.remove('visible');
  }
}

monthsSlider.addEventListener('input', updatePreview);
targetInput.addEventListener('input', updatePreview);

// ─── Data ─────────────────────────────────────────────────────────────────
let activeGoals = [];

function getGoals() {
  fetch(`/api/goals?email=${user.email}`)
    .then(res => res.json())
    .then(data => {
      activeGoals = data;
      renderGoals();
    })
    .catch(err => console.error('Error fetching goals:', err));
}

function renderGoals() {
  const el = document.getElementById('goalsList');

  if (activeGoals.length === 0) {
    el.innerHTML = '<div class="empty-state"><div class="icon">🎯</div><p>No goals yet. Create your first savings goal!</p></div>';
    return;
  }

  el.innerHTML = activeGoals.map(g => `
    <div class="goal-card" id="goal-${g.id}">
      <div class="goal-name">${g.goal_name}</div>
      <div class="goal-amount">${fmt(g.target_amount)}</div>
      <div class="goal-meta">Over ${g.months} month${g.months > 1 ? 's' : ''}</div>
      <div class="goal-monthly">
        Progress: <span>${fmt(g.saved_amount)}</span> / ${fmt(g.target_amount)}
      </div>
      <div class="goal-progress-bar">
        <div class="goal-progress-fill" style="width: ${Math.min(100, (g.saved_amount/g.target_amount)*100)}%"></div>
      </div>
      <div class="goal-footer">
        <button class="btn btn-primary" onclick="updateProgress(${g.id}, ${g.saved_amount})">+ Add</button>
        <button class="btn btn-danger" onclick="deleteGoal(${g.id})">Delete</button>
      </div>
    </div>
  `).join('');
}

function updateProgress(id, current) {
  const add = prompt("Enter amount to add to savings:", "500");
  if (!add || isNaN(add)) return;
  
  const newTotal = parseFloat(current) + parseFloat(add);
  
  fetch(`/api/goals/${id}`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ saved_amount: newTotal })
  })
  .then(res => res.json())
  .then(data => {
    if (data.success) getGoals();
  })
  .catch(err => console.error('Error updating goal:', err));
}

function deleteGoal(id) {
  if (!confirm('Delete this goal?')) return;
  fetch(`/api/goals/${id}`, { method: 'DELETE' })
    .then(res => res.json())
    .then(data => {
      if (data.success) getGoals();
    })
    .catch(err => console.error('Error deleting goal:', err));
}

document.getElementById('goalForm').addEventListener('submit', function(e) {
  e.preventDefault();
  const errEl = document.getElementById('formError');
  errEl.classList.remove('show');

  const name   = document.getElementById('goalName').value.trim();
  const target = parseFloat(targetInput.value);
  const months = parseInt(monthsSlider.value);

  if (!name || !target || !months) {
    errEl.textContent = 'Please fill in all fields.';
    errEl.classList.add('show');
    return;
  }

  fetch('/api/goals', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      email: user.email,
      goal_name: name,
      target_amount: target,
      months: months,
      saved_amount: 0
    })
  })
  .then(res => res.json())
  .then(data => {
    if (data.success) {
      this.reset();
      monthsSlider.value = 12;
      previewEl.classList.remove('visible');
      updatePreview();
      getGoals();
    } else {
      errEl.textContent = data.error || 'Failed to save goal.';
      errEl.classList.add('show');
    }
  })
  .catch(err => {
    console.error('Error saving goal:', err);
    errEl.textContent = 'Connection error.';
    errEl.classList.add('show');
  });
});

updatePreview();
getGoals();
