// Form validation JavaScript

// Email validation
function validateEmail(email) {
  const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return re.test(email);
}

// Phone validation (Indian format)
function validatePhone(phone) {
  const re = /^[6-9]\d{9}$/;
  return re.test(phone);
}

// Password strength validation
function validatePassword(password) {
  const errors = [];

  if (password.length < 8) {
    errors.push("Password must be at least 8 characters long");
  }

  if (!/[A-Z]/.test(password)) {
    errors.push("Password must contain at least one uppercase letter");
  }

  if (!/[a-z]/.test(password)) {
    errors.push("Password must contain at least one lowercase letter");
  }

  if (!/\d/.test(password)) {
    errors.push("Password must contain at least one number");
  }

  return {
    valid: errors.length === 0,
    errors: errors,
  };
}

// Real-time validation for email input
document.addEventListener("DOMContentLoaded", function () {
  const emailInput = document.getElementById("email");
  if (emailInput) {
    emailInput.addEventListener("blur", function () {
      if (this.value && !validateEmail(this.value)) {
        this.style.borderColor = "var(--danger-color)";
        showError(this, "Please enter a valid email address");
      } else {
        this.style.borderColor = "var(--border-color)";
        hideError(this);
      }
    });
  }
});

// Real-time validation for phone input
document.addEventListener("DOMContentLoaded", function () {
  const phoneInput = document.getElementById("phone");
  if (phoneInput) {
    phoneInput.addEventListener("input", function () {
      // Allow only digits
      this.value = this.value.replace(/\D/g, "");

      // Limit to 10 digits
      if (this.value.length > 10) {
        this.value = this.value.slice(0, 10);
      }
    });

    phoneInput.addEventListener("blur", function () {
      if (this.value && !validatePhone(this.value)) {
        this.style.borderColor = "var(--danger-color)";
        showError(this, "Please enter a valid 10-digit mobile number");
      } else {
        this.style.borderColor = "var(--border-color)";
        hideError(this);
      }
    });
  }
});

// Real-time validation for password
document.addEventListener("DOMContentLoaded", function () {
  const passwordInput = document.getElementById("password");
  const confirmPasswordInput = document.getElementById("confirm_password");

  if (passwordInput) {
    passwordInput.addEventListener("input", function () {
      const result = validatePassword(this.value);
      if (!result.valid && this.value.length > 0) {
        this.style.borderColor = "var(--danger-color)";
      } else {
        this.style.borderColor = "var(--border-color)";
      }
    });
  }

  if (confirmPasswordInput && passwordInput) {
    confirmPasswordInput.addEventListener("input", function () {
      if (this.value !== passwordInput.value && this.value.length > 0) {
        this.style.borderColor = "var(--danger-color)";
        showError(this, "Passwords do not match");
      } else {
        this.style.borderColor = "var(--border-color)";
        hideError(this);
      }
    });
  }
});

// Helper functions to show/hide errors
function showError(input, message) {
  hideError(input); // Remove any existing error

  const errorDiv = document.createElement("div");
  errorDiv.className = "error-message";
  errorDiv.style.cssText =
    "color: var(--danger-color); font-size: 13px; margin-top: 5px;";
  errorDiv.textContent = message;

  input.parentNode.appendChild(errorDiv);
}

function hideError(input) {
  const existingError = input.parentNode.querySelector(".error-message");
  if (existingError) {
    existingError.remove();
  }
}

// OTP input - only allow digits
document.addEventListener("DOMContentLoaded", function () {
  const otpInput = document.getElementById("otp");
  if (otpInput) {
    otpInput.addEventListener("input", function () {
      this.value = this.value.replace(/\D/g, "");
      if (this.value.length > 6) {
        this.value = this.value.slice(0, 6);
      }
    });
  }
});
