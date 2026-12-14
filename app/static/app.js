
const form = document.getElementById("product-form");
const productList = document.getElementById("product-list");
const message = document.getElementById("message");


async function loadProducts() {
    const response = await fetch("/products");
    const products = await response.json();

    productList.innerHTML = "";

    if (products.length === 0) {
        const emptyState = document.createElement("li");

        emptyState.textContent = "No products yet. Add a product to get started.";

        productList.appendChild(emptyState);

        return;
    }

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

            await changeStock(product.id, quantity, "stock-in");
        });

        const stockOutButton = document.createElement("button");

        stockOutButton.textContent = "Stock Out";
        stockOutButton.type = "button";

        stockOutButton.addEventListener("click", async () => {
            const quantity = Number(quantityInput.value);

            await changeStock(product.id, quantity, "stock-out");
        });

        item.appendChild(productInfo);
        item.appendChild(quantityInput);
        item.appendChild(stockInButton);
        item.appendChild(stockOutButton);

        productList.appendChild(item);
    }
}


async function changeStock(productId, quantity, operation) {
    if (!Number.isSafeInteger(quantity) || quantity <= 0) {
        message.textContent = "Quantity must be a positive whole number.";
        return;
    }

    const response = await fetch(
        `/products/${productId}/${operation}`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ quantity: quantity }),
        }
    );

    if (response.status === 409) {
        message.textContent = "Insufficient stock.";
        return;
    }

    if (!response.ok) {
        message.textContent = "Could not update stock.";
        return;
    }

    if (operation === "stock-in") {
        message.textContent = "Stock increased successfully.";
    } else {
        message.textContent = "Stock decreased successfully.";
    }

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
