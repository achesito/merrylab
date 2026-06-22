function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}
function getAuthToken() {
    return localStorage.getItem('token');
}

async function saveTipoExamen(tipo, id, met) {
    let response = await fetch('/api/tipoExamen/' + id, {
        method : met,
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        },
        body : JSON.stringify(tipo)
    });
    return response.json();
}