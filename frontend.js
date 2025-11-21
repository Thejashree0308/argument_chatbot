const input = document.getElementById("argument-input");
const btn = document.getElementById("analyze-btn");
const statusEl = document.getElementById("status");
const scoreEl = document.getElementById("score");
const explanationEl = document.getElementById("explanation");
const weaknessesEl = document.getElementById("weaknesses");
const fallaciesEl = document.getElementById("fallacies");
const improvedEl = document.getElementById("improved");

async function analyze() {
    const argument = input.value.trim();
    if (!argument) {
        statusEl.textContent = "Please enter an argument first.";
        return;
    }

    statusEl.textContent = "Analyzing...";
    btn.disabled = true;

    try {
        const res = await fetch("http://localhost:5000/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ argument })
        });

        if (!res.ok) {
            throw new Error("Server error");
        }

        const data = await res.json();
        renderResult(data);
        statusEl.textContent = "Analysis complete.";
    } catch (e) {
        statusEl.textContent = "Could not reach the analyzer backend.";
    } finally {
        btn.disabled = false;
    }
}

function renderResult(data) {
    scoreEl.textContent = data.strength_score ?? "–";
    explanationEl.textContent = data.explanation || "";

    weaknessesEl.innerHTML = "";
    (data.weaknesses || []).forEach(w => {
        const li = document.createElement("li");
        li.textContent = w;
        weaknessesEl.appendChild(li);
    });

    fallaciesEl.innerHTML = "";
    (data.fallacies || []).forEach(f => {
        const li = document.createElement("li");
        li.textContent = f;
        fallaciesEl.appendChild(li);
    });

    improvedEl.textContent = data.improved_argument || "";
}

btn.addEventListener("click", analyze);

input.addEventListener("keydown", (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key === "Enter") {
        analyze();
    }
});
