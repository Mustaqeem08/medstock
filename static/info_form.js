document.getElementById('storeForm').addEventListener('submit', function(e) {
  

  const owner = document.getElementById('ownerName').value;
  const email = document.getElementById('email').value;
  const phone = document.getElementById('phone').value;
  const license = document.getElementById('license').value;
  const monFri = document.getElementById('monFri').value;
  const saturday = document.getElementById('saturday').value;
  const sunday = document.getElementById('sunday').value;

  const result = `
🧾 Registration Summary:
----------------------------
👤 Owner Name: ${owner}
📧 Email: ${email}
📞 Phone: ${phone}
🔖 License No: ${license}

🕒 Working Hours:
  Mon - Fri: ${monFri}
  Saturday: ${saturday}
  Sunday: ${sunday}
  `;

  document.getElementById('result').textContent = result;
  document.getElementById('result').style.display = 'block';

  this.reset();
});
