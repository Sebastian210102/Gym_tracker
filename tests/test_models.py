from rules.models import Serie
import pytest
from pydantic import ValidationError

def test_Serie():
    serie = Serie(ejercicio_id=1,dia_id=1,serie_id=1,num_serie=3,peso = 39.3, repeticiones=8)
    assert serie.rir is None

def test_missing_data():
    with pytest.raises(ValidationError):
        Serie(ejercicio_id = 2,dia_id = 2, rir = 3)


def test_wrong_peso():
    with pytest.raises(ValidationError):
        Serie(ejercicio_id=1,dia_id=1,serie_id=1,num_serie=3,peso = 0, repeticiones=8)


def test_wrong_repeticiones():
    with pytest.raises(ValidationError):
        Serie(ejercicio_id=1,dia_id=1,serie_id=1,num_serie=3,peso = 34.0, repeticiones=69)

def test_wrong_rir():
    with pytest.raises(ValidationError):
        Serie(ejercicio_id=1,dia_id=1,serie_id=1,num_serie=3,peso = 45.9, repeticiones=8,rir = 10)