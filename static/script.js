const startBtn = document.getElementById("startBtn");
const transcript = document.getElementById("transcript");

startBtn.addEventListener("click", async () => {

    const topic = document.getElementById("topic").value;
    const rounds = parseInt(document.getElementById("rounds").value);

    if (!topic || !rounds) {
        alert("Please enter topic and number of rounds.");
        return;
    }

    transcript.innerHTML = "<h3>Generating debate...</h3>";

    try {

        const response = await fetch("/debate/start", {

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

            transcript.innerHTML += `

                <div style="margin-bottom:20px;">

                    <h3>Round ${item.round}</h3>

                    <p><b>Agent:</b> ${item.agent}</p>

                    <p><b>Stance:</b> ${item.stance}</p>

                    <p>${item.message.replace(/\n/g,"<br>")}</p>

                    <small>${item.timestamp}</small>

                    <hr>

                </div>

            `;

        });

    }

    catch(error){

        transcript.innerHTML = "<h3>Error generating debate.</h3>";

        console.log(error);

    }

});