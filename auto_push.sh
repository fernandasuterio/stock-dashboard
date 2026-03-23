#!/bin/bash
# Script de auto-push para GitHub
# Executado automaticamente após cada sessão do Claude Code

REPO_DIR="/c/Users/fsuterio/Documents/Claude_Teste"
cd "$REPO_DIR" || exit 1

# Verifica se há remote configurado
if ! git remote get-url origin &>/dev/null; then
  echo "[auto-push] Remote 'origin' não configurado. Configure com:"
  echo "  git remote add origin https://fernandasuterio:TOKEN@github.com/fernandasuterio/stock-dashboard.git"
  exit 0
fi

# Verifica se há mudanças
if git diff --quiet && git diff --cached --quiet && [ -z "$(git status --porcelain)" ]; then
  echo "[auto-push] Nenhuma alteração para commitar."
  exit 0
fi

# Commit e push automático
TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")
git add -A
git commit -m "Auto-update: $TIMESTAMP"
git push origin master 2>&1 || git push origin main 2>&1

echo "[auto-push] Alterações enviadas para o GitHub em $TIMESTAMP"
