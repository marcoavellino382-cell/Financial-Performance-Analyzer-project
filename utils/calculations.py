"""Funzioni di utilità per calcoli finanziari."""

import math


def safe_divide(
    numerator: float | None, denominator: float | None
) -> float | None:
    """Esegue una divisione sicura restituendo ``None`` per valori non validi.

    Restituisce ``None`` quando uno dei valori è ``None`` o ``NaN``, oppure
    quando il denominatore è zero. Negli altri casi restituisce il risultato
    della divisione.
    """
    if (
        numerator is None
        or denominator is None
        or math.isnan(numerator)
        or math.isnan(denominator)
        or denominator == 0
    ):
        return None

    return numerator / denominator


def calculate_yoy(
    current: float | None, previous: float | None
) -> float | None:
    """Calcola la variazione percentuale anno su anno.

    La variazione è calcolata come ``((current - previous) /
    abs(previous)) * 100``. Restituisce ``None`` quando uno dei valori è
    mancante o quando il calcolo non può essere eseguito.
    """
    if current is None or previous is None:
        return None

    result = safe_divide(current - previous, abs(previous))
    if result is None:
        return None

    return result * 100