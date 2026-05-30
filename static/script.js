const startBtn = document.getElementById("startBtn");
const transcript = document.getElementById("transcript");

startBtn.addEventListener("click", async () => {

    const topic = document.getElementById("topic").value;
    const rounds = parseInt(document.getElementById("rounds").value);

    transcript.innerHTML = "Starting debate...\n\n";

    

        try {

            const response = await fetch("/debate", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    topic: topic,
                    rounds: rounds
                })
            });

            const data = await response.json();
            transcript.innerHTML = "";

            data.transcript.forEach(item => {
                const formatted = item.argument.replace(/\n/g, "<br>");
                transcript.innerHTML += `
                    <h3>Round ${item.round} (${item.stance.toUpperCase()})</h3>
                    <p>${formatted}</p>
                    <hr>
                `;

            });

        } catch (error) {

            transcript.innerHTML += "Error generating debate.\n\n";
        }
    
});