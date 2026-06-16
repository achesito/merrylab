document.addEventListener("DOMContentLoaded", function () {
	const form = document.getElementById("form__maintenance");
	const messageContainer = document.getElementById("message-container");

	form.addEventListener("submit", async function (e) {
		e.preventDefault();

		const formData = {
			nombre: document.getElementById("nombre").value,
			apellido: document.getElementById("apellido").value,
			apellidoMaterno: document.getElementById("apellidoMaterno").value,
			sexo: document.getElementById("sexo").value,
			fechaNacimiento: document.getElementById("fechaNacimiento").value,
			correoElectronico: document.getElementById("correoElectronico").value,
			dui: document.getElementById("dui").value || null,
		};

		try {
			const response = await fetch("/api/paciente/", {
				method: "POST",
				headers: {
					"Content-Type": "application/json",
					"X-CSRFToken": getCookie("csrftoken"),
				},
				body: JSON.stringify(formData),
			});

			const data = await response.json();

			if (response.ok) {
				showMessage("Paciente agregado exitosamente", "success");
				form.reset();
				setTimeout(() => {
					window.location.href = "/";
				}, 2000);
			} else {
				showMessage("Error: " + JSON.stringify(data), "error");
			}
		} catch (error) {
			showMessage("Error en la solicitud: " + error.message, "error");
			console.error("Error:", error);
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
});
