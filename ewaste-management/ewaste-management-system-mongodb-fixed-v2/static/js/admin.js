// Admin panel JavaScript

// Confirm before updating booking status
document.addEventListener("DOMContentLoaded", function () {
  const statusSelects = document.querySelectorAll(".status-select");

  statusSelects.forEach((select) => {
    const originalValue = select.value;

    select.addEventListener("change", function (e) {
      const newStatus = this.value;
      const confirmed = confirm(
        `Are you sure you want to change status to "${newStatus}"?`,
      );

      if (!confirmed) {
        this.value = originalValue;
        e.preventDefault();
        return false;
      }
    });
  });
});

// Delete location confirmation
function confirmDelete(locationId, locationName) {
  if (confirm(`Are you sure you want to delete "${locationName}"?`)) {
    fetch(`/admin/delete-location/${locationId}`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
    })
      .then((response) => response.json())
      .then((data) => {
        if (data.success) {
          alert(data.message);
          location.reload();
        } else {
          alert("Error: " + data.message);
        }
      })
      .catch((error) => {
        console.error("Error:", error);
        alert("An error occurred");
      });
  }
}

// Cancel booking
function cancelBooking(bookingId) {
  if (confirm("Are you sure you want to cancel this booking?")) {
    fetch(`/user/cancel-booking/${bookingId}`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
    })
      .then((response) => response.json())
      .then((data) => {
        if (data.success) {
          alert(data.message);
          location.reload();
        } else {
          alert("Error: " + data.message);
        }
      })
      .catch((error) => {
        console.error("Error:", error);
        alert("An error occurred");
      });
  }
}

// Export functions
window.confirmDelete = confirmDelete;
window.cancelBooking = cancelBooking;

// Auto-refresh statistics every 30 seconds
function refreshStats() {
  fetch("/admin/statistics")
    .then((response) => response.json())
    .then((data) => {
      // Update stat cards if they exist
      updateStatCard("total_users", data.total_users);
      updateStatCard("total_bookings", data.total_bookings);
      updateStatCard("pending_bookings", data.pending_bookings);
      updateStatCard("completed_bookings", data.completed_bookings);
    })
    .catch((error) => console.error("Error refreshing stats:", error));
}

function updateStatCard(key, value) {
  const card = document.querySelector(`[data-stat="${key}"]`);
  if (card) {
    card.textContent = value;
  }
}

// Optional: Enable auto-refresh
// setInterval(refreshStats, 30000); // Refresh every 30 seconds
