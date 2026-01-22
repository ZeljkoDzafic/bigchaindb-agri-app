#!/bin/bash
set -e

echo "=========================================="
echo "BigchainDB Agricultural Platform"
echo "=========================================="

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "Error: Docker is not running"
    exit 1
fi

# Clone or update repositories
echo "Setting up repositories..."

if [ ! -d "backend" ]; then
    git clone https://github.com/ZeljkoDzafic/bigchaindb-agri-backend.git backend
else
    echo "Backend already exists, pulling latest..."
    cd backend && git pull && cd ..
fi

if [ ! -d "dashboard" ]; then
    git clone https://github.com/ZeljkoDzafic/agri-monitoring-dashboard.git dashboard
else
    echo "Dashboard already exists, pulling latest..."
    cd dashboard && git pull && cd ..
fi

if [ ! -d "simulator" ]; then
    git clone https://github.com/ZeljkoDzafic/agri-iot-simulator.git simulator
else
    echo "Simulator already exists, pulling latest..."
    cd simulator && git pull && cd ..
fi

# Start services
echo ""
echo "Starting services..."
docker-compose up -d

echo ""
echo "=========================================="
echo "Platform started successfully!"
echo "=========================================="
echo ""
echo "Services:"
echo "  Dashboard:    http://localhost"
echo "  API:          http://localhost:8000"
echo "  API Docs:     http://localhost:8000/docs"
echo "  BigchainDB:   http://localhost:9984"
echo "  RabbitMQ:     http://localhost:15672"
echo ""
echo "To view logs:   docker-compose logs -f"
echo "To stop:        docker-compose down"
echo ""
