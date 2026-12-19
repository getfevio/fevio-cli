import json

import httpx

from fevio import Fevio
from fevio_cli import main


def fake(site, seen, status=200, body=None):
    def handler(request):
        seen.append(request)
        return httpx.Response(status, json=body or {"cost": 0.2, "credits": 9.8, "data": {"name": "TESCO PLC"}})
    return Fevio("hf_test", site=site, http=httpx.Client(transport=httpx.MockTransport(handler)))


def test_company(capsys):
    seen = []
    assert main(["company", "00445790"], client=fake("uk", seen)) == 0
    assert seen[0].url.path == "/api/v1/companies/00445790"
    assert json.loads(capsys.readouterr().out)["data"]["name"] == "TESCO PLC"


def test_search_ro():
    seen = []
    assert main(["search", "petrom", "--site", "ro", "--per-page", "5"], client=fake("ro", seen)) == 0
    assert seen[0].url.host == "www.fevio.ro"
    assert dict(seen[0].url.params) == {"q": "petrom", "per_page": "5"}


def test_error_exit_code(capsys):
    body = {"detail": {"error": "COMPANY_NOT_FOUND", "message": "No company."}}
    assert main(["company", "99999999"], client=fake("uk", [], 404, body)) == 1
    assert "COMPANY_NOT_FOUND" in capsys.readouterr().err


def test_no_key(monkeypatch):
    monkeypatch.delenv("FEVIO_API_KEY", raising=False)
    assert main(["company", "00445790"]) == 2
