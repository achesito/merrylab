function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}

async function saveUnidad(data) {
    let response = await fetch('/api/unidadMedida/', {
        method : 'POST',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken()
        },
        body : JSON.stringify(data)
    });
    return response.json();
}