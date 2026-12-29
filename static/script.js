const marksInputs = document.querySelectorAll(".marks");

const totalDisplay = document.getElementById("live-total");
const percentDisplay = document.getElementById("live-percent");

function calculateMarks() {

    let total = 0;

    marksInputs.forEach(function(input) {

        let marks = Number(input.value);

        if (marks >= 0 && marks <= 100) {
            total += marks;
        }

    });

    let percentage = (total / 500) * 100;

    totalDisplay.textContent = total;

    percentDisplay.textContent =
        percentage.toFixed(2) + "%";
}

marksInputs.forEach(function(input) {

    input.addEventListener("input", calculateMarks);

});


// Confirm before deleting a result

document.querySelectorAll(".delete-form")
    .forEach(function(form) {

        form.addEventListener("submit", function(event) {

            let answer = confirm(
                "Are you sure you want to delete this result?"
            );

            if (!answer) {
                event.preventDefault();
            }

        });

    });