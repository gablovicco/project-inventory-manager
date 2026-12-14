
const form = document.getElementById("product-form");
const productList = document.getElementById("product-list");
const message = document.getElementById("message");


async function loadProducts() {
    const response = await fetch("/products");
    const products = await response.json();

    productList.innerHTML = "";

    for (const product of products) {
        const item = document.createElement("li");

        const productInfo = document.createElement("p");

        productInfo.textContent =
            `${product.name} — Quantity: ${product.current_quantity}, ` +
            `Minimum: ${product.minimum_stock_level}`;

        const quantityInput = document.createElement("input");

        quantityInput.type = "number";
        quantityInput.min = "1";
        quantityInput.step = "1";
        quantityInput.value = "1";
        quantityInput.setAttribute("aria-label", "Stock quantity");

        const stockInButton = document.createElement("button");

        stockInButton.textContent = "Stock In";
        stockInButton.type = "button";

        stockInButton.addEventListener("click", async () => {
            const quantity = Number(quantityInput.value);

            await stockIn(product.id, quantity);
        });

        item.appendChild(productInfo);
        item.appendChild(quantityInput);
        item.appendChild(stockInButton);

        productList.appendChild(item);
    }
}


async function stockIn(productId, quantity) {
    if (!Number.isSafeInteger(quantity) || quantity <= 0) {
        message.textContent = "Quantity must be a positive whole number.";
        return;
    }

    const response = await fetch(
        `/products/${productId}/stock-in`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ quantity: quantity }),
        }
    );

    if (!response.ok) {
        message.textContent = "Could not increase stock.";
        return;
    }

    message.textContent = "Stock increased successfully.";

    await loadProducts();
}


form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const product = {
        name: document.getElementById("name").value,
        current_quantity: Number(
            document.getElementById("current-quantity").value
        ),
        minimum_stock_level: Number(
            document.getElementById("minimum-stock-level").value
        ),
    };

    const response = await fetch("/products", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify(product),
    });

    if (!response.ok) {
        message.textContent = "Could not add product.";
        return;
    }

    message.textContent = "Product added successfully.";

    form.reset();

    document.getElementById("current-quantity").value = 0;
    document.getElementById("minimum-stock-level").value = 0;

    await loadProducts();
});


loadProducts();
