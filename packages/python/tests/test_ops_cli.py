"""The commands that mirror foro's MCP tools: right request, right workspace."""

import pytest
from typer.testing import CliRunner

from foro import _api
from foro.cli import app

from test_cli import logged_in  # noqa: F401

runner = CliRunner()

ME = {
    "email": "me@example.com",
    "workspaces": [
        {"id": "11111111-1111-1111-1111-111111111111", "name": "Acme"},
        {"id": "22222222-2222-2222-2222-222222222222", "name": "Side"},
    ],
}


@pytest.fixture
def api(monkeypatch):
    calls = []
    answers = {
        ("GET", "/api/users/me"): ME,
        ("GET", "/api/repos"): [{"owner": "me", "name": "srv", "default_branch": "main"}],
        ("POST", "/api/projects/p/deployments/d1/rollback"): {"id": "d2", "status": "queued"},
        ("GET", "/api/projects/p"): {
            "slug": "p", "url": "https://p.foro.sh",
            "custom_domain": {"domain": "mcp.example.com", "status": "pending", "serving": False},
        },
        ("GET", "/api/projects/p/logs?q=%22a%5C%22b%22"): {"lines": [{"line": "hit"}]},
        ("GET", "/api/projects/p/metrics/sessions/a%2Fb"): {"calls": []},
        ("PATCH", "/api/workspaces"): {"id": ME["workspaces"][1]["id"], "name": "Renamed"},
        ("PATCH", "/api/projects/p/auth-mode"): None,
        ("DELETE", "/api/projects/p"): None,
        ("PUT", "/api/projects/p/domain"): {
            "domain": "mcp.example.com", "status": "pending",
            "verification_record": "_foro.mcp.example.com", "verification_value": "abc", "serving": False,
        },
        ("POST", "/api/projects/p/domain/verify"): {
            "domain": "mcp.example.com", "status": "failed",
            "verification_record": "_foro.mcp.example.com", "verification_value": "abc", "serving": False,
        },
    }

    def request(method, path, *, host, token=None, body=None, timeout=None, workspace=None):
        calls.append((method, path, workspace, body))
        if path.startswith("/api/projects/p/logs?from="):
            return {"lines": [{"line": "windowed"}]}
        return answers[(method, path)]

    monkeypatch.setattr(_api, "request", request)
    return calls


def test_without_a_default_the_server_picks_the_workspace(logged_in, api):
    result = runner.invoke(app, ["repos"])
    assert result.exit_code == 0, result.stdout
    assert api[-1][:3] == ("GET", "/api/repos", None)


def test_the_root_workspace_option_is_sent_as_its_id(logged_in, api):
    result = runner.invoke(app, ["--workspace", "Side", "workspace", "rename", "Renamed"])
    assert result.exit_code == 0, result.stdout
    assert api[-1] == ("PATCH", "/api/workspaces", ME["workspaces"][1]["id"], {"name": "Renamed"})


def test_rollback_starts_from_the_named_deployment(logged_in, api):
    result = runner.invoke(app, ["rollback", "d1", "--project", "p", "--detach"])
    assert result.exit_code == 0, result.stdout
    assert "rolling back p (d2)" in result.stdout
    assert "https://p.foro.sh/mcp" in result.stdout


def test_a_session_id_with_a_slash_stays_one_path_segment(logged_in, api):
    result = runner.invoke(app, ["sessions", "a/b", "--project", "p"])
    assert result.exit_code == 0, result.stdout


def test_contains_is_sent_as_one_escaped_phrase(logged_in, api):
    result = runner.invoke(app, ["logs", "--project", "p", "--contains", 'a"b'])
    assert result.exit_code == 0, result.stdout
    assert result.stdout == "hit\n"


def test_until_takes_a_utc_offset(logged_in, api):
    result = runner.invoke(app, ["logs", "--project", "p", "--until", "2026-10-27T10:00:00Z"])
    assert result.exit_code == 0, result.stdout
    assert "from=2026-10-27T09%3A00%3A00%2B00%3A00&to=2026-10-27T10%3A00%3A00%2B00%3A00" in api[-1][1]


def test_window_filters_are_refused_where_they_would_be_ignored(logged_in, api):
    result = runner.invoke(app, ["logs", "--project", "p", "--follow", "--contains", "x"])
    assert result.exit_code == 1
    assert not api


def test_access_sends_oauth_scopes(logged_in, api):
    result = runner.invoke(app, ["projects", "access", "OAuth", "--project", "p", "--scope", "read write", "--scope", "admin"])
    assert result.exit_code == 0, result.stdout
    assert api[-1][::3] == ("PATCH", {"auth_mode": "oauth", "oauth_required_scopes": ["read", "write", "admin"]})


def test_going_public_is_dashboard_only(logged_in, api):
    result = runner.invoke(app, ["projects", "access", "none", "--project", "p"])
    assert result.exit_code == 1
    assert "dashboard" in result.stdout
    assert not api


def test_delete_needs_the_slug_typed_back(logged_in, api):
    result = runner.invoke(app, ["projects", "delete", "--project", "p"], input="q\n")
    assert result.exit_code == 1
    assert not any(c[0] == "DELETE" for c in api)
    result = runner.invoke(app, ["projects", "delete", "--project", "p"], input="p\n")
    assert result.exit_code == 0, result.stdout
    assert api[-1][:2] == ("DELETE", "/api/projects/p")


def test_domain_set_prints_the_dns_records(logged_in, api):
    result = runner.invoke(app, ["domain", "set", "mcp.example.com", "--project", "p"])
    assert result.exit_code == 0, result.stdout
    assert "TXT   _foro.mcp.example.com -> abc" in result.stdout
    assert "CNAME mcp.example.com -> p.foro.sh" in result.stdout


def test_domain_verify_fails_until_the_record_is_live(logged_in, api):
    result = runner.invoke(app, ["domain", "verify", "--project", "p"])
    assert result.exit_code == 1
    assert api[-1][:2] == ("POST", "/api/projects/p/domain/verify")


def test_domain_verify_never_rechecks_a_verified_domain(logged_in, monkeypatch):
    calls = []
    row = {"url": "https://p.foro.sh", "custom_domain": {"domain": "d.example", "status": "verified", "serving": True}}

    def request(method, path, **kwargs):
        calls.append((method, path))
        return row

    monkeypatch.setattr(_api, "request", request)
    result = runner.invoke(app, ["domain", "verify", "--project", "p"])
    assert result.exit_code == 0, result.stdout
    assert calls == [("GET", "/api/projects/p")]
