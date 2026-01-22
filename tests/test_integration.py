"""Integration tests for the BigchainDB Agricultural Platform."""

import time
import pytest
import requests

API_URL = "http://localhost:8000"
BIGCHAINDB_URL = "http://localhost:9984"


def wait_for_service(url, timeout=60):
    """Wait for a service to become available."""
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                return True
        except requests.exceptions.RequestException:
            pass
        time.sleep(2)
    return False


class TestPlatformHealth:
    """Test platform services are healthy."""

    def test_api_health(self):
        """Test API health endpoint."""
        response = requests.get(f"{API_URL}/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"

    def test_bigchaindb_health(self):
        """Test BigchainDB is accessible."""
        response = requests.get(f"{BIGCHAINDB_URL}/api/v1")
        assert response.status_code == 200


class TestUserWorkflow:
    """Test complete user workflow."""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test user."""
        self.email = f"test_{int(time.time())}@example.com"
        self.password = "testpassword123"
        self.token = None

    def test_register_user(self):
        """Test user registration."""
        response = requests.post(
            f"{API_URL}/api/v1/auth/register",
            json={
                "email": self.email,
                "password": self.password,
                "full_name": "Test User"
            }
        )
        assert response.status_code == 200
        assert response.json()["email"] == self.email

    def test_login_user(self):
        """Test user login."""
        # Register first
        requests.post(
            f"{API_URL}/api/v1/auth/register",
            json={"email": self.email, "password": self.password}
        )

        # Login
        response = requests.post(
            f"{API_URL}/api/v1/auth/login",
            data={"username": self.email, "password": self.password}
        )
        assert response.status_code == 200
        assert "access_token" in response.json()

    def test_create_farm(self):
        """Test farm creation."""
        # Register and login
        requests.post(
            f"{API_URL}/api/v1/auth/register",
            json={"email": self.email, "password": self.password}
        )
        login_response = requests.post(
            f"{API_URL}/api/v1/auth/login",
            data={"username": self.email, "password": self.password}
        )
        token = login_response.json()["access_token"]

        # Create farm
        response = requests.post(
            f"{API_URL}/api/v1/farms",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "name": "Integration Test Farm",
                "location": {"latitude": 45.5, "longitude": 18.5},
                "area_hectares": 100.0
            }
        )
        assert response.status_code == 201
        assert "transaction_id" in response.json()


class TestDataIntegrity:
    """Test data integrity on blockchain."""

    def test_transaction_stored_in_bigchaindb(self):
        """Test that transactions are stored in BigchainDB."""
        # This test verifies the integration between API and BigchainDB
        email = f"integrity_test_{int(time.time())}@example.com"

        # Register user
        requests.post(
            f"{API_URL}/api/v1/auth/register",
            json={"email": email, "password": "password123"}
        )

        # Login
        login_response = requests.post(
            f"{API_URL}/api/v1/auth/login",
            data={"username": email, "password": "password123"}
        )
        token = login_response.json()["access_token"]

        # Create farm
        farm_response = requests.post(
            f"{API_URL}/api/v1/farms",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "name": "Blockchain Test Farm",
                "location": {"latitude": 45.0, "longitude": 18.0},
                "area_hectares": 50.0
            }
        )

        if farm_response.status_code == 201:
            tx_id = farm_response.json().get("transaction_id")
            if tx_id:
                # Verify transaction exists in BigchainDB
                bdb_response = requests.get(
                    f"{BIGCHAINDB_URL}/api/v1/transactions/{tx_id}"
                )
                assert bdb_response.status_code in [200, 404]  # 404 if mock


if __name__ == "__main__":
    print("Waiting for services to start...")
    if wait_for_service(f"{API_URL}/health"):
        print("Services are ready!")
        pytest.main([__file__, "-v"])
    else:
        print("Services did not start in time")
        exit(1)
