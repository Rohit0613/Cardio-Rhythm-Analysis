document.getElementById("uploadForm").addEventListener("submit", async function (e) {
    e.preventDefault();
    const fileInput = document.getElementById("fileInput");
    const file = fileInput.files[0];

    const formData = new FormData();
    formData.append("file", file);

    const output = document.getElementById("outputText");
    output.textContent = "Analyzing...";

    try {
        const response = await fetch("http://localhost:8000/upload-audio/", {
            method: "POST",
            body: formData
        });
        const result = await response.json();
        output.textContent = `Result: ${result.prediction}`;
    } catch (error) {
        output.textContent = "Error analyzing file.";
        console.error("Upload error:", error);
    }
});
