import httpx

from app.core.config import get_settings


class ChatbotService:
    def __init__(self) -> None:
        self.settings = get_settings()

    async def answer(self, message: str) -> str:
        question = message.lower()

        if "livré" in question or "livraison" in question:
            return "Les statuts sont: Créé, Collecté, En stock, En transit et Livré. Vous pouvez suivre votre colis avec son identifiant."
        if "statut" in question:
            return "Le statut indique l'étape du colis: Créé, Collecté, En stock, En transit ou Livré."
        if "réception" in question or "recevoir" in question:
            return "Préparez une pièce d'identité si elle est demandée et vérifiez l'adresse de livraison au statut En transit."

        if not self.settings.chatbot_api_url:
            return "Je peux vous aider sur les statuts, le suivi, la réception et les démarches de livraison."

        headers = {}
        if self.settings.chatbot_api_key:
            headers["Authorization"] = f"Bearer {self.settings.chatbot_api_key}"

        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.post(
                    self.settings.chatbot_api_url,
                    headers=headers,
                    json={"message": message},
                )
                response.raise_for_status()
                data = response.json()
                return str(data.get("answer") or data.get("response") or "Le chatbot n'a pas fourni de réponse.")
        except (httpx.HTTPError, ValueError):
            return "Le service de chatbot est momentanément indisponible."
