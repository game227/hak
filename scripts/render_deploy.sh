#!/usr/bin/env bash
# Render API orqali deploy (RENDER_API_KEY kerak)
# API key: https://dashboard.render.com/u/settings#api-keys

set -euo pipefail

if [[ -z "${RENDER_API_KEY:-}" ]]; then
  echo "XATO: RENDER_API_KEY topilmadi."
  echo "Render Dashboard → Account Settings → API Keys dan oling."
  echo "Keyin: export RENDER_API_KEY='rnd_...' && ./scripts/render_deploy.sh"
  exit 1
fi

SERVICE_NAME="${RENDER_SERVICE_NAME:-hak}"
REPO="https://github.com/game227/hak"

echo "==> Render servislari qidirilmoqda..."
SERVICES=$(curl -s -H "Authorization: Bearer $RENDER_API_KEY" \
  "https://api.render.com/v1/services?limit=50")

SERVICE_ID=$(echo "$SERVICES" | python3 -c "
import sys, json
data = json.load(sys.stdin)
for item in data:
    s = item.get('service', item)
    if s.get('name') == '$SERVICE_NAME':
        print(s['id'])
        break
" 2>/dev/null || true)

if [[ -z "$SERVICE_ID" ]]; then
  echo "==> '$SERVICE_NAME' topilmadi. Yangi Web Service yaratilmoqda..."
  RESULT=$(curl -s -X POST "https://api.render.com/v1/services" \
    -H "Authorization: Bearer $RENDER_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{
      \"type\": \"web_service\",
      \"name\": \"$SERVICE_NAME\",
      \"runtime\": \"python\",
      \"plan\": \"free\",
      \"repo\": \"$REPO\",
      \"branch\": \"main\",
      \"buildCommand\": \"./build.sh\",
      \"startCommand\": \"gunicorn config.wsgi:application\",
      \"envVars\": [
        {\"key\": \"PYTHON_VERSION\", \"value\": \"3.12.0\"},
        {\"key\": \"DEBUG\", \"value\": \"False\"},
        {\"key\": \"WEB_CONCURRENCY\", \"value\": \"2\"}
      ],
      \"autoDeploy\": \"yes\"
    }")
  SERVICE_ID=$(echo "$RESULT" | python3 -c "import sys,json; print(json.load(sys.stdin).get('id',''))" 2>/dev/null || true)
  if [[ -z "$SERVICE_ID" ]]; then
    echo "XATO: Service yaratib bo'lmadi:"
    echo "$RESULT"
    exit 1
  fi
  echo "==> Service yaratildi: $SERVICE_ID"
else
  echo "==> Mavjud service topildi: $SERVICE_ID"
fi

echo "==> Deploy boshlanmoqda..."
DEPLOY=$(curl -s -X POST "https://api.render.com/v1/services/$SERVICE_ID/deploys" \
  -H "Authorization: Bearer $RENDER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"clearCache": false}')

DEPLOY_ID=$(echo "$DEPLOY" | python3 -c "import sys,json; print(json.load(sys.stdin).get('id',''))" 2>/dev/null || true)

if [[ -n "$DEPLOY_ID" ]]; then
  echo "==> Deploy ID: $DEPLOY_ID"
  echo "==> Holatni kuzatish: https://dashboard.render.com"
  echo "==> Sayt: https://${SERVICE_NAME}.onrender.com"
else
  echo "Deploy javobi:"
  echo "$DEPLOY"
fi
