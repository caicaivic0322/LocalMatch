#!/usr/bin/env bash
set -euo pipefail
ALEMBIC=alembic
PROJECT_ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$PROJECT_ROOT"
$ALEMBIC downgrade -1
