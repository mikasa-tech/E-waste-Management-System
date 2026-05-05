// Authentication page JavaScript

document.addEventListener("DOMContentLoaded", function () {
  // Auto-focus first input field
  const firstInput = document.querySelector(
    'input[type="text"], input[type="email"]',
  );
  if (firstInput) {
    firstInput.focus();
  }

  // Password toggle visibility (if needed in future)
  const passwordToggles = document.querySelectorAll(".password-toggle");
  passwordToggles.forEach((toggle) => {
    toggle.addEventListener("click", function () {
      const input = this.previousElementSibling;
      if (input.type === "password") {
        input.type = "text";
        this.textContent = "🙈";
      } else {
        input.type = "password";
        this.textContent = "👁️";
      }
    });
  });
});
