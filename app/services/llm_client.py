import google.generativeai as genai
from app.config import settings

class LLMClient:
    def __init__(self,model:str = "gemini-2.5-flash-lite-preview-09-2025"):
        genai.configure(api_key=settings.LLM_API_KEY)
        self.model = genai.GenerativeModel(model)  # free model


    async def generate(self, prompt: str):
        response = self.model.generate_content(prompt)
        return response.text



# import json
# import httpx
# from app.services.prompt_templates import explain_code_prompt, refactor_prompt
# from ..config import settings
#
# class LLMClient:
#     def __init__(self, api_key: str = None, api_url: str = None, timeout: int = 60):
#         self.api_key = api_key or settings.LLM_API_KEY
#         self.api_url = api_url or settings.LLM_API_URL
#         self.timeout = timeout
#
#     async def generate(self, prompt: str, max_tokens: int = 1024, temperature: float = 0.0, **kwargs) -> str:
#         """
#         Sends prompt to the LLM provider.
#         Provider-specific body/headers must be adapted here for Gemini.
#         Keep this function small and focused so you can swap provider easily.
#         """
#         if not self.api_url or not self.api_key:
#             raise RuntimeError("LLM API_URL or API_KEY not configured")
#
#         headers = {
#             "Authorization": f"Bearer {self.api_key}",
#             "Content-Type": "application/json",
#         }
#         # Example body — adapt to provider (Gemini) API spec
#         body = {
#             "prompt": prompt,
#             "max_tokens": max_tokens,
#             "temperature": temperature,
#             **kwargs
#         }
#
#         #
#         async with httpx.AsyncClient(timeout=self.timeout) as client:
#             resp = await client.post(self.api_url, headers=headers, json=body)
#             resp.raise_for_status()
#             data = resp.json()
#             # Provider response parsing — adjust according to Gemini response shape.
#             # Example expects {"output": "text..."} — change as needed.
#             return data.get("output") or data.get("text") or json.dumps(data)
