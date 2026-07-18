// ================= CLOCK =================

function updateClock() {

    const now = new Date();

    const clockEl = document.getElementById("clock");

    if (clockEl) {
        clockEl.textContent = now.toLocaleTimeString();
    }

}

setInterval(updateClock, 1000);
updateClock();


// ================= TODAY'S DATE (index.html hero) =================

const todayDateEl = document.getElementById("todayDate");

if (todayDateEl) {
    const today = new Date();
    todayDateEl.textContent = today.toDateString();
}


// ================= BOOK BUTTON (index.html) =================

const bookBtn = document.getElementById("bookBtn");

if (bookBtn) {

    bookBtn.addEventListener("click", function () {
        bookBtn.innerHTML = "Loading...";
    });

}


// ================= BOOKING FORM (book.html) =================

const bookingForm = document.getElementById("bookingForm");

if (bookingForm) {

    bookingForm.addEventListener("submit", function (e) {

        e.preventDefault();

        // Generate a simple random queue number for demo purposes
        const queueNumber = "Q-" + Math.floor(100 + Math.random() * 900);

        alert("Booking confirmed! Your queue number is " + queueNumber);

        bookingForm.reset();

    });

}


// ================= CONTACT FORM (contact.html) =================

const contactForm = document.getElementById("contactForm");

if (contactForm) {

    contactForm.addEventListener("submit", function (e) {

        e.preventDefault();

        alert("Thanks for reaching out! We'll get back to you soon.");

        contactForm.reset();

    });

}
