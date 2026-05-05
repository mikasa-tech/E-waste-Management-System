// Main JavaScript file for E-Waste Management System

// Auto-hide flash messages after 5 seconds
document.addEventListener("DOMContentLoaded", function () {
  const flashMessages = document.querySelectorAll(".alert");

  flashMessages.forEach(function (message) {
    setTimeout(function () {
      message.style.animation = "slideOut 0.3s ease-out";
      setTimeout(function () {
        message.remove();
      }, 300);
    }, 5000);
  });
});

// Slide out animation
const style = document.createElement("style");
style.textContent = `
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
  anchor.addEventListener("click", function (e) {
    e.preventDefault();
    const target = document.querySelector(this.getAttribute("href"));
    if (target) {
      target.scrollIntoView({
        behavior: "smooth",
        block: "start",
      });
    }
  });
});

// Form validation helper
function validateForm(formId) {
  const form = document.getElementById(formId);
  if (!form) return true;

  const inputs = form.querySelectorAll(
    "input[required], select[required], textarea[required]",
  );
  let isValid = true;

  inputs.forEach((input) => {
    if (!input.value.trim()) {
      input.style.borderColor = "var(--danger-color)";
      isValid = false;
    } else {
      input.style.borderColor = "var(--border-color)";
    }
  });

  return isValid;
}

// Loading spinner
function showLoader() {
  const loader = document.createElement("div");
  loader.id = "loader";
  loader.innerHTML = '<div class="spinner"></div>';
  loader.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0,0,0,0.5);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 99999;
    `;
  document.body.appendChild(loader);
}

function hideLoader() {
  const loader = document.getElementById("loader");
  if (loader) {
    loader.remove();
  }
}

// Export functions for use in other scripts
window.validateForm = validateForm;
window.showLoader = showLoader;
window.hideLoader = hideLoader;
