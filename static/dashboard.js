// Store medicines in an array
let medicines = [];

// Function to render stock table
function renderStockTable() {
    const tbody = document.querySelector("#check-stock tbody");
    tbody.innerHTML = "";
    medicines.forEach(med => {
        const tr = document.createElement("tr");
        tr.innerHTML = `
            <td>${med.name}</td>
            <td>${med.quantity}</td>
            <td>${med.expiry || "N/A"}</td>
            <td>${med.price}</td>
        `;
        tbody.appendChild(tr);
    });
}

// Add Medicine
// document.querySelector('#add-medicine form').addEventListener('submit', function (e) {
//     e.preventDefault();
//     const name = document.getElementById("medicine-name").value.trim();
//     const quantity = parseInt(document.getElementById("quantity").value.trim(), 10);
//     const expiry = document.getElementById("expiry-date").value;
//     const price = parseFloat(document.getElementById("price").value.trim());

//     if (name && quantity > 0 && price >= 0) {
//         medicines.push({ name, quantity, expiry, price });
//         renderStockTable();
//         alert(`${name} added successfully.`);
//         this.reset();
//     } else {
//         alert("Please enter valid inputs.");
//     }
// });

// Update stock form submit handler
document.querySelector('#update-stock form').addEventListener('submit', function(e) {
    e.preventDefault();
  
    const medId = document.getElementById("update-medicine-id").value.trim();
    const newQuantity = parseInt(document.getElementById("new-quantity").value.trim(), 10);
    const newPrice = parseFloat(document.getElementById("new-price").value.trim());
    const newExpiry = document.getElementById("new-expiry-date").value;
  
    if (!medId) {
      alert("Please enter Medicine ID");
      return;
    }
  
    if (isNaN(newQuantity) || newQuantity < 0) {
      alert("Please enter a valid quantity");
      return;
    }
  
    if (isNaN(newPrice) || newPrice < 0) {
      alert("Please enter a valid price");
      return;
    }
  
    // Find medicine in the array
    const medIndex = medicines.findIndex(med => med.name.toLowerCase() === medId.toLowerCase());
  
    if (medIndex === -1) {
      alert("Medicine not found.");
      return;
    }
  
    // Update values
    medicines[medIndex].quantity = newQuantity;
    medicines[medIndex].price = newPrice;
    medicines[medIndex].expiry = newExpiry;
  
    renderStockTable();
    alert(`Stock for ${medicines[medIndex].name} updated successfully.`);
    this.reset();
  });

