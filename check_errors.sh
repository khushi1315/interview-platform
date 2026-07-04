#!/bin/bash
echo "🔍 =========================================="
echo "🔍 PRE-BUILD ERROR CHECKER"
echo "🔍 =========================================="
echo ""

ERRORS=0

# ============================================
# 1. Check Python files for syntax errors (skip __pycache__)
# ============================================
echo "📋 Checking Python syntax..."
cd backend
for file in $(find . -name "*.py" -not -path "*/__pycache__/*" -not -path "./venv/*" -not -path "./.venv/*"); do
    python3 -m py_compile "$file" 2>/dev/null
    if [ $? -ne 0 ]; then
        echo "❌ Syntax error in: $file"
        python3 -m py_compile "$file" 2>&1 | head -3
        ERRORS=$((ERRORS+1))
    fi
done
echo "✅ Syntax check complete"
echo ""

# ============================================
# 2. Check all imports
# ============================================
echo "📋 Checking imports..."
python3 -c "
import sys
sys.path.insert(0, '.')
try:
    from app.core.config import settings
    print('✅ config.py imports OK')
except Exception as e:
    print(f'❌ config.py: {e}')
    exit(1)
try:
    from app.core.database import Base, engine
    print('✅ database.py imports OK')
except Exception as e:
    print(f'❌ database.py: {e}')
    exit(1)
try:
    from app.models.user import User
    from app.models.resume import Resume
    from app.models.interview import Interview
    from app.models.answer import Answer
    from app.models.feedback import Feedback
    print('✅ All models import OK')
except Exception as e:
    print(f'❌ Models: {e}')
    exit(1)
try:
    from app.api.routes import auth, resume, interview, analysis, feedback
    print('✅ All routes import OK')
except Exception as e:
    print(f'❌ Routes: {e}')
    exit(1)
" 2>&1
if [ $? -ne 0 ]; then
    ERRORS=$((ERRORS+1))
fi
cd ..
echo ""

# ============================================
# 3. Check requirements.txt
# ============================================
echo "📋 Checking requirements.txt..."
cd backend
MISSING=0
for pkg in fastapi uvicorn sqlalchemy asyncpg pydantic pydantic-settings email-validator; do
    if ! grep -q "^$pkg" requirements.txt && ! grep -q "$pkg==" requirements.txt; then
        echo "⚠️ Missing: $pkg"
        MISSING=$((MISSING+1))
    fi
done
if [ $MISSING -eq 0 ]; then
    echo "✅ All critical packages found"
else
    echo "❌ $MISSING packages missing"
    ERRORS=$((ERRORS+1))
fi
cd ..
echo ""

# ============================================
# 4. Check .env file
# ============================================
echo "📋 Checking .env file..."
if [ ! -f .env ]; then
    echo "❌ .env file missing!"
    ERRORS=$((ERRORS+1))
else
    if grep -q "postgresql+asyncpg" .env; then
        echo "✅ DATABASE_URL has +asyncpg"
    else
        echo "❌ DATABASE_URL missing +asyncpg"
        ERRORS=$((ERRORS+1))
    fi
    if grep -q "SUPABASE_URL" .env; then
        echo "✅ SUPABASE_URL found"
    else
        echo "❌ SUPABASE_URL missing"
        ERRORS=$((ERRORS+1))
    fi
fi
echo ""

# ============================================
# 5. Check for duplicate relationship imports
# ============================================
echo "📋 Checking model files..."
for file in backend/app/models/*.py; do
    if grep -q "relationship" "$file" && ! grep -q "from sqlalchemy.orm import relationship" "$file"; then
        echo "❌ $file: relationship used but not imported"
        ERRORS=$((ERRORS+1))
    fi
done
echo "✅ Model checks complete"
echo ""

# ============================================
# Summary
# ============================================
echo "🔍 =========================================="
if [ $ERRORS -eq 0 ]; then
    echo "✅ NO ERRORS FOUND! Safe to build!"
    echo "🔍 =========================================="
    exit 0
else
    echo "❌ FOUND $ERRORS ERROR(S)!"
    echo "🔍 =========================================="
    echo "📝 Fix the errors above, then run:"
    echo "   docker compose build backend"
    exit 1
fi
