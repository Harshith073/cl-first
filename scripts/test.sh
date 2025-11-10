#!/bin/bash

# Smart Budgeting App - Test Runner Script
# Runs all tests with coverage reporting

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo "🧪 Running Test Suite"
echo "====================="

# Backend Tests
echo -e "\n${YELLOW}Running Backend Tests...${NC}"
cd backend

if [ -d "venv" ]; then
    source venv/bin/activate || . venv/Scripts/activate
fi

echo "Running pytest with coverage..."
pytest --cov=app --cov-report=term-missing --cov-report=html --cov-report=xml || {
    echo -e "${RED}❌ Backend tests failed${NC}"
    exit 1
}

echo -e "${GREEN}✅ Backend tests passed!${NC}"

# Frontend Tests
cd ../frontend
echo -e "\n${YELLOW}Running Frontend Tests...${NC}"

echo "Running Jest tests..."
npm run test:coverage || {
    echo -e "${RED}❌ Frontend tests failed${NC}"
    exit 1
}

echo -e "${GREEN}✅ Frontend tests passed!${NC}"

# Code Quality Checks
echo -e "\n${YELLOW}Running Code Quality Checks...${NC}"

cd ../backend
echo "Running Black (format check)..."
black --check . || echo -e "${YELLOW}⚠️  Format issues found${NC}"

echo "Running Flake8 (lint)..."
flake8 . || echo -e "${YELLOW}⚠️  Lint issues found${NC}"

echo "Running MyPy (type check)..."
mypy app/ || echo -e "${YELLOW}⚠️  Type issues found${NC}"

cd ../frontend
echo "Running ESLint..."
npm run lint || echo -e "${YELLOW}⚠️  Lint issues found${NC}"

echo "Running TypeScript check..."
npm run type-check || echo -e "${YELLOW}⚠️  Type issues found${NC}"

# Summary
cd ..
echo -e "\n${GREEN}======================================"
echo "✅ All Tests Passed!"
echo "======================================${NC}"
echo ""
echo "Coverage reports generated:"
echo "  Backend:  backend/htmlcov/index.html"
echo "  Frontend: frontend/coverage/lcov-report/index.html"
