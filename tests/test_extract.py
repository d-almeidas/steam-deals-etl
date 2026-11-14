from extract import buscar_destaques, get_with_retry
import pytest
import requests

class RespostaFalsa:
    def json(self):
        return {"specials": {"items": []}}

def test_buscar_br_pt(monkeypatch):
    recebido = {}

    def get_falso(url, **kwargs):
        recebido["params"] = kwargs.get("params")
        return RespostaFalsa()

    monkeypatch.setattr("extract.get_with_retry", get_falso)

    resultado = buscar_destaques()

    assert "specials" in resultado
    assert recebido["params"] == {"cc": "br", "l": "portuguese"}

def test_retry_ate_funcionar(monkeypatch):
    chamadas = []

    class Resp:
        def raise_for_status(self):
            pass
        
    def get_falso(url, **kwargs):
        chamadas.append(1)
        if len(chamadas) < 3:
            raise requests.exceptions.ConnectionError("Erro de conexão")
        return Resp()

    monkeypatch.setattr("extract.requests.get", get_falso)
    monkeypatch.setattr("extract.time.sleep", lambda segundos: None)

    get_with_retry("http://efsadfasa.com")
    
    assert len(chamadas) == 3   

def test_retry_desiste_depois_de_3_tentativas(monkeypatch):
    chamadas = [] 

    def get_falso(url, **kwargs):
        chamadas.append(1)
        raise requests.exceptions.ConnectionError("Erro de conexão")
        
    monkeypatch.setattr("extract.requests.get", get_falso)
    monkeypatch.setattr("extract.time.sleep", lambda segundos: None)

    with pytest.raises(Exception):
        get_with_retry("http://efsadfasa.com")

    print(chamadas)
    assert len(chamadas) == 3