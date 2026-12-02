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