function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}
function getAuthToken() {
    return localStorage.getItem('token');
}

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(
                    cookie.substring(name.length + 1)
                );
                break;
            }
        }
    }
    return cookieValue;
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

async function getExamen(id) {
    let resp = await fetch('/api/examen/' + id + "/",{
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken()
        }
    });
    return resp.json();
}

async function todosValores(params) {
    let resp = await fetch('/api/resultado/obtenerTodos/', {
        method : 'POST',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken()
        },
        body : JSON.stringify(params)
    });
    return resp.json();
}

async function getParamsIds(){
    let len = document.getElementById('tipoExamenDatos').children.length;
    let ids = [];
    for (let i = 0; i < len; i++){
        ids.push(document.getElementById('tipoExamenDatos').children[i].children[0].id);
        if (document.getElementById('tipoExamenDatos').children[i].childElementCount > 1){
            ids.push(document.getElementById('tipoExamenDatos').children[i].children[1].id);
        }
    }
    let resp = await todosValores(ids);
    return resp;
}

async function getPaciente(id) {
    let resp = await fetch('/api/paciente/' + id + "/", {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken()
        }
    });
    return resp.json();
}
async function newDocument(){
    try {
        let path = window.location.pathname;
        let param = path.split("/")[2];
        let establish = await getEst();
        let ex = await getExamen(param);
        let pac = await getPaciente(ex.paciente);
        let hoy = new Date();
        let nacimiento = new Date(document.getElementById('fecha-nacimiento').value);
        let tday = (hoy.getFullYear() * 10000) + ((hoy.getMonth() + 1) * 100) + hoy.getDate();
        let birth = (nacimiento.getFullYear() * 10000) + ((nacimiento.getMonth() + 1) * 100) + nacimiento.getDate();
        let age = Math.floor((tday - birth) / 10000);
        
        let paciente = {
            'nombre' : document.getElementById('nombre-paciente').value,
            'apellido' : document.getElementById("apellido-paterno").value,
            'apellidoMaterno' : document.getElementById("apellido-materno").value,
            'edad' : age,
            'id' : pac.idPaciente,
            'sexo' : pac.sexo,
            'correoElectronico' : document.getElementById('correoElectronico').value,
            'dui' : document.getElementById('dui').value
        };
        let examen = {
            'idExamen' : param,
            'fecha' : document.getElementById('fechaEjecucion').value,
            'fechaEntrega' : ex.fechaEntrega,
            'tipo' : document.getElementById('tipoExamen').value,
            'nombreResponsable' : document.getElementById('nombreResponsable').value
        }
        let items = await getParamsIds();
        
        data = {
            'establishment' : establish,
            'paciente' : paciente,
            'examen' : examen,
            'elements' : items
        };
        
        let resp = await fetch('/resultadosExamen/',{
            method : 'POST',
            headers : {
                'Content-Type': 'application/json',
                'X-CSRFToken' : getCookie("csrftoken")
            },
            body : JSON.stringify(data)
        });
        
        if (!resp.ok) {
            const errorText = await resp.text();
            console.error('Error del servidor:', errorText);
            throw new Error(`Error ${resp.status}: ${errorText.substring(0, 500)}`);
        }
        
        const blob = await resp.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "resultados.pdf";
        a.click();
        window.URL.revokeObjectURL(url);
        
    } catch (error) {
        console.error('Error completo:', error);
        alert('Error: ' + error.message);
    }
}