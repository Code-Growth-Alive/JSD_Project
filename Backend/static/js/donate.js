document.addEventListener("DOMContentLoaded", function () {
  // Handle form submission
  document
    .querySelector("#donationForm")
    .addEventListener("submit", function (event) {
      event.preventDefault(); // Prevent the default form submission

      // Capture form data
      const name = document.getElementById("name").value;
      const email = document.getElementById("email").value;
      const montant = parseInt(document.getElementById("montant").value, 10);

      // Display the captured data (for testing purposes)
      alert(
        "Nom: " + name + "\nEmail: " + email + "\nMontant du don: " + montant
      );

      // Optionally handle the form data with AJAX here
      this.submit(); // Submit the form after the alert
    });

  
});
