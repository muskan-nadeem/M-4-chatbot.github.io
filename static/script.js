function sendMessage() {
    let userInput = document.getElementById("userInput").value;

    if (userInput.trim() === "") return;

    let chatBox = document.getElementById("chatBox");

    chatBox.innerHTML += '<div class="message user">' + userInput + '</div>';

    fetch("/get", {
        method: "POST",
        body: new URLSearchParams({msg: userInput}),
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        }
    })
    .then(response => response.text())
    .then(data => {
        chatBox.innerHTML += '<div class="message bot">' + data + '</div>';
        chatBox.scrollTop = chatBox.scrollHeight;
    });

    document.getElementById("userInput").value = "";
}

// Enter key se send karne ke liye
document.getElementById("userInput")
.addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});