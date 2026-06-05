param(
  [Parameter(Mandatory=$true)][string]$PostgresDump,
  [Parameter(Mandatory=$false)][string]$QdrantArchive
)

Get-Content $PostgresDump | docker compose exec -T postgres psql -U dw_rag dw_rag
if ($QdrantArchive) {
  Get-Content $QdrantArchive -Raw | docker compose exec -T qdrant tar -C /qdrant -xzf -
}
Write-Host "Restore completed"

