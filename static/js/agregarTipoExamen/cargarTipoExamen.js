function getCSRFToken(){
    return document.querySelector('meta[name="csrf_token"]').getAttribute('content');
}

function getAuthToken() {
    return localStorage.getItem('token');
}
async function loadTipo(idTipo) {
    let resp = await fetch('/api/tipoExamen/' + idTipo + "/", {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    });
    return resp.json();
}

async function getParamExams(tipo) {
    let resp = await fetch('/api/parametroExamen/tipoExamen/?tipoExamen=' + tipo, {
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    });
    return resp.json();
}

async function getUnidad(id) {
    let resp = await fetch('/api/unidadMedida/' + id + '/',{
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    });
    return resp.json();
}

async function getValor(id) {
    let resp = await fetch('/api/valorReferencia/' + id + '/',{
        method : 'GET',
        headers : {
            'Content-Type' : 'application/json',
            'X-CSRF-Token' : getCSRFToken(),
            'Authorization': 'Token ' + getAuthToken()
        }
    });
    return resp.json();
}

async function construirFormTipo(id) {
    let resp1 = await loadTipo(id);
    let resp = await getParamExams(id);
    document.getElementById('nombreTipo').value = resp1.nombre;
    document.getElementById('patologiaTipo').value = resp1.patologia;
    document.getElementById('costoTipo').value = resp1.costo;
    for (let i = 0; i < resp.length; i++){
        let fieldset = document.createElement('fieldset');
        fieldset.className = "seccion1Field"; 
        let parametros = document.createElement('div');
        parametros.classList.add('parametros__box');
        let inputNombre = document.createElement('input');
        inputNombre.placeholder = 'ingrese el nombre del parametro';
        inputNombre.type = 'text';
        inputNombre.required = true;
        inputNombre.value = resp[i]["nombreParametro"];
        inputNombre.readOnly = true;
        let listaUnidades = document.createElement('div');
        listaUnidades.className = "listaElementos";
        let select1 = document.createElement('select');
        let opt = document.createElement('option');
        opt.value = document.getElementById('selectUnidad').options[parseInt(resp[i]["unidad"]) - 1].value;
        opt.textContent = document.getElementById('selectUnidad').options[parseInt(resp[i]["unidad"]) - 1].value;
        select1.append(opt);
        let span = document.createElement('span');
        span.textContent = "agregar unidad de medida";
        span.className = "span-link";
        listaUnidades.appendChild(select1);
        listaUnidades.appendChild(span);
        let listaValores = document.createElement('div'); 
        listaValores.classList.add("listaElementos");
        listaValores.classList.add("listaValores");
        let select2 = document.createElement('select');
        let opt1 = document.createElement('option');
        opt1.value = document.getElementById('valores').options[parseInt(resp[i]["valorReferencia"]) - 1].value;
        opt1.textContent = document.getElementById('valores').options[parseInt(resp[i]["valorReferencia"]) - 1].value;
        opt1.setAttribute('data-id',document.getElementById('valores').options[parseInt(resp[i]["valorReferencia"]) - 1].dataset.id);
        select2.append(opt1);
        let span1 = document.createElement('span');
        span1.textContent = select2.options[select2.selectedIndex].dataset.id;
        select2.addEventListener('change', (e)=>{
            span1.textContent = select2.options[select2.selectedIndex].dataset.id;
        });
        listaValores.appendChild(select2);
        listaValores.appendChild(span1);
        parametros.appendChild(inputNombre);
        parametros.appendChild(listaUnidades);
        parametros.appendChild(listaValores);
        fieldset.appendChild(parametros);
        document.getElementById('tipoExamen2').insertBefore(fieldset, document.getElementById('tipoExamen2').children[document.getElementById('tipoExamen2').children.length - 3]);
    }
    document.getElementById('seccion1field').style.display = 'none';
}