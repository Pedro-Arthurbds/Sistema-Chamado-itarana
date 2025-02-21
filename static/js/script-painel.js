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

document.getElementById("btnFiltrar").addEventListener("click", function () {
    const dataInicio = document.getElementById("dataInicio").value || null;
    const dataFim = document.getElementById("dataFim").value || null;

    const filtros = {
        data_inicio: dataInicio,
        data_fim: dataFim,
        setor: document.getElementById("filtroSetor").value || null,
        tipo_data: document.getElementById("tipoData").value || 'abertura'
    };

    console.log("Enviando filtros:", filtros); // Verifique se os dados estão corretos

    fetch('/chamados/filtrar', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(filtros)
    })
    .then(response => response.json())
    .then(data => {
        console.log("Resposta do servidor:", data);
        atualizarTabelaChamados(data);
    })
    .catch(error => console.error('Erro ao buscar chamados:', error));
});


//NAO MEXE NESSA MERDA SENÂO O FILTRO PARA DE FUNCIONAR
$(document).ready(function() {
    $("#btnFiltrar").click(function() {
        let dataInicio = $("#dataInicio").val();
        let dataFim = $("#dataFim").val();
        let setor = $("#filtroSetor").val();
        let tipoData = $("#tipoData").val();

        $.ajax({
            url: "/painel/adm/filtrar",
            type: "POST",
            contentType: "application/json",
            data: JSON.stringify({
                data_inicio: dataInicio,
                data_fim: dataFim,
                setor: setor,
                tipo_data: tipoData
            }),
            success: function(response) {
                atualizarTabela(response);
            },
            error: function(error) {
                console.log("Erro ao filtrar chamados:", error);
            }
        });
    });

    function atualizarTabela(chamados) {
        let tbody = $("#tabelaChamados");
        tbody.empty();  // Limpa a tabela antes de inserir novos dados

        chamados.forEach(chamado => {
            let statusBadge = "";
            if (chamado.status == 1) {
                statusBadge = '<span class="badge bg-warning">Pendente</span>';
            } else if (chamado.status == 2) {
                statusBadge = '<span class="badge bg-primary">Em Andamento</span>';
            } else if (chamado.status == 3) {
                statusBadge = '<span class="badge bg-success">Concluído</span>';
            } else {
                statusBadge = '<span class="badge bg-secondary">Desconhecido</span>';
            }

            let dataConclusao = chamado.data_conclusao ? chamado.data_conclusao : 'Em aberto';

            let row = `
                <tr class="chamado-row" data-status="${chamado.status}" ondblclick="window.location.href='/chamado/${chamado.id}'">
                    <td>${chamado.id}</td>
                    <td>${chamado.nome}</td>
                    <td>${statusBadge}</td>
                    <td>${chamado.setor}</td>
                    <td>${chamado.descricao}</td>
                    <td>${chamado.data_criacao}</td>
                    <td>${dataConclusao}</td>
                </tr>
            `;
            tbody.append(row);
        });
    }
});
