const tabLogin = document.getElementById('tabLogin');
const tabRegister = document.getElementById('tabRegister');
const loginForm = document.getElementById('loginForm');
const registerForm = document.getElementById('registerForm');
const messageDiv = document.getElementById('message');

// Alternar Pestañas
tabLogin.addEventListener('click', () => {
  tabLogin.classList.add('active');
  tabRegister.classList.remove('active');
  loginForm.classList.remove('hidden');
  registerForm.classList.add('hidden');
  messageDiv.textContent = '';
});

tabRegister.addEventListener('click', () => {
  tabRegister.classList.add('active');
  tabLogin.classList.remove('active');
  registerForm.classList.remove('hidden');
  loginForm.classList.add('hidden');
  messageDiv.textContent = '';
});

// Registro de Estudiante
registerForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const nombre = document.getElementById('regNombre').value;
  const email = document.getElementById('regEmail').value;
  const password = document.getElementById('regPassword').value;

  try {
    const response = await fetch('/api/register', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ nombre, email, password })
    });

    const data = await response.json();

    if (response.ok) {
      messageDiv.style.color = 'green';
      messageDiv.textContent = '✔ Registrado con éxito. Inicia sesión ahora.';
      registerForm.reset();
      setTimeout(() => tabLogin.click(), 1500);
    } else {
      messageDiv.style.color = 'red';
      messageDiv.textContent = data.message || 'Error al registrar';
    }
  } catch (err) {
    messageDiv.style.color = 'red';
    messageDiv.textContent = 'Error de conexión con el servidor.';
  }
});

// Inicio de Sesión
loginForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const email = document.getElementById('loginEmail').value;
  const password = document.getElementById('loginPassword').value;

  try {
    const response = await fetch('/api/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password })
    });

    const data = await response.json();

    if (response.ok) {
      messageDiv.style.color = 'green';
      messageDiv.textContent = `✔ ¡Bienvenido ${data.user}! Cargando menú...`;

      localStorage.setItem('loggedUser', data.user);
      localStorage.setItem('loggedUserId', data.userId);

      setTimeout(() => {
        window.location.href = 'menu.html';
      }, 1000);
    } else {
      messageDiv.style.color = 'red';
      messageDiv.textContent = data.message || 'Credenciales incorrectas';
    }
  } catch (err) {
    messageDiv.style.color = 'red';
    messageDiv.textContent = 'Error de conexión con el servidor.';
  }
});