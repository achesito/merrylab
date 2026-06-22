function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}

function getAuthToken() {
    return localStorage.getItem('token');
}

async function crearEstablecimiento(labo, met) {
    let data = "";
    if (met === 'PUT'){
        data = '1/'
    }
    let resp = await fetch('/api/establishment/' + data, {
        method : met,
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        },
        body : JSON.stringify(labo)
    });
    return resp.json()
}

async function getEst() {
    let resp = await fetch('/api/establishment/1/',{
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRFToken' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    });
    return resp.json();
}