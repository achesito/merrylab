function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}
function getAuthToken() {
    return localStorage.getItem('token');
}

async function loadPaciente(idPaciente) {
    let resp = await fetch('/api/paciente/' + idPaciente + "/", {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    });
    return resp.json();
}

async function construirFormPaciente(params) {
    let resp = await loadPaciente(params);
    document.getElementById('nombre').value = resp.nombre;
    document.getElementById('nombre').readOnly = true;
    document.getElementById('apellido').value = resp.apellido;
    document.getElementById('apellido').readOnly = true;
    document.getElementById('apellidoMaterno').value = resp.apellidoMaterno;
    document.getElementById('apellidoMaterno').readOnly = true;
    document.getElementById('sexo').lastChild.remove();
    document.getElementById('sexo').lastChild.remove();
    document.getElementById('sexo').lastChild.remove();
    document.getElementById('sexo').lastChild.remove();
    document.getElementById('sexo').lastChild.remove();
    document.getElementById('sexo').lastChild.remove();
    document.getElementById('sexo').lastChild.remove();
    let opt = document.createElement('option');
    opt.value = resp.sexo;
    opt.textContent = resp.sexo;
    document.getElementById('sexo').appendChild(opt);
    document.getElementById('fechaNacimiento').value = resp.fechaNacimiento;
    document.getElementById('fechaNacimiento').readOnly = true;
    document.getElementById('correoElectronico').value = resp.correoElectronico;
    document.getElementById('dui').value = resp.dui;
}