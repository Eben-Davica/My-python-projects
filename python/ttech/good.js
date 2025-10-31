let attempts = 0;

function login() {
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;
  const message = document.getElementById("message");

  if (username === "chizzy" && password === "david") {
    message.style.color = "green";
    message.textContent = "Login successful!";
    setTimeout(() => {
      window.location.href = "welcome.html";
    }, 1000);
  } else {
    attempts++;
    message.style.color = "red";
    message.textContent = `Login failed! Attempt ${attempts} of 3`;

    if (attempts >= 3) {
      document.getElementById("loginForm").style.display = "none";
      alert("Maximum login attempts exceeded. Try again later.");
    }
  }
}
