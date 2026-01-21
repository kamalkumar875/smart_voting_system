const API_BASE = "http://127.0.0.1:8000";
let ADMIN_PASSWORD = "";

function login() {
    const pass = document.getElementById("adminPassword").value;
    if (!pass) return alert("Enter admin password");
    ADMIN_PASSWORD = pass;
    document.getElementById("loginBox").classList.add("hidden");
    document.getElementById("adminPanel").classList.remove("hidden");
}

function setStatus(message, success = true) {
    const box = document.getElementById("statusBox");
    box.style.color = success ? "#00e676" : "#ff5252";
    box.innerText = message;
}

function registerVoter() {
    const voterId = document.getElementById("registerVoterId").value.trim();
    fetch(`${API_BASE}/admin/register/${voterId}`, {
        method: "POST",
        headers: {
            "X-Admin-Password": ADMIN_PASSWORD
        }
    })
    .then(res => {
        if (!res.ok) throw new Error();
        return res.json();
    })
    .then(() => setStatus("Voter registered"))
    .catch(() => setStatus("Unauthorized or error", false));
}

function allowVote() {
    const voterId = document.getElementById("allowVoterId").value.trim();
    fetch(`${API_BASE}/admin/allow-vote/${voterId}`, {
        method: "POST",
        headers: {
            "X-Admin-Password": ADMIN_PASSWORD
        }
    })
    .then(res => {
        if (!res.ok) throw new Error();
        return res.json();
    })
    .then(() => setStatus("Vote enabled"))
    .catch(() => setStatus("Unauthorized or error", false));
}

