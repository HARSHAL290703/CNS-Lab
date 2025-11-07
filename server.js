const express = require("express");
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");

const app = express();
const PORT = 3000;
const USER_DATA_FILE = "users.json";

// Middleware
app.use(express.json());
app.use(express.static("public"));

// Load or initialize user data
let users = {};
if (fs.existsSync(USER_DATA_FILE)) {
  users = JSON.parse(fs.readFileSync(USER_DATA_FILE, "utf8"));
}

// Generate salt manually
function generateSalt(length = 16) {
  const chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()";
  let salt = "";
  for (let i = 0; i < length; i++) {
    salt += chars.charAt(Math.floor(Math.random() * chars.length));
  }
  return salt;
}

// Simple hash function using SHA-256
function hashPassword(password, salt) {
  return crypto.createHash("sha256").update(password + salt).digest("hex");
}

// Register new user
app.post("/register", (req, res) => {
  const { username, password } = req.body;

  if (users[username]) {
    return res.json({ success: false, message: "Username already exists!" });
  }

  if (password.length < 6) {
    return res.json({ success: false, message: "Password too short!" });
  }

  const salt = generateSalt();
  const hashedPassword = hashPassword(password, salt);
  users[username] = { salt, password: hashedPassword };

  fs.writeFileSync(USER_DATA_FILE, JSON.stringify(users, null, 2));

  res.json({ success: true, message: "User registered successfully!" });
});

// Login verification
app.post("/login", (req, res) => {
  const { username, password } = req.body;

  if (!users[username]) {
    return res.json({ success: false, message: "User not found!" });
  }

  const { salt, password: storedHash } = users[username];
  const hashToCheck = hashPassword(password, salt);

  if (hashToCheck === storedHash) {
    res.json({ success: true, message: `Welcome, ${username}!` });
  } else {
    res.json({ success: false, message: "Invalid password!" });
  }
});

app.listen(PORT, () => {
  console.log(`Server running on http://localhost:${PORT}`);
});
