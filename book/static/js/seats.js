const seats = document.querySelectorAll(".seat.available");

seats.forEach(seat => {
    seat.addEventListener("click", function () {
        this.classList.toggle("selected");
    });
});
