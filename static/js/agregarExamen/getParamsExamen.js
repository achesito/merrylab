function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}

async function getParamExamenes(data) {
    let resp = await fetch('/api/parametroExamen/tipoExamen/?tipoExamen=' + String(data), {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken()
        }
    });
    return resp .json();
}