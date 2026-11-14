import pytest

@pytest.fixture
def jogo_base():
    return {
        "appid": 1, "name": "Jogo Base",
        "original_price": 1000, "final_price": 500,
        "discount_percent": 50, "expiration": None
    }

def test_mantem_jogo_gratis(jogo_base):
    entrada = [{**jogo_base, "final_price":0}]
    resultado = transformar(entrada)
    assert len(resultado) == 1



