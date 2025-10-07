const API_URL = 'http://localhost:5000/api/users';
const tableBody = document.querySelector('#userTable tbody');
const form = document.getElementById('userForm');

// CARGAR USUARIOS
function loadUsers() {
    fetch(API_URL)
        .then(res => res.json())
        .then(users => {
            tableBody.innerHTML = '';
            users.forEach(user => {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td>${user.name}</td>
                    <td>${user.email}</td>
                    <td>
                        <button onclick="deleteUser('${user.id}')">Eliminar</button>
                    </td>
                `;
                tableBody.appendChild(row);
            });
        });
}

// AGREGAR USUARIO
form.addEventListener('submit', e => {
    e.preventDefault();
    const name = document.getElementById('name').value;
    const email = document.getElementById('email').value;

    fetch(API_URL, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ name, email })
    })
    .then(res => res.json())
    .then(() => {
        form.reset();
        loadUsers();
    });
});

// ELIMINAR USUARIO
function deleteUser(id) {
    fetch(`${API_URL}/${id}`, {
        method: 'DELETE'
    })
    .then(() => loadUsers());
}

loadUsers();
