const password = document.getElementById("password");
const voirbtn = document.getElementById("voirbtn");
const voirmdp = document.getElementById("voirmdp");
const cachermdp = document.getElementById("cachermdp")

voirbtn.addEventListener("click", () => {

    if (password.type === "password") {
        password.type = "text"
        cachermdp.style.display = "block"
        voirmdp.style.display = "none"
    } else {
        password.type = "password"
        cachermdp.style.display = "none"
        voirmdp.style.display = "block"
    }

});


const horloge = document.getElementById("horloge");

function heurConf() {
    const maintenant = new Date();

    const heure = maintenant.toLocaleTimeString('fr-FR', {
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',
        hour12: false
    });

    horloge.textContent = heure;
}

heurConf();

setInterval(heurConf, 1000);