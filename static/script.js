function toggleTheme() {
    document.body.classList.toggle("dark-mode");
}

function validateForm() {
    let irr = document.getElementById("irr").value;
    let lag1 = document.getElementById("lag1").value;
    let lag24 = document.getElementById("lag24").value;
    let roll = document.getElementById("roll").value;
    let temp = document.getElementById("temp").value;

    if (!irr || !lag1 || !lag24 || !roll || !temp) {
        alert("⚠️ Please fill all fields before submitting!");
        return false;
    }

    if (irr < 0 || irr > 1200) {
        alert("Irradiation must be between 0 and 1200.");
        return false;
    }

    if (temp < 10 || temp > 90) {
        alert("Module temperature should be between 10°C and 90°C.");
        return false;
    }

    return true;
}
