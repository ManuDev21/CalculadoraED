function resolver() {

    const ecuacion = document.getElementById("ecuacion").value;

    Swal.fire({
        title: 'Procesando...',
        didOpen: () => {
            Swal.showLoading()
        }
    })

    fetch("/resolver", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ ecuacion: ecuacion })
    })
        .then(res => res.json())
        .then(data => {

            Swal.close()

            if (data.error) {
                Swal.fire("Error", data.error, "error")
                return
            }

            document.getElementById("procedimiento").innerText = data.procedimiento
            document.getElementById("solucion").innerText = data.solucion
            document.getElementById("grafica").src = "data:image/png;base64," + data.grafica
        })
}
