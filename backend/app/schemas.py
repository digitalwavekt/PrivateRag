from pydantic import BaseModel, EmailStr, Field


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    id: str
    email: EmailStr
    role: str
    workspace_id: str


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatMessage]
    mode: str = "chat"
    workspace_id: str | None = None
    use_live_data: bool = False
    stream: bool = False
    model: str | None = None


class ChatResponse(BaseModel):
    answer: str
    citations: list[dict] = []
    confidence: float = Field(ge=0, le=1, default=0.72)
    next_action: str | None = None


class UrlIngestRequest(BaseModel):
    url: str
    ttl_policy: str = "website"
    trust_score: float = 0.7


class DecisionRequest(BaseModel):
    prompt: str
    domain: str = "architecture"


class ApiKeyCreateRequest(BaseModel):
    name: str

