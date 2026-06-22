function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}
function getAuthToken() {
    return localStorage.getItem('token');
}

async function getParamExamenes(data) {
    let resp = await fetch('/api/parametroExamen/tipoExamen/?tipoExamen=' + String(data), {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    });
    return resp .json();
}