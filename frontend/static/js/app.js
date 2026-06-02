async function sendMessage() {

    const input = document.getElementById("question");
    const chatBox = document.getElementById("chat-box");

    const question = input.value;
    if (!question) return;

    append("user", question);
    input.value = "";

    const res = await fetch("/main/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({question})
    });

    const data = await res.json();

    append("bot", data.answer);
}

function append(role, text) {

    const box = document.getElementById("chat-box");

    const div = document.createElement("div");
    div.classList.add("message", role);
    div.innerText = text;

    box.appendChild(div);
    box.scrollTop = box.scrollHeight;
}