const form = document.getElementById('sales-form');
const salesTable = document.getElementById('sales-table-body');
const productRows = document.getElementById('product-rows');
const addRowBtn = document.getElementById('add-row');

addRowBtn.addEventListener('click', () => {
  const newRow = document.createElement('div');
  newRow.classList.add('product-row');
  newRow.innerHTML = `
    <input type="text" name="productName" placeholder="Product Name" required>
    <input type="number" name="stock" placeholder="Stock" required>
    <input type="number" name="price" placeholder="Price" step="0.01" required>
    <input type="number" name="quantity" placeholder="Quantity" required>
    <button type="button" class="remove-btn" onclick="removeRow(this)">🗑</button>
  `;
  productRows.appendChild(newRow);
});

function removeRow(button) {
  const row = button.closest('.product-row');
  if (productRows.children.length > 1) {
    row.remove();
  } else {
    alert("At least one product row is required.");
  }
}

form.addEventListener('submit', function (e) {
  e.preventDefault();
  const rows = productRows.querySelectorAll('.product-row');

  rows.forEach(row => {
    const name = row.querySelector('[name="productName"]').value.trim();
    const stock = row.querySelector('[name="stock"]').value;
    const price = row.querySelector('[name="price"]').value;
    const qty = row.querySelector('[name="quantity"]').value;

    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>${name}</td>
      <td>${stock}</td>
      <td>$${parseFloat(price).toFixed(2)}</td>
      <td>${qty}</td>
    `;
    salesTable.appendChild(tr);
  });

  form.reset();
  productRows.innerHTML = '';
  addRowBtn.click();
});
