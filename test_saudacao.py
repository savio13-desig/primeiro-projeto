from saudacao import saudacao


def test_saudacao_com_nome():
    assert saudacao("Mundo") == "Olá, Mundo!"


def test_saudacao_com_nome_diferente():
    assert saudacao("Savio") == "Olá, Savio!"
