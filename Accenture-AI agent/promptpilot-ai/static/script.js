async function improvePrompt() {

    const text = document.getElementById("inputText").value;
    const tone = document.getElementById("tone").value;

    const loading = document.getElementById("loading");
    const output = document.getElementById("output");

    loading.style.display = "block";
    output.innerHTML = "";

    const response = await fetch("/improve", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            text: text,
            tone: tone
        })
    });

    const data = await response.json();

    loading.style.display = "none";

    output.innerHTML = data.result;
}