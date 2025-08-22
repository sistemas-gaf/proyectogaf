function showToast(type, title, message) {
    const container = document.getElementById("toast-container");

    const toast = document.createElement("div");
    toast.classList.add("toast", type);

    let icon = "";
    if (type === "success") icon = "✔️";
    if (type === "error") icon = "❌";
    if (type === "warning") icon = "⚠️";
    if (type === "info") icon = "ℹ️";

    toast.innerHTML = `
        <div class="toast-content">
            <span class="toast-icon">${icon}</span>
            <div>
                <strong>${title}</strong><br>
                ${message}
            </div>
        </div>
        <span class="close">&times;</span>
    `;

    container.appendChild(toast);

    // Animación de entrada
    setTimeout(() => toast.classList.add("show"), 10);

    // Cerrar al hacer clic en la X
    toast.querySelector(".close").addEventListener("click", () => {
        toast.classList.remove("show");
        setTimeout(() => toast.remove(), 300);
    });

    // Auto cerrar en 4s
    setTimeout(() => {
        toast.classList.remove("show");
        setTimeout(() => toast.remove(), 300);
    }, 4000);
}
