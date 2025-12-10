setInterval(() => {
    fetch("/current_gesture")
        .then(res => res.json())
        .then(data => {
            const gesture = data.gesture;

            if (gesture === "none") return;

            document.getElementById("result").innerHTML =
                "Detected: " + gesture.toUpperCase();

            // Auto-send gesture to backend
            fetch("/result", {
                method: "POST",
                headers: { "Content-Type": "application/x-www-form-urlencoded" },
                body: "gesture=" + gesture
            })
            .then(res => res.json())
            .then(r => {
                document.getElementById("result").innerHTML =
                    `AI chose: ${r.ai_move} — You ${r.outcome}!`;
            });
        });
}, 2000);
