const button = document.getElementById("showMessageBtn");
const message = document.getElementById("message");

button.addEventListener("click", () => {
    message.textContent = "Thanks for visiting my portfolio!";
});
