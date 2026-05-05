// Booking page JavaScript

document.addEventListener("DOMContentLoaded", function () {
  // Set minimum date to today
  const dateInput = document.getElementById("preferred_date");
  if (dateInput) {
    const today = new Date().toISOString().split("T")[0];
    dateInput.min = today;
  }
});

// Load locations based on selected city
function loadLocations() {
  const city = document.getElementById("city").value;
  const locationSelect = document.getElementById("location_id");

  if (!city) {
    locationSelect.innerHTML = '<option value="">First select a city</option>';
    locationSelect.disabled = true;
    return;
  }

  locationSelect.disabled = true;
  locationSelect.innerHTML = '<option value="">Loading...</option>';

  fetch(`/user/get-locations/${city}`)
    .then((response) => response.json())
    .then((data) => {
      locationSelect.innerHTML =
        '<option value="">Select a collection center</option>';

      if (data.length === 0) {
        locationSelect.innerHTML =
          '<option value="">No centers available in this city</option>';
        return;
      }

      data.forEach((location) => {
        const option = document.createElement("option");
        option.value = location.id;
        option.textContent = `${location.name} - ${location.address}`;
        option.dataset.contactNumber = location.contact_number;
        option.dataset.operatingHours = location.operating_hours;
        locationSelect.appendChild(option);
      });

      locationSelect.disabled = false;
    })
    .catch((error) => {
      console.error("Error loading locations:", error);
      locationSelect.innerHTML =
        '<option value="">Error loading locations</option>';
    });
}

// Show location details when selected
document.addEventListener("DOMContentLoaded", function () {
  const locationSelect = document.getElementById("location_id");
  if (locationSelect) {
    locationSelect.addEventListener("change", function () {
      const selectedOption = this.options[this.selectedIndex];
      if (selectedOption && selectedOption.dataset.contactNumber) {
        // You can show location details here if needed
        console.log("Contact:", selectedOption.dataset.contactNumber);
        console.log("Hours:", selectedOption.dataset.operatingHours);
      }
    });
  }
});

// Validate booking form before submission
document.addEventListener("DOMContentLoaded", function () {
  const bookingForm = document.querySelector(".booking-form");
  if (bookingForm) {
    bookingForm.addEventListener("submit", function (e) {
      const dateInput = document.getElementById("preferred_date");
      const selectedDate = new Date(dateInput.value);
      const today = new Date();
      today.setHours(0, 0, 0, 0);

      if (selectedDate < today) {
        e.preventDefault();
        alert("Please select a date that is today or in the future.");
        return false;
      }

      const contactNumber = document.getElementById("contact_number").value;
      if (contactNumber.length !== 10) {
        e.preventDefault();
        alert("Please enter a valid 10-digit contact number.");
        return false;
      }
    });
  }
});
