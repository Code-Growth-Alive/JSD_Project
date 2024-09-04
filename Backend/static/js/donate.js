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

  // Render PayPal Donation Button
  PayPal.Donation.Button({
    env: "sandbox", // Or 'production' for live environments
    hosted_button_id: "QU8MA7BNSFKHN",
    image: {
      src: "https://pics-v2.sandbox.paypal.com/00/s/M2U2ZDA2MzQtNzc5Ny00Y2E4LTg1OWYtMDM5ZWE3YWYzN2Fh/file.JPG",
      alt: "Faire un don à JSD Grands Lacs",
      title: "Faites un don à JSD pour supporter une cause donnée",
    },
  }).render("#donate-button"); // Render the button inside the modal's footer
});
