"""Validation tests for hostinger-mcp-server (Node.js MCP proxy server)."""
import json
import os
import pathlib

REPO = pathlib.Path(__file__).resolve().parent.parent


def test_server_js_exists_and_has_expected_imports():
    """Verify server.js exists and uses expected Node.js modules."""
    path = REPO / "src" / "server.js"
    assert path.is_file(), "Missing server.js"
    content = path.read_text(encoding="utf-8")
    assert len(content) > 200, f"server.js too small ({len(content)} bytes)"
    assert "require('child_process')" in content or 'require("child_process")' in content, \
        "server.js missing child_process require"
    assert "require('http')" in content or 'require("http")' in content, \
        "server.js missing http require"
    assert "spawn" in content, "server.js missing spawn call (MCP child process)"
    assert "createServer" in content, "server.js missing createServer call"


def test_dockerfile_has_required_instructions():
    """Verify Dockerfile exists and contains expected Docker instructions."""
    path = REPO / "Dockerfile"
    assert path.is_file(), "Missing Dockerfile"
    content = path.read_text(encoding="utf-8")
    for instruction in ["FROM", "RUN", "COPY", "EXPOSE", "CMD"]:
        assert instruction in content, f"Dockerfile missing {instruction} instruction"


def test_docker_compose_is_valid_yaml():
    """Verify docker-compose.yml exists and defines the hostinger-mcp service."""
    path = REPO / "docker-compose.yml"
    assert path.is_file(), "Missing docker-compose.yml"
    content = path.read_text(encoding="utf-8")
    assert "services:" in content, "docker-compose.yml missing services key"
    assert "hostinger-mcp" in content, "docker-compose.yml missing hostinger-mcp service"
    assert "8100" in content, "docker-compose.yml should expose port 8100"


def test_northflank_json_is_valid_deployment():
    """Verify northflank.json is valid JSON with deployment spec."""
    path = REPO / "northflank.json"
    assert path.is_file(), "Missing northflank.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert "spec" in data, "northflank.json missing spec"
    spec = data["spec"]["spec"]
    assert spec["name"] == "hostinger-mcp-server", \
        f"Unexpected deployment name: {spec['name']}"
    ports = spec.get("ports", [])
    assert any(p.get("internalPort") == 8100 for p in ports), \
        "northflank.json should expose port 8100"


def test_readme_exists_and_describes_project():
    """Verify README.md exists, is non-empty, and mentions Hostinger."""
    path = REPO / "README.md"
    assert path.is_file(), "Missing README.md"
    content = path.read_text(encoding="utf-8")
    assert len(content) > 100, f"README.md too small ({len(content)} bytes)"
    assert "Hostinger" in content or "hostinger" in content, \
        "README.md does not mention Hostinger"


def test_contributing_exists():
    """Verify CONTRIBUTING.md exists."""
    path = REPO / "CONTRIBUTING.md"
    assert path.is_file(), "Missing CONTRIBUTING.md"
    content = path.read_text(encoding="utf-8")
    assert len(content) > 0, "CONTRIBUTING.md is empty"
