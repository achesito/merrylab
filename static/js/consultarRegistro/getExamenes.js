function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}

async function getExams() {
    let resp = await fetch('/api/examen/', {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken()
        }
    });
    return resp.json();
}