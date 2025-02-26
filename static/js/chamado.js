document.addEventListener("DOMContentLoaded", function () {
  let statusSelect = document.getElementById("status");
  let relatorioDiv = document.getElementById("relatorio_conclusao");

  function toggleRelatorio() {
      if (statusSelect.value == "3") {
          relatorioDiv.style.display = "block";
      } else {
          relatorioDiv.style.display = "none";
      }
  }

  // Verifica o status inicial
  toggleRelatorio();

  // Adiciona evento de mudança no select de status
  statusSelect.addEventListener("change", toggleRelatorio);
});
