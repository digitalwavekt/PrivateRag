def make_decision(prompt: str, domain: str) -> dict:
    risk = "medium"
    if any(word in prompt.lower() for word in ["payment", "auth", "security", "production", "scale"]):
        risk = "high"
    return {
        "best_option": "Use a modular FastAPI RAG service with PostgreSQL, Qdrant, Redis, object storage, and private vLLM endpoint.",
        "why": "This keeps app data, vectors, jobs, files, and model serving independently scalable while remaining EC2-friendly for the MVP.",
        "alternatives": [
            "Single Node.js service for smaller teams, lower complexity, weaker AI pipeline ergonomics.",
            "Managed vector/search services for less ops work, higher recurring cost and less private control.",
        ],
        "cost_impact": "Medium on g6e.4xlarge; reduce cost by stopping GPU outside working hours or using smaller coder models.",
        "security_impact": "Strong isolation if JWT, API-key hashing, RBAC, CORS allowlist, HTTPS, audit logs, and source trust scoring stay enforced.",
        "scalability_impact": "Good horizontal path: split workers, Qdrant, Postgres, Redis, and vLLM onto separate nodes or Kubernetes.",
        "implementation_steps": [
            "Ship Docker Compose MVP",
            "Harden auth and backups",
            "Add repo ingestion and VS Code API keys",
            "Move GPU serving to dedicated host when load grows",
        ],
        "risk_level": risk,
        "confidence": 0.78,
        "domain": domain,
    }

