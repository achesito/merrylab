// function getCSRFToken(){
//     return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
// }
// function getAuthToken() {
//     return localStorage.getItem('token');
// }

// async function loadExamen(id) {
//     alert(id);
//     let resp = await fetch('/api/examen/' + id + '/', {
//         method : 'GET',
//         headers : {
//             'Content-Type' : 'application/json',
//             'X-CSRF-Token' : getCSRFToken(),
//             'Authorization': 'Token ' + getAuthToken()
//         }
//     });
//     return resp.json();
// }

// async function loadTipo(idTipo) {
//     let resp = await fetch('/api/tipoExamen/'+ idTipo + "/", {
//         method : 'GET',
//         headers : {
//             'Content-Type' : 'application/json',
//             'X-CSRF-Token' : getCSRFToken(),
//             'Authorization': 'Token ' + getAuthToken()
//         }
//     });
//     return resp.json();
// }

// async function loadResultados(id) {
//     let resp = await fetch('/api/resultado/todos/?examen=' + id, {
//         method : 'GET',
//         headers : {
//             'Content-Type' : 'application/json',
//             'X-CSRF-Token' : getCSRFToken(),
//             'Authorization': 'Token ' + getAuthToken()
//         }
//     });
//     return resp.json();
// }

// async function findPaciente(params) {
//     let resp = await fetch('/api/examen/pacienteExamen/?paciente=' + params, {
//         method : 'GET',
//         headers : {
//             'Content-Type' : 'application/json',
//             'X-CSRF-Token' : getCSRFToken(),
//             'Authorization': 'Token ' + getAuthToken()
//         }
//     });
//     return resp.json();
// }

// async function construirFormExamen(id) {
//     let resp = await loadExamen(id);
//     let tipo = await loadTipo(resp.tipoExamen);
//     let resultados = loadResultados(id);
//     document.getElementById('fechaEjecucion').value = resp.fecha;
//     document.getElementById('fechaEjecucion').readOnly = true;
//     document.getElementById('estado').lastChild.remove();
//     document.getElementById('estado').lastChild.remove();
//     let opt = document.createElement('option');
//     opt.value = resp.estado;
//     opt.textContent = resp.estado;
//     document.getElementById('estado').append(opt);
//     let opt1 = document.createElement('option');
//     opt1.value = tipo.nombre;
//     opt1.textContent = tipo.nombre;
//     document.getElementById('tipoExamen').append(opt1);
//     document.getElementById('nombreResponsable').value = resp.nombreResponsable;
//     document.getElementById('nombreResponsable').readOnly = true;
//     let resp2 = await findPaciente(resp.paciente);
//     document.getElementById('nombre-paciente').value = resp2.paciente.nombre;
//     document.getElementById('nombre-paciente').readOnly = true;
//     document.getElementById('apellido-paterno').value = resp2.paciente.apellido;
//     document.getElementById('apellido-paterno').readOnly = true;
//     document.getElementById('apellido-materno').value = resp2.paciente.apellidoMaterno;
//     document.getElementById('apellido-materno').readOnly = true;
//     document.getElementById('fecha-nacimiento').value = resp2.paciente.fecha;
//     document.getElementById('fecha-nacimiento').readOnly = true;
//     document.getElementById('correoElectronico').value = resp2.paciente.correo === "" ? "" : resp2.paciente.correo;
//     document.getElementById('correoElectronico').readOnly = true;
//     document.getElementById('dui').value = resp2.paciente.dui === "" ? "" : resp2.paciente.dui;
//     document.getElementById('dui').readOnly = true;
//     renderResults(resp.idExamen);
// }

// async function renderResults(id){
//     let resp1 = await loadResultados(id);
//     n = 0;
//     let divMayor = document.createElement('div');
//     divMayor.className = "divMayor";
//     divMayor.classList.add("divParams");
//     for (let i = 0; i < resp1.length; i++){
//         n += 1 ;
//         let inpt = document.createElement('input');
//         inpt.type = "text";
//         inpt.id = resp1[i].parametro;
//         inpt.maxLength = 40;
//         inpt.minLength = 1;
//         inpt.required = true;
//         inpt.classList.add("input-registro");
//         inpt.classList.add("result");
//         inpt.value = resp1[i].valor;
//         inpt.readOnly = true;
//         divMayor.append(inpt);
//         if (n === 2 || i === (resp1.length - 1)){
//             document.getElementById('tipoExamenDatos').append(divMayor);
//             divMayor = document.createElement('div');
//             divMayor.className = "divMayor";
//             n = 0;
//         }
//     }
// }

function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}
function getAuthToken() {
    return localStorage.getItem('token');
}

async function loadExamen(id) {
    let resp = await fetch('/api/examen/' + id + '/', {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    });
    return resp.json();
}

async function loadTipo(idTipo) {
    let resp = await fetch('/api/tipoExamen/'+ idTipo + "/", {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    });
    return resp.json();
}

async function loadResultados(id) {
    let resp = await fetch('/api/resultado/todos/?examen=' + id, {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    });
    return resp.json();
}

async function findPaciente(params) {
    let resp = await fetch('/api/examen/pacienteExamen/?paciente=' + params, {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    });
    return resp.json();
}

async function getParametroNombre(parametroId) {
    let resp = await fetch('/api/parametro/' + parametroId + '/', {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    });
    return resp.json();
}

async function construirFormExamen(id) {
    try {
        let resp = await loadExamen(id);
        let tipo = await loadTipo(resp.tipoExamen);
        let resultados = await loadResultados(id);
        
        document.getElementById('fechaEjecucion').value = resp.fecha;
        document.getElementById('fechaEjecucion').readOnly = true;
        
        // Limpiar opciones existentes
        while (document.getElementById('estado').firstChild) {
            document.getElementById('estado').removeChild(document.getElementById('estado').firstChild);
        }
        
        let opt = document.createElement('option');
        opt.value = resp.estado;
        opt.textContent = resp.estado;
        document.getElementById('estado').append(opt);
        
        // Limpiar tipo examen
        while (document.getElementById('tipoExamen').firstChild) {
            document.getElementById('tipoExamen').removeChild(document.getElementById('tipoExamen').firstChild);
        }
        
        let opt1 = document.createElement('option');
        opt1.value = tipo.nombre;
        opt1.textContent = tipo.nombre;
        document.getElementById('tipoExamen').append(opt1);
        
        document.getElementById('nombreResponsable').value = resp.nombreResponsable;
        document.getElementById('nombreResponsable').readOnly = true;
        
        let resp2 = await findPaciente(resp.paciente);
        document.getElementById('nombre-paciente').value = resp2.paciente.nombre;
        document.getElementById('nombre-paciente').readOnly = true;
        document.getElementById('apellido-paterno').value = resp2.paciente.apellido;
        document.getElementById('apellido-paterno').readOnly = true;
        document.getElementById('apellido-materno').value = resp2.paciente.apellidoMaterno;
        document.getElementById('apellido-materno').readOnly = true;
        document.getElementById('fecha-nacimiento').value = resp2.paciente.fecha;
        document.getElementById('fecha-nacimiento').readOnly = true;
        document.getElementById('correoElectronico').value = resp2.paciente.correo === "" || resp2.paciente.correo === null ? "" : resp2.paciente.correo;
        document.getElementById('correoElectronico').readOnly = true;
        document.getElementById('dui').value = resp2.paciente.dui === "" || resp2.paciente.dui === null ? "" : resp2.paciente.dui;
        document.getElementById('dui').readOnly = true;
        
        await renderResults(resp.idExamen);
    } catch (error) {
        console.error('Error cargando examen:', error);
        alert('Error al cargar el examen: ' + error.message);
    }
}

async function renderResults(id){
    try {
        let resp1 = await loadResultados(id);
        let n = 0;
        let divMayor = document.createElement('div');
        divMayor.className = "divMayor";
        divMayor.classList.add("divParams");
        
        for (let i = 0; i < resp1.length; i++){
            n += 1;
            
            
            let parametro = await getParametroNombre(resp1[i].parametro);
            
            let inpt = document.createElement('input');
            inpt.type = "text";
            inpt.id = resp1[i].parametro;
            inpt.maxLength = 40;
            inpt.minLength = 1;
            inpt.required = true;
            inpt.classList.add("input-registro");
            inpt.classList.add("result");
            inpt.value = resp1[i].valor;
            inpt.readOnly = true;
            inpt.placeholder = "Valor de: " + parametro.nombreParametro;
            
            divMayor.append(inpt);
            if (n === 2 || i === (resp1.length - 1)){
                document.getElementById('tipoExamenDatos').append(divMayor);
                divMayor = document.createElement('div');
                divMayor.className = "divMayor";
                n = 0;
            }
        }
    } catch (error) {
        console.error('Error renderizando resultados:', error);
    }
}