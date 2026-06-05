from arq import cron
from arq.connections import RedisSettings

from app.core.config import settings


async def refresh_due_sources(ctx) -> None:
    return None


class WorkerSettings:
    redis_settings = RedisSettings.from_dsn(settings.redis_url)
    functions = [refresh_due_sources]
    cron_jobs = [cron(refresh_due_sources, minute=0)]

