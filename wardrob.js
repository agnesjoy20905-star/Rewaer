
const filterButtons = document.querySelectorAll(".filter-btn");
const clothingCards = document.querySelectorAll(".clothing-card");

const searchInput = document.getElementById("searchInput");
const emptyMessage = document.getElementById("emptyMessage");

// Category Filter
let selectedCategory = "All";

function filterClothes() {

    const searchText = searchInput
        ? searchInput.value.toLowerCase().trim()
        : "";

    let visibleCount = 0;

    clothingCards.forEach(card => {

        const category = card.dataset.category;

        const name = card.querySelector("h3")
            ? card.querySelector("h3").textContent.toLowerCase()
            : "";

        const categoryMatch =
            selectedCategory === "All" ||
            category === selectedCategory;

        const searchMatch = name.includes(searchText);

        if (categoryMatch && searchMatch) {
            card.style.display = "";
            visibleCount++;
        } else {
            card.style.display = "none";
        }

    });

    if (emptyMessage) {
        emptyMessage.style.display =
            visibleCount === 0 ? "block" : "none";
    }
}

// Filter Button Click
filterButtons.forEach(button => {

    button.addEventListener("click", () => {

        filterButtons.forEach(btn => {
            btn.classList.remove("active");
        });

        button.classList.add("active");

        selectedCategory = button.dataset.category;

        filterClothes();

    });

});

// Search
if (searchInput) {
    searchInput.addEventListener("input", filterClothes);
}

// Wardrobe Counts
const totalItems = document.getElementById("totalItems");
const topCount = document.getElementById("topCount");
const bottomCount = document.getElementById("bottomCount");
const otherCount = document.getElementById("otherCount");

const tops = document.querySelectorAll(
    '.clothing-card[data-category="Tops"]'
).length;

const bottoms = document.querySelectorAll(
    '.clothing-card[data-category="Bottoms"]'
).length;

const others = clothingCards.length - tops - bottoms;

if (totalItems) totalItems.textContent = clothingCards.length;
if (topCount) topCount.textContent = tops;
if (bottomCount) bottomCount.textContent = bottoms;
if (otherCount) otherCount.textContent = others;
