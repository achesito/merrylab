function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}

async function saveParamExamen(params) {
    let response = await fetch('/api/parametroExamen/', {
        method : 'POST',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken()
        },
        body : JSON.stringify(params)
    });
    return response.json();
}