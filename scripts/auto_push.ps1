# Executado automaticamente pelo hook do Claude Code apos alteracoes
$repo = "C:\IA\Testes\dashboard-acoes"
$gh = "C:\Users\Jairo\gh-cli\bin\gh.exe"

Set-Location $repo

$status = git status --porcelain
if (-not $status) { exit 0 }

git add -A
$timestamp = Get-Date -Format "yyyy-MM-dd HH:mm"
git commit -m "auto: atualizacao $timestamp"
git push origin master
