document.addEventListener("DOMContentLoaded", () => {
    const chatBox = document.getElementById("chat-box");
    const userInput = document.getElementById("user-input");
    const sendButton = document.getElementById("send-button");

    // Événement sur le bouton Envoyer
    sendButton.addEventListener("click", sendMessage);
    
    // Événement sur la touche Entrée
    userInput.addEventListener("keypress", (e) => {
        if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });

    function sendMessage() {
        const message = userInput.value.trim();
        if (message === "") {
            alert("Veuillez entrer un message.");
            return;
        }

        // Afficher le message utilisateur
        appendMessage(message, "user-message");
        userInput.value = "";
        sendButton.disabled = true;

        // Afficher un indicateur de chargement
        const loadingMessage = appendMessage("En train de traiter votre demande...", "bot-message");

        // Envoyer le message au backend Flask
        fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ message: message }),
        })
        .then(response => {
            if (!response.ok) {
                throw new Error(`Erreur HTTP: ${response.status}`);
            }
            return response.json();
        })
        .then(data => {
            // Supprimer le message de chargement
            loadingMessage.remove();
            
            // Afficher la réponse du bot
            appendMessage(data.response, "bot-message");
        })
        .catch(error => {
            console.error("Erreur lors de l'envoi du message:", error);
            loadingMessage.remove();
            appendMessage("Désolé, une erreur est survenue. Veuillez réessayer.", "bot-message");
        })
        .finally(() => {
            sendButton.disabled = false;
            userInput.focus();
        });
    }

    function appendMessage(message, type) {
        const messageElement = document.createElement("div");
        messageElement.classList.add("message", type);
        
        // Convertir les URLs en liens cliquables
        const urlRegex = /(https?:\/\/[^\s]+)/g;
        const htmlContent = message.replace(urlRegex, '<a href="$1" target="_blank">$1</a>');
        messageElement.innerHTML = htmlContent;
        
        chatBox.appendChild(messageElement);
        
        // Scroller automatiquement vers le bas
        setTimeout(() => {
            chatBox.scrollTop = chatBox.scrollHeight;
        }, 0);
        
        return messageElement;
    }
});
