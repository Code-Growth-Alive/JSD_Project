document.addEventListener("DOMContentLoaded", function () {
  document
    .querySelector("#donate-button")
    .addEventListener("click", function (event) {
      event.preventDefault();
      const name = document.getElementById("name").value;
      const email = document.getElementById("email").value;
      const montant = document.getElementById("montant").value;
      alert(
        "Nom: " + name + "\nEmail: " + email + "\nMontant du don: " + montant
      );
      document.getElementById("donationForm").submit();
    });
  PayPal.Donation.Button({
    env: "sandbox",
    hosted_button_id: "QU8MA7BNSFKHN",
    image: {
      src: "https://pics-v2.sandbox.paypal.com/00/s/M2U2ZDA2MzQtNzc5Ny00Y2E4LTg1OWYtMDM5ZWE3YWYzN2Fh/file.JPG",
      alt: "Faire un don à JSD Grands Lacs",
      title: "Faites un don à JSD pour supporter une cause donnée",
    },
  }).render("#donate-button");
});
