function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}
function getAuthToken() {
    return localStorage.getItem('token');
}

async function addExamen(test) {
    let resp = await fetch('/api/examen/', {
        method : 'POST',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        },
        body : JSON.stringify(test)
    });
    return resp.json();
}