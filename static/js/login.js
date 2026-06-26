document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('form__login');
    
    form.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const username = document.getElementById('input__user').value;
        const password = document.getElementById('input__password').value;
        
        if (!username || !password) {
            // alert('Por favor completa todos los campos');
            return;
        }
        
        console.log('Intentando login con:', username);
        
        fetch('/login/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken') 
            },
            body: JSON.stringify({
                username: username,
                password: password
            })
        })
        .then(response => {
            console.log('Status:', response.status); 
            return response.json().then(data => ({status: response.status, data}));
        })
        .then(({status, data}) => {
            if (status === 200) {
                console.log('Token recibido:', data.token); 
                localStorage.setItem('token', data.token);
                localStorage.setItem('username', data.user);
                window.location.href = '/consultarRegistro/1';
            } else {
                throw new Error(data.error || 'Error al iniciar sesión');
            }
        })
        .catch(error => {
            console.error('Error completo:', error);
            // alert('Error: ' + error.message);
        });
    });
});

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}