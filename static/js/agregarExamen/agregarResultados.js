function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}
function getAuthToken() {
    return localStorage.getItem('token');
}

async function addResults(params) {
    let resp = await fetch('/api/resultado/', {
        method : 'POST',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        },
        body : JSON.stringify(params)
    });
    // alert(resp.status);
    return resp.json();
}