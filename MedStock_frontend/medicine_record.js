document.getElementById('medicine-form').addEventListener('submit', function (event) {
    event.preventDefault();

    let name = document.getElementById('medicine-name').value.trim();
    let quantity = document.getElementById('quantity').value.trim();
    let expiryDate = document.getElementById('expiry-date').value;
    let price = document.getElementById('price').value.trim();
    
    // Basic Validation
    document.querySelectorAll('.error-message').forEach(e => e.textContent = "");
    
    if (name === "" || quantity === "" || price === "") {
        if (name === "") document.querySelector("#medicine-name + .error-message").textContent = "Required";
        if (quantity === "") document.querySelector("#quantity + .error-message").textContent = "Required";
        if (price === "") document.querySelector("#price + .error-message").textContent = "Required";
        return;
    }

    let table = document.getElementById('medicine-table').getElementsByTagName('tbody')[0];
    let newRow = table.insertRow();
    
    newRow.innerHTML = `
        <td>${name}</td>
        <td>${quantity}</td>
        <td>${expiryDate}</td>
        <td>${price}</td>
        <td><button class="delete-btn">Delete</button></td>
    `;

    document.getElementById('medicine-form').reset();

    // Delete record
    newRow.querySelector(".delete-btn").addEventListener("click", function () {
        newRow.remove();
    });
});

// Dark Mode Toggle
document.getElementById('toggle-theme').addEventListener('click', function () {
    document.body.classList.toggle('dark-mode');
    this.textContent = document.body.classList.contains('dark-mode') ? "☀️ Light Mode" : "🌙 Dark Mode";
});
document.getElementById('medicine-form').addEventListener('submit', function (event) {
    event.preventDefault();

    let name = document.getElementById('medicine-name').value;
    let quantity = document.getElementById('quantity').value;
    let expiryDate = document.getElementById('expiry-date').value;
    let price = document.getElementById('price').value;

    let table = document.getElementById('medicine-table').getElementsByTagName('tbody')[0];
    let newRow = table.insertRow();

    newRow.innerHTML = `
        <td>${name}</td>
        <td>${quantity}</td>
        <td>${expiryDate}</td>
        <td>${price}</td>
        <td><button class="delete-btn">❌</button></td>
    `;

    document.getElementById('medicine-form').reset();
    document.getElementById('confirmation-message').classList.remove('hidden');

    setTimeout(() => {
        document.getElementById('confirmation-message').classList.add('hidden');
    }, 2000);

    newRow.querySelector(".delete-btn").addEventListener("click", function () {
        newRow.remove();
    });
});

function searchTable() {
    let input = document.getElementById("search-bar").value.toLowerCase();
    let rows = document.querySelectorAll("#medicine-table tbody tr");

    rows.forEach(row => {
        row.style.display = row.textContent.toLowerCase().includes(input) ? "" : "none";
    });
}
