
const form = document.getElementById("contact-form");
const submitButton = form.querySelector('button[type="submit"]');

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    if (!form.reportValidity()) return;

    const formData = new FormData(form);

    const data = {
        name: formData.get("name"),
        email: formData.get("email"),
        message: formData.get("message")
    };

    submitButton.disabled = true;
    submitButton.textContent = "Sending...";

    try {
        const response = await fetch("https://portfolio-api-m8xg.onrender.com/contact", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Something went wrong.");
        }

        alert(result.message);
        form.reset();

    } catch (error) {
        alert(error.message);

    } finally {
        submitButton.disabled = false;
        submitButton.textContent = "Send Message";
    }
});
