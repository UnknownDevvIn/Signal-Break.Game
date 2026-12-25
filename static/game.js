const input = document.getElementById("cmd-input");
const output = document.getElementById("output");

function printLine(text, colorClass = "white") {
    const p = document.createElement("p");
    p.className = colorClass;
    p.textContent = text;
    output.appendChild(p);
}

async function sendCommand(inputText) {
    const response = await fetch("/command", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ command: inputText })
    });

    const data = await response.json();
    printLine(data.reply, "cyan");
}

input.addEventListener("keydown", function(e) {
    if (e.key === "Enter") {
        const cmd = input.value.trim().toLowerCase();
        if (cmd === "") return;
        printLine("~>" + cmd, "white");

        if (cmd === "clear") {
            output.innerHTML = "";
        } else {
            sendCommand(cmd);
        }

        input.value = "";
    }
});