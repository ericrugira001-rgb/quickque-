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
