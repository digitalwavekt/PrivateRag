param(
  [string]$OutDir = ".\backups"
)

New-Item -ItemType Directory -Force $OutDir | Out-Null
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
docker compose exec -T postgres pg_dump -U dw_rag dw_rag | Set-Content -Path "$OutDir\postgres-$stamp.sql"
docker compose exec -T qdrant tar -C /qdrant -czf - storage > "$OutDir\qdrant-$stamp.tgz"
Write-Host "Backup written to $OutDir"

