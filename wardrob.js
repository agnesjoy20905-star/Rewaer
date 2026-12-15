```javascript
// Get HTML Elements
const filterButtons = document.querySelectorAll(".filter-btn");
const clothingCards = document.querySelectorAll(".clothing-card");

const searchInput = document.getElementById("searchInput");
const emptyMessage = document.getElementById("emptyMessage");


// Selected Category
let selectedCategory = "All";


// Filter Clothes Function
function filterClothes() {

    const searchText = searchInput
        ? searchInput.value.toLowerCase().trim()
        : "";

    let visibleCount = 0;

    clothingCards.forEach(card => {

        const category = card.dataset.category || "";

        const heading = card.querySelector("h3");

        const name = heading
            ? heading.textContent.toLowerCase()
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


    // Show Empty Message
    if (emptyMessage) {

        emptyMessage.style.display =
            visibleCount === 0 ? "block" : "none";

    }

}


// Category Filter Buttons
filterButtons.forEach(button => {

    button.addEventListener("click", function() {

        filterButtons.forEach(btn => {
            btn.classList.remove("active");
        });

        this.classList.add("active");

        selectedCategory = this.dataset.category || "All";

        filterClothes();

    });

});


// Search Clothes
if (searchInput) {

    searchInput.addEventListener("input", filterClothes);

}


// Wardrobe Counts
const totalItems = document.getElementById("totalItems");

const topCount = document.getElementById("topCount");

const bottomCount = document.getElementById("bottomCount");

const otherCount = document.getElementById("otherCount");


// Calculate Categories
const tops = document.querySelectorAll(
    '.clothing-card[data-category="Tops"]'
).length;

const bottoms = document.querySelectorAll(
    '.clothing-card[data-category="Bottoms"]'
).length;

const others = clothingCards.length - tops - bottoms;


// Display Counts
if (totalItems) {
    totalItems.textContent = clothingCards.length;
}

if (topCount) {
    topCount.textContent = tops;
}

if (bottomCount) {
    bottomCount.textContent = bottoms;
}

if (otherCount) {
    otherCount.textContent = others;
}


// Initial Filter
filterClothes();
```
