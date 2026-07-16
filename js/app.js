// ================= CLOCK =================
function updateClock() {
    const now = new Date();
    document.getElementById("clock").textContent = now.toLocaleTimeString();
}
setInterval(updateClock, 1000);
updateClock();

// ================= DATE =================
const today = new Date();
document.getElementById("date").textContent = today.toDateString();

// ================= BOOK BUTTON =================
const bookBtn = document.getElementById("bookBtn");
if (bookBtn) {
    bookBtn.addEventListener("click", function () {
        bookBtn.innerHTML = "Loading...";
    });
}

// ================= BOOKING FORM =================
const bookingForm = document.getElementById("bookingForm");
if (bookingForm) {
    bookingForm.addEventListener("submit", function (e) {
        e.preventDefault();
        alert("Booking submitted! We'll notify you with your queue number.");
        bookingForm.reset();
    });
}