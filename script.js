// Display the current year in the footer
document.getElementById("year").textContent =
    new Date().getFullYear();

// Welcome message in browser console
console.log("Welcome to My Portfolio!");
// Contact Form Submission

document.getElementById("contactForm").addEventListener("submit", function(event) {

    event.preventDefault();

    let name = document.getElementById("name").value;
    let email = document.getElementById("email").value;
    let message = document.getElementById("message").value;

    document.getElementById("response").innerHTML =
        "Thank you, " + name + "! Your message has been submitted successfully.";

    document.getElementById("contactForm").reset();

});