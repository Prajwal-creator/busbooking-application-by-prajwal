const seats = document.querySelectorAll('.seat.available');
seats.forEach(seat => {
    seat.addEventListener('click', () => {
        seat.classList.toggle('selected');
        seat.style.background = seat.classList.contains('selected') ? '#ffd700' : '#4caf50';
    });
});