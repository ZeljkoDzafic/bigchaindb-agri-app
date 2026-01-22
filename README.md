# BigchainDB Agricultural Platform

Complete Docker orchestration for the BigchainDB precision agriculture system, combining all components into a fully testable platform.

## Components

| Component | Repository | Description |
|-----------|------------|-------------|
| Backend API | [bigchaindb-agri-backend](https://github.com/ZeljkoDzafic/bigchaindb-agri-backend) | FastAPI REST middleware |
| Dashboard | [agri-monitoring-dashboard](https://github.com/ZeljkoDzafic/agri-monitoring-dashboard) | Vue.js visualization |
| Simulator | [agri-iot-simulator](https://github.com/ZeljkoDzafic/agri-iot-simulator) | Python sensor simulator |

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Docker Network                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────────────┐ │
│  │  Dashboard  │───▶│   API       │───▶│   BigchainDB        │ │
│  │  (Vue.js)   │    │  (FastAPI)  │    │   + Tendermint      │ │
│  │  Port: 80   │    │  Port: 8000 │    │   Port: 9984/9985   │ │
│  └─────────────┘    └─────────────┘    └─────────────────────┘ │
│                            │                     │              │
│                            ▼                     ▼              │
│                     ┌─────────────┐       ┌─────────────┐      │
│                     │  RabbitMQ   │       │   MongoDB   │      │
│                     │  Port: 5672 │       │  Port: 27017│      │
│                     └─────────────┘       └─────────────┘      │
│                            ▲                                    │
│                            │                                    │
│  ┌─────────────────────────┘                                   │
│  │  Simulator (optional)                                       │
│  │  Generates mock sensor data                                 │
│  └─────────────────────────────────────────────────────────────┤
└─────────────────────────────────────────────────────────────────┘
```

## Quick Start

### Prerequisites

- Docker 20.10+
- Docker Compose 2.0+
- Git
- Make (optional)

### Using Make

```bash
# Setup and start
make start

# View logs
make logs

# Run tests
make test

# Stop
make stop

# Clean everything
make clean
```

### Using Scripts

```bash
# Make scripts executable
chmod +x scripts/*.sh

# Start platform
./scripts/start.sh

# Run tests
./scripts/test.sh

# Stop platform
./scripts/stop.sh
```

### Manual Docker Compose

```bash
# Clone repositories
git clone https://github.com/ZeljkoDzafic/bigchaindb-agri-backend.git backend
git clone https://github.com/ZeljkoDzafic/agri-monitoring-dashboard.git dashboard
git clone https://github.com/ZeljkoDzafic/agri-iot-simulator.git simulator

# Start services
docker-compose up -d

# With simulator
docker-compose --profile simulator up -d
```

## Services

Once running, access the following:

| Service | URL | Description |
|---------|-----|-------------|
| Dashboard | http://localhost | Main user interface |
| API | http://localhost:8000 | REST API |
| API Docs | http://localhost:8000/docs | Swagger documentation |
| BigchainDB | http://localhost:9984 | Blockchain API |
| RabbitMQ | http://localhost:15672 | Message queue management |

## Testing

### Run All Tests

```bash
make test
```

### Run Specific Tests

```bash
# API tests only
docker-compose -f docker-compose.yml -f docker-compose.test.yml run --rm test-api

# Dashboard tests only
docker-compose -f docker-compose.yml -f docker-compose.test.yml run --rm test-dashboard

# Integration tests
python tests/test_integration.py
```

## Configuration

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `API_PORT` | 8000 | API service port |
| `DASHBOARD_PORT` | 80 | Dashboard port |
| `BIGCHAINDB_PORT` | 9984 | BigchainDB API port |
| `JWT_SECRET_KEY` | (dev default) | JWT signing key |

### Production Deployment

For production, create a `.env` file:

```env
JWT_SECRET_KEY=your-secure-secret-key
APP_ENV=production
DEBUG=false
```

And use:

```bash
docker-compose --env-file .env up -d
```

## Development

### Adding a New Component

1. Add the service to `docker-compose.yml`
2. Add test configuration to `docker-compose.test.yml`
3. Update this README

### Rebuilding After Changes

```bash
docker-compose build --no-cache
docker-compose up -d
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Services won't start | Check Docker is running: `docker info` |
| BigchainDB connection error | Wait for Tendermint to initialize (can take 30-60s) |
| API not responding | Check logs: `docker-compose logs api` |
| Port conflicts | Stop other services or change ports in docker-compose.yml |

## License

MIT License

## Citation

```bibtex
@article{dzafic2026bigchaindb,
  title={BigchainDB for Precision Agriculture Data Sharing: A Feasibility Study},
  author={D\v{z}afi\'c, \v{Z}eljko and Milosavljevi\'c, Branko and \v{C}u\v{c}ak, Mladen and Pavlovi\'c, Slobodanka},
  journal={Future Internet},
  year={2026},
  publisher={MDPI}
}
```
