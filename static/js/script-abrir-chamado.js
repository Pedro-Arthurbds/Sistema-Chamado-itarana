    function removeError() {
        document.getElementById("recaptcha-error").classList.add("d-none"); // Esconde o erro quando o usuário valida o reCAPTCHA
    }

    document.getElementById("conteudo").addEventListener("submit", function(event) {
        // Verifica se o reCAPTCHA foi validado
        if (grecaptcha.getResponse() === "") {
            event.preventDefault(); // Impede o envio
            document.getElementById("recaptcha-error").classList.remove("d-none"); // Exibe a mensagem de erro
            return;
        }

        event.preventDefault(); // Impede o envio imediato do formulário

        let toastElement = new bootstrap.Toast(document.getElementById("success-toast"), {
            delay: 10000 // 10 segundos
        });

        toastElement.show(); // Exibe o toast

        setTimeout(() => {
            event.target.submit();
        }, 2000);
    });