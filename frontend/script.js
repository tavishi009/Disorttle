let player = [];
let total = 0;
let firstClick = null;
let currentLevel = 1;

async function loadLevel(levelNum) {
    const response = await fetch(`/generate_level/${levelNum}`, {
        credentials: "include"
    });
    const data = await response.json();
    player = data.player;
    total = player.length;
    document.getElementById("levelLabel").textContent = `Level ${levelNum}`;
    document.getElementById("nextBtn").style.display = "none";
    document.getElementById("message").textContent = "";
    renderBottles();
}

function renderBottles() {
    const container = document.getElementById("bottles");
    container.innerHTML = "";

    player.forEach((color, index) => {
        const bottle = document.createElement("div");
        bottle.classList.add("bottle");
        bottle.style.setProperty("--bottle-color", color);
        bottle.dataset.index = index;

        bottle.addEventListener("click", () => handleBottleClick(index));

        container.appendChild(bottle);
    });
}

function handleBottleClick(index) {
    if (firstClick === null) {
        firstClick = index;
    } else {
        [player[firstClick], player[index]] = [player[index], player[firstClick]];
        firstClick = null;
        renderBottles();
    }
}

document.getElementById("checkBtn").addEventListener("click", async () => {
    const response = await fetch("/check", {
        method: "POST",
        credentials: "include",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ player: player })
    });

    const data = await response.json();
    const messageEl = document.getElementById("message");

    messageEl.textContent = `${data.count} out of ${data.total} correct!`;

    if (data.won) {
        messageEl.textContent += " Level complete!";
        document.getElementById("nextBtn").style.display = "inline-block";
    }
});

document.getElementById("nextBtn").addEventListener("click", () => {
    currentLevel += 1;
    loadLevel(currentLevel);
});

loadLevel(currentLevel);