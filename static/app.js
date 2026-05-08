document.addEventListener("DOMContentLoaded", () => {
    const deleteForm = document.querySelector("form");
    const deleteButton = deleteForm?.querySelector("button.btn.danger[type='submit']");

    if (!deleteForm || !deleteButton || !deleteButton.textContent.includes("eliminar")) {
        return;
    }

    deleteForm.addEventListener("submit", () => {
        deleteButton.disabled = true;
        deleteButton.textContent = "Eliminando...";
    });
});
