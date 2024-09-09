document.addEventListener("DOMContentLoaded", function () {
  document
    .querySelector("#donationForm")
    .addEventListener("submit", function (event) {
      event.preventDefault();
      const name = document.getElementById("name").value;
      const email = document.getElementById("email").value;
      const montant = parseInt(document.getElementById("montant").value, 10);
      this.submit();
    });
});
