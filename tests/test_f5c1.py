import hashlib
import json
from types import SimpleNamespace
import pytest
from fastapi import HTTPException
from access_control import load_credentials, authorize


def test_grants(tmp_path):
    p = tmp_path / 'clients.json'
    p.write_text(json.dumps([{'id':'client','sha256':hashlib.sha256(b'token').hexdigest(),'query':['support']}]))
    credentials = load_credentials(p, rag=True, modes=['support','private'])
    request = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(credentials=credentials)), headers={'X-API-Key':'token'})
    assert authorize(request,'query','support') == 'client'
    for endpoint, profile in [('query','private'),('retrieve','support'),('generate','classifier')]:
        with pytest.raises(HTTPException) as e:
            authorize(request,endpoint,profile)
        assert e.value.status_code == 403
    request.headers = {'X-API-Key':'wrong'}
    with pytest.raises(HTTPException) as e:
        authorize(request,'query','support')
    assert e.value.status_code == 401


def test_invalid_configuration(tmp_path):
    with pytest.raises(RuntimeError):
        load_credentials(tmp_path/'missing.json', rag=True)
