import pytest
from transform import transformar

@pytest.mark.parametrize("original, final, mantido", [
    (1000, 500, True),
    (1000, 1000, True),
    (1000, 0, True),
    (None, 500, True),
    (1000, 1250, False),
    (1000, -200, False)
])

def test_regra_descarte(jogo_base, original, final, mantido):
    entrada = [{**jogo_base, "original_price": original, "final_price": final}]
    assert (len(transformar(entrada)) == 1) is mantido


def test_levantar_error(jogo_base):
    del jogo_base["final_price"]
    resultado = transformar([jogo_base])
    assert len(resultado) == 0