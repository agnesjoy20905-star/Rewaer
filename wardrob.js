const filterButtons = document.querySelectorAll(".filter-btn");
const clothingCards = document.querySelectorAll(".clothing-card");

filterButtons.forEach(button => {
    button.addEventListener("click", () => {

        const selectedCategory = button.dataset.filter;

        filterButtons.forEach(btn => {
            btn.classList.remove("active");
        });

        button.classList.add("active");

        clothingCards.forEach(card => {

            if (selectedCategory === "All" ||
                card.dataset.category === selectedCategory) {

                card.style.display = "block";

            } else {

                card.style.display = "none";

            }

        });

    });
});

document.getElementById("totalItems").textContent = clothingCards.length;

document.getElementById("topCount").textContent =
    document.querySelectorAll('[data-category="Top"]').length;

document.getElementById("bottomCount").textContent =
    document.querySelectorAll('[data-category="Bottom"]').length;

document.getElementById("otherCount").textContent =
    clothingCards.length -
    document.querySelectorAll('[data-category="Top"]').length -
    document.querySelectorAll('[data-category="Bottom"]').length;
