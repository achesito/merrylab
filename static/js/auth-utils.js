// Utilidad global para autenticación
function getAuthToken() {
    const token = localStorage.getItem('token');
    console.log('Token obtenido:', token ? token.substring(0, 10) + '...' : 'sin token');
    return token;
}

function hasValidToken() {
    return !!getAuthToken();
}

function clearAuth() {
    localStorage.removeItem('token');
    localStorage.removeItem('username');
}

function redirectToLogin() {
    if (!hasValidToken()) {
        window.location.href = '/';
    }
}

// Interceptor para fetch - agrega token automáticamente
const originalFetch = window.fetch;
window.fetch = function(...args) {
    const [resource, config = {}] = args;
    const token = getAuthToken();
    
    if (token && !config.headers) {
        config.headers = {};
    }
    
    if (token && config.headers) {
        config.headers['Authorization'] = `Token ${token}`;
    }
    
    return originalFetch.apply(this, [resource, config]);
};