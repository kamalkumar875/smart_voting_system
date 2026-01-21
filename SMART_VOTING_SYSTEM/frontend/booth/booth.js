const API_BASE = "http://127.0.0.1:8000";

function setStatus(message, success = true) {
    const box = document.getElementById("statusBox");
    box.style.color = success ? "#00e676" : "#ff5252";
    box.innerText = message;
}

function checkStatus() {
    const voterId = document.getElementById("voterIdInput").value.trim();
    if (!voterId) {
        setStatus("Please enter voter ID", false);
        return;
    }

    fetch(`${API_BASE}/booth/status/${voterId}`)
        .then(res => {
            if (!res.ok) throw new Error();
            return res.json();
        })
        .then(data => {
            if (data.has_voted) {
                setStatus("You have already voted", false);
                document.getElementById("votePanel").classList.add("hidden");
            } else if (!data.vote_allowed) {
                setStatus("Voting not allowed yet", false);
                document.getElementById("votePanel").classList.add("hidden");
            } else {
                setStatus("You may vote now");
                document.getElementById("votePanel").classList.remove("hidden");
            }
        })
        .catch(() => {
            setStatus("Voter not found", false);
            document.getElementById("votePanel").classList.add("hidden");
        });
}

function castVote() {
    const voterId = document.getElementById("voterIdInput").value.trim();

    fetch(`${API_BASE}/booth/vote/${voterId}`, {
        method: "POST"
    })
        .then(res => {
            if (!res.ok) throw new Error();
            return res.json();
        })
        .then(() => {
            setStatus("Vote recorded successfully");
            document.getElementById("votePanel").classList.add("hidden");
        })
        .catch(() => {
            setStatus("Unable to record vote", false);
        });
}
