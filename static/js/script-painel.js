document.addEventListener("DOMContentLoaded", function () {
    const filtros = document.querySelectorAll(".status-filter");

    filtros.forEach(filtro => {
        const savedValue = localStorage.getItem(filtro.id);
        if (savedValue !== null) {
            filtro.checked = savedValue === "true"; 
        }
    });

    atualizarTabela(); 
    
    filtros.forEach(filtro => {
        filtro.addEventListener("change", function () {
            localStorage.setItem(filtro.id, filtro.checked);
            atualizarTabela();
        });
    });

    function atualizarTabela() {
        let statusSelecionados = Array.from(filtros)
            .filter(filtro => filtro.checked)
            .map(filtro => filtro.value);

        document.querySelectorAll(".chamado-row").forEach(row => {
            if (statusSelecionados.includes(row.dataset.status)) {
                row.style.display = "";
            } else {
                row.style.display = "none";
            }
        });
    }
});

