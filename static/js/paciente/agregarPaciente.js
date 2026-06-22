function getCSRFToken() {
	// Primero intenta obtener del meta tag
	let token = document
		.querySelector('meta[name="csrf_token"]')
		?.getAttribute("content");

	// Si no existe, intenta obtener de la cookie
	if (!token) {
		token = getCookie("csrftoken");
	}

	return token;
}

function getAuthToken() {
	return localStorage.getItem("token");
}

function getCookie(name) {
	let cookieValue = null;
	if (document.cookie && document.cookie !== "") {
		const cookies = document.cookie.split(";");
		for (let i = 0; i < cookies.length; i++) {
			const cookie = cookies[i].trim();
			if (cookie.substring(0, name.length + 1) === name + "=") {
				cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
				break;
			}
		}
	}
	return cookieValue;
}

document.addEventListener("DOMContentLoaded", function () {
	const form = document.getElementById("form__maintenance");
	const messageContainer = document.getElementById("message-container");

	form.addEventListener("submit", async function (e) {
		let met = "";
		let id = "";
		e.preventDefault();
		let params = location.pathname.split("/");

		if (params[2] != "") {
			met = "PUT";
			id = params[2] + "/";
		} else {
			met = "POST";
		}

		const formData = {
			nombre: document.getElementById("nombre").value,
			apellido: document.getElementById("apellido").value,
			apellidoMaterno: document.getElementById("apellidoMaterno").value,
			sexo: document.getElementById("sexo").value,
			fechaNacimiento: document.getElementById("fechaNacimiento").value,
			correoElectronico:
				document.getElementById("correoElectronico").value || null,
			dui: document.getElementById("dui").value || null,
		};

		try {
			const headers = {
				"Content-Type": "application/json",
				"X-CSRFToken": getCSRFToken(),
				Authorization: "Token " + getAuthToken(),
			};

			const response = await fetch("/api/paciente/" + id, {
				method: met,
<<<<<<< HEAD
				headers: {
					"Content-Type": "application/json",
					"X-CSRFToken": getCookie("csrftoken"),
					'Authorization': 'Token ' + getAuthToken()
				},
=======
				headers: headers,
>>>>>>> 94a7333d530c5130c3b895314c2cd952f3db8bbb
				body: JSON.stringify(formData),
			});

			if (response.status === 401 || response.status === 403) {
				showMessage("Sesión expirada. Inicia sesión nuevamente.", "error");
				localStorage.removeItem("token");
				localStorage.removeItem("username");
				setTimeout(() => {
					window.location.href = "/";
				}, 2000);
				return;
			}

			const data = await response.json();

			if (response.ok) {
				showMessage("Paciente agregado exitosamente", "success");
				form.reset();

				setTimeout(() => {
					window.location.href = "/consultarRegistro/1";
				}, 2000);
			} else {
				console.error("Error en respuesta:", data);
				showMessage("Error: " + JSON.stringify(data), "error");
			}
		} catch (error) {
			console.error("Error en la solicitud:", error);
			showMessage("Error en la solicitud: " + error.message, "error");
		}
	});

	function showMessage(message, type) {
		messageContainer.innerHTML = `<div class="message ${type}">${message}</div>`;
		messageContainer.classList.add("show");
		messageContainer.style.display = "block";

		if (type === "error") {
			setTimeout(() => {
				messageContainer.classList.remove("show");
				messageContainer.innerHTML = "";
			}, 5000);
		}
	}
});
