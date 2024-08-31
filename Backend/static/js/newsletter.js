document
  .getElementById("subscribe-form")
  .addEventListener("submit", async (e) => {
    e.preventDefault();

    const email = document.getElementById("email").value;
    const messageElement = document.getElementById("message");

    messageElement.textContent = "Veuillez patientez...";

    try {
      const response = await fetch("http://localhost:3000/api/subscribe", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ email }),
      });

      const result = await response.text();

      if (response.ok) {
        messageElement.style.color = "green";
        setTimeout(() => {
          messageElement.textContent = `${result}`;
        }, 2000);
      } else {
        messageElement.style.color = "red";
        setTimeout(() => {
          messageElement.textContent = `Erreur: ${result}`;
        }, 3000);
      }
    } catch (error) {
      messageElement.style.color = "red";
      setTimeout(() => {
        messageElement.textContent = `Erreur: ${error.message}`;
      }, 2000);
    }
  });


const form = document.getElementsByClassName("newsletter-form");
form.addEventListener('submit', (e)=>{
  e.preventDefault();
  console.log("Form submitted");
})