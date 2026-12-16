"""The local API must refuse requests whose Host is not loopback (DNS rebinding)."""

from __future__ import annotations

from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from aibridge.api.app import create_api_app
from aibridge.config import Settings


@pytest.fixture
def app(tmp_path: Path) -> FastAPI:
    return create_api_app(Settings.for_database(tmp_path / "data" / "aibridge.db"))


@pytest.mark.parametrize("host", ["127.0.0.1", "localhost"])
def test_loopback_hosts_are_served(app: FastAPI, host: str) -> None:
    with TestClient(app, base_url=f"http://{host}") as client:
        assert client.get("/v1/health").status_code == 200


@pytest.mark.parametrize("host", ["attacker.example", "127.0.0.1.attacker.example"])
def test_rebound_hosts_are_refused(app: FastAPI, host: str) -> None:
    with TestClient(app, base_url=f"http://{host}") as client:
        assert client.get("/v1/health").status_code == 400
        assert client.post("/v1/memory", json={}).status_code == 400
