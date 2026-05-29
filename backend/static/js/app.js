document.addEventListener("DOMContentLoaded", () => {
    const menuLinks = document.querySelectorAll(".nav-links a");
    menuLinks.forEach((link) => {
        if (link.href === window.location.href) {
            link.classList.add("active");
        }
    });
});
