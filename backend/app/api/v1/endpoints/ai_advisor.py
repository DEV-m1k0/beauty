"""AI-стилист: подбирает услуги салона по свободному запросу клиента."""

from __future__ import annotations

import logging

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app import ai
from app.db.session import get_session
from app.repositories.master_repo import MasterRepository
from app.repositories.service_repo import ServiceRepository

logger = logging.getLogger(__name__)

router = APIRouter()

AI_FALLBACK_MESSAGE = (
    "🤖 AI-стилист сейчас прогревается — модель qwen2.5:3b загружается в память "
    "при первом запросе (это может занять до минуты). Попробуйте ещё раз через 30–60 секунд."
)


class AiAdvisorRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)


class AiAdvisorResponse(BaseModel):
    answer: str
    model: str


@router.post("/advisor", response_model=AiAdvisorResponse)
async def ai_advisor(
    payload: AiAdvisorRequest,
    session: AsyncSession = Depends(get_session),
) -> AiAdvisorResponse:
    services = await ServiceRepository(session).get_all()
    masters = await MasterRepository(session).get_all()

    service_lines: list[str] = []
    for s in services[:30]:
        if not getattr(s, "is_active", True):
            continue
        cat = s.category.name if getattr(s, "category", None) else "—"
        service_lines.append(
            f"- {s.name} (категория: {cat}, {s.duration_minutes} мин, {float(s.price):.0f} ₽)"
        )
    services_block = "\n".join(service_lines) if service_lines else "(услуг нет)"

    master_lines: list[str] = []
    for m in masters[:20]:
        spec = getattr(m, "specialization", None) or "—"
        exp = getattr(m, "experience_years", None)
        exp_part = f", опыт {exp} лет" if exp else ""
        full_name = (
            f"{m.user.first_name or ''} {m.user.last_name or ''}".strip()
            if getattr(m, "user", None)
            else f"мастер #{m.id}"
        )
        master_lines.append(f"- {full_name} ({spec}{exp_part})")
    masters_block = "\n".join(master_lines) if master_lines else "(мастеров нет)"

    system = (
        "Ты — приветливый AI-стилист салона красоты «Личный стилист». "
        "Помогай клиенту подобрать подходящую услугу и мастера ТОЛЬКО из списков ниже. "
        "Не выдумывай услуги или мастеров, которых нет. "
        "Отвечай на русском, лаконично, по делу. "
        "Если запрос вне темы салона — мягко скажи об этом."
    )
    user = (
        f"Запрос клиента: {payload.question}\n\n"
        f"Доступные услуги салона:\n{services_block}\n\n"
        f"Мастера салона:\n{masters_block}\n\n"
        "Сформируй ответ: что предложить и почему, плюс — кто из мастеров подойдёт."
    )

    try:
        answer = await ai.chat(
            [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            max_tokens=600,
            temperature=0.6,
        )
    except Exception as exc:  # noqa: BLE001
        logger.warning("AI advisor failed: %s", exc)
        return AiAdvisorResponse(answer=AI_FALLBACK_MESSAGE, model=ai.AI_MODEL)

    return AiAdvisorResponse(answer=answer, model=ai.AI_MODEL)
