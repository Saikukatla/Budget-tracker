document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("addForm");
    if (form) {
        form.addEventListener("submit", function () {
            document.body.classList.add("fade-out");
        });
    }
});

function confirmReset() {
    if (confirm("Are you sure to reset all data?")) {
        document.body.classList.add("shake");
        setTimeout(() => window.location.href = "/reset", 500);
    }
}
