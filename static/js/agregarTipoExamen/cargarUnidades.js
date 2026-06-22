function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}
function getAuthToken() {
    return localStorage.getItem('token');
}

async function getUnidades() {
    let response = await fetch('/api/unidadMedida/', {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken()      ,
            'Authorization': 'Token ' + getAuthToken()      
        }
    });
    return response.json();
}