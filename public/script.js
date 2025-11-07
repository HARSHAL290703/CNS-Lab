document.getElementById("loginBtn").addEventListener("click", () => handleRequest("login"));
document.getElementById("registerBtn").addEventListener("click", () => handleRequest("register"));

function handleRequest(endpoint) {
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;

  fetch(`/${endpoint}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password })
  })
    .then(res => res.json())
    .then(data => {
      const msg = document.getElementById("message");
      msg.textContent = data.message;
      msg.style.color = data.success ? "green" : "red";
    });
}