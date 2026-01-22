.PHONY: setup start stop restart logs test clean help

# Default target
help:
	@echo "BigchainDB Agricultural Platform"
	@echo ""
	@echo "Usage:"
	@echo "  make setup     - Clone all repositories"
	@echo "  make start     - Start all services"
	@echo "  make stop      - Stop all services"
	@echo "  make restart   - Restart all services"
	@echo "  make logs      - View logs"
	@echo "  make test      - Run all tests"
	@echo "  make clean     - Remove all containers and volumes"
	@echo "  make simulator - Start with simulator"
	@echo ""

setup:
	@echo "Setting up repositories..."
	@[ -d backend ] || git clone https://github.com/ZeljkoDzafic/bigchaindb-agri-backend.git backend
	@[ -d dashboard ] || git clone https://github.com/ZeljkoDzafic/agri-monitoring-dashboard.git dashboard
	@[ -d simulator ] || git clone https://github.com/ZeljkoDzafic/agri-iot-simulator.git simulator
	@echo "Setup complete!"

start: setup
	docker-compose up -d
	@echo ""
	@echo "Services started:"
	@echo "  Dashboard: http://localhost"
	@echo "  API: http://localhost:8000"
	@echo "  API Docs: http://localhost:8000/docs"

stop:
	docker-compose down

restart: stop start

logs:
	docker-compose logs -f

test: setup
	docker-compose -f docker-compose.yml -f docker-compose.test.yml up --abort-on-container-exit --exit-code-from test-api test-api
	docker-compose -f docker-compose.yml -f docker-compose.test.yml up --abort-on-container-exit --exit-code-from test-dashboard test-dashboard

simulator: setup
	docker-compose --profile simulator up -d
	@echo "Simulator started"

clean:
	docker-compose down -v --rmi local
	rm -rf backend dashboard simulator
