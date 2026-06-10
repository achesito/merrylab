function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}

async function getValores() {
    let response = await fetch('/api/valorReferencia/', {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken()
        }
    });
    return response.json();
}

