function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}
function getAuthToken() {
    return localStorage.getItem('token');
}

async function guardarValor(data) {
    let response = await fetch('/api/valorReferencia/',{
        method : 'POST',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        },
        body : JSON.stringify(data)
    });
    let a = await response.json();
    let resp = {
        'error' : a.error,
        'status' : response.status
    }
    return resp;
}