async function obtenerDatos() {
    const res = await fetch("http://127.0.0.1:5000/datos");
    const data = await res.json();

    document.getElementById("temp").textContent = data.temperatura + " °C";
    document.getElementById("presion").textContent = data.presion + " hPa";
}

setInterval(obtenerDatos, 2000);
obtenerDatos();