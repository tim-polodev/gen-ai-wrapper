
from fastapi import APIRouter, HTTPException, Request
from app.services.ai_service import AIService
from app.utils.rate_limiter import limiter
from app.schemas.prompt import AIPrompt

router = APIRouter()
ai_service = AIService()

@router.post("/api/ai/{ai_model_name}/ask")
@limiter.limit("5/minute")
async def ask_ai(request: Request, ai_model_name: str, prompt: AIPrompt):
    try:
        response = await ai_service.ask_ai(ai_model_name, prompt.prompt, prompt.model)
        return response
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
