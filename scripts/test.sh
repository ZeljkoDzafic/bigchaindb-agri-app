#!/bin/bash
set -e

echo "=========================================="
echo "Running Platform Tests"
echo "=========================================="

# Ensure repositories are set up
./scripts/start.sh > /dev/null 2>&1 || true

echo ""
echo "Running API tests..."
docker-compose -f docker-compose.yml -f docker-compose.test.yml run --rm test-api

echo ""
echo "Running Dashboard tests..."
docker-compose -f docker-compose.yml -f docker-compose.test.yml run --rm test-dashboard

echo ""
echo "Running Simulator tests..."
docker-compose -f docker-compose.yml -f docker-compose.test.yml run --rm test-simulator

echo ""
echo "=========================================="
echo "All tests completed!"
echo "=========================================="
