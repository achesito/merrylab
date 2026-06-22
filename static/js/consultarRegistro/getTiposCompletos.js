function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}

function getAuthToken() {
    return localStorage.getItem('token');
}

async function getTodosTipos(params) {
    let resp = await fetch('/api/tipoExamen/', {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSFR-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    })
}