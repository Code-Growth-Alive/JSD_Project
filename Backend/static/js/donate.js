document.addEventListener("DOMContentLoaded", function () {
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