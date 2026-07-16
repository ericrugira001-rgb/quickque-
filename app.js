// ================= CLOCK =================

function updateClock(){

    const now = new Date();

    document.getElementById("clock").textContent =
    now.toLocaleTimeString();

}

setInterval(updateClock,1000);

updateClock();


// ================= DATE =================

const today = new Date();

document.getElementById("date").textContent =
today.toDateString();


// ================= BOOK BUTTON =================

const bookBtn = document.getElementById("bookBtn");

bookBtn.addEventListener("click",function(){

    bookBtn.innerHTML="Loading...";

});
