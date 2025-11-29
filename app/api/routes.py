from fastapi import APIRouter, HTTPException, Depends
from ..services.llm_client import LLMClient
from ..services.prompt_templates import explain_code_prompt, refactor_prompt
from .schemas import CodeRequest, RefactorRequest

router = APIRouter()

# instantiate client — for prod, use dependency injection and lifecycle events
llm = LLMClient()

@router.post("/explain")
async def explain(req: CodeRequest):
    prompt = explain_code_prompt(req.code, req.language)
    try:
        out = await llm.generate(prompt)
        return {"explanation": out}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/refactor")
async def refactor(req: RefactorRequest):
    prompt = refactor_prompt(req.code, req.goal)
    try:
        out = await llm.generate(prompt)
        return {"refactored_code": out}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
