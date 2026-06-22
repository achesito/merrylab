// Utilidad global para autenticación
function getAuthToken() {
    return localStorage.getItem('token');
}

function hasValidToken() {
    return !!getAuthToken();
}

function clearAuth() {
    localStorage.removeItem('token');
    localStorage.removeItem('username');
}

// Función auxiliar para obtener cookie CSRF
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

// ============ INTERCEPTOR MEJORADO ============
const originalFetch = window.fetch;
window.fetch = function(...args) {
    const [resource, config = {}] = args;
    const token = getAuthToken();
    
    // Crear headers si no existen
    if (!config.headers) {
        config.headers = {};
    }
    
    // Agregar token si existe
    if (token) {
        config.headers['Authorization'] = `Token ${token}`;
    }
    
    if (config.method && ['POST', 'PUT', 'DELETE', 'PATCH'].includes(config.method.toUpperCase())) {
        config.headers['X-CSRFToken'] = getCookie('csrftoken');
    }
    
    // Llamar fetch original y manejar respuestas de error
    return originalFetch.apply(this, [resource, config]).then(response => {
        if (response.status === 401 || response.status === 403) {
            console.warn('Error de autenticación detectado (', response.status, ')');
            clearAuth();
            window.location.href = '/';
            return response;
        }
        return response;
    }).catch(error => {
        console.error('Error en fetch:', error);
        throw error;
    });
};

// Función de logout
async function logout() {
    const token = localStorage.getItem('token');
    const csrf = getCookie('csrftoken');
    
    if (!token) {
        alert('No hay token guardado');
        window.location.href = '/';
        return;
    }
    
    try {
        const headers = {
            'Content-Type': 'application/json',
            'Authorization': 'Token ' + token,
            'X-CSRFToken': csrf
        };
        
        
        const response = await fetch('/logout/', {
            method: 'POST',
            headers: headers
        });
        
        
        
        const data = await response.json();
        
        if (response.ok) {
            clearAuth();
            alert('Sesión cerrada correctamente');
            window.location.href = '/';
        } else {
            alert('Error: ' + (data.error || 'Error al cerrar sesión'));
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error: ' + error.message);
    }
}

// Registrar evento al cargar DOM
document.addEventListener('DOMContentLoaded', function() {
    const signOutBtn = document.getElementById('sign__out');
    
    if (signOutBtn) {
        signOutBtn.addEventListener('click', async (e) => {
            e.preventDefault();
            await logout();
        });
    } else {
        console.warn('No se encontró elemento sign__out');
    }
});