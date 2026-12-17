// ─── Auth ─────────────────────────────────────────────────────────────────
let user = JSON.parse(localStorage.getItem('ft_user') || 'null');
if (!user) { window.location.href = 'index.html'; }

// ─── Helpers ──────────────────────────────────────────────────────────────
const fmt = n => '₹' + Number(n).toLocaleString('en-IN', { minimumFractionDigits: 2 });

// ─── Active nav ───────────────────────────────────────────────────────────
document.querySelectorAll('.nav-item').forEach(a => {
  if (a.getAttribute('href') === 'profile.html') a.classList.add('active');
});

function doLogout() { window.location.href = 'index.html'; }

// ─── Load profile ─────────────────────────────────────────────────────────
function loadProfile() {
  const initials = user.name.split(' ').map(n => n[0]).join('').toUpperCase().slice(0, 2);
  document.getElementById('userAvatar').textContent  = initials;
  document.getElementById('profileAvatar').textContent = initials;
  document.getElementById('profileName').textContent  = user.name;
  document.getElementById('profileEmail').textContent = user.email;
  document.getElementById('infoName').textContent     = user.name;
  document.getElementById('infoEmail').textContent    = user.email;
  document.getElementById('infoSalary').textContent   = fmt(user.salary);
  document.getElementById('newSalary').value          = user.salary;
}

// ─── Update salary ────────────────────────────────────────────────────────
document.getElementById('salaryForm').addEventListener('submit', function(e) {
  e.preventDefault();
  const errEl = document.getElementById('salaryError');
  const sucEl = document.getElementById('salarySuccess');
  errEl.classList.remove('show');
  sucEl.classList.remove('show');

  const newSalary = parseFloat(document.getElementById('newSalary').value);
  if (isNaN(newSalary) || newSalary < 0) {
    errEl.textContent = 'Please enter a valid salary amount.';
    errEl.classList.add('show');
    return;
  }

  user.salary = newSalary;
  
  // Persistence on server
  fetch('/api/updateUser', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email: user.email, salary: newSalary })
  })
  .then(res => res.json())
  .then(data => {
    if (data.success) {
      localStorage.setItem('ft_user', JSON.stringify(user));
      document.getElementById('infoSalary').textContent = fmt(newSalary);
      sucEl.textContent = 'Salary updated successfully!';
      sucEl.classList.add('show');
      setTimeout(() => sucEl.classList.remove('show'), 3000);
    } else {
      errEl.textContent = data.error || 'Failed to update salary.';
      errEl.classList.add('show');
    }
  })
  .catch(err => {
    console.error(err);
    errEl.textContent = 'Network error occurred.';
    errEl.classList.add('show');
  });
});

// ─── Clear all data ───────────────────────────────────────────────────────
function clearAllData() {
  if (confirm('This will permanently delete ALL your data from the database. Are you sure?')) {
    fetch('/api/resetUser', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email: user.email })
    })
    .then(res => res.json())
    .then(data => {
      localStorage.clear();
      window.location.href = 'index.html';
    })
    .catch(err => {
      alert('Error resetting data on server, but clearing local data anyway.');
      localStorage.clear();
      window.location.href = 'index.html';
    });
  }
}

loadProfile();
