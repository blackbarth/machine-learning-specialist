def calcular_sensibilidade(vp, fn):
    """Recall / Sensibilidade: VP / (VP + FN)"""
    denominador = vp + fn
    return vp / denominador if denominador != 0 else 0.0


def calcular_especificidade(vn, fp):
    """Especificidade: VN / (FP + VN)"""
    denominador = fp + vn
    return vn / denominador if denominador != 0 else 0.0


def calcular_acuracia(vp, vn, fp, fn):
    """Acurácia: (VP + VN) / N"""
    n = vp + vn + fp + fn
    return (vp + vn) / n if n != 0 else 0.0


def calcular_precisao(vp, fp):
    """Precisão: VP / (VP + FP)"""
    denominador = vp + fp
    return vp / denominador if denominador != 0 else 0.0


def calcular_f_score(precisao, sensibilidade):
    """F-score: 2 * (P * S) / (P + S)"""
    denominador = precisao + sensibilidade
    return 2 * (precisao * sensibilidade) / denominador if denominador != 0 else 0.0


def exibir_relatorio(vp, vn, fp, fn):
    """Calcula e exibe todas as métricas a partir da matriz de confusão."""
    sensibilidade = calcular_sensibilidade(vp, fn)
    especificidade = calcular_especificidade(vn, fp)
    acuracia = calcular_acuracia(vp, vn, fp, fn)
    precisao = calcular_precisao(vp, fp)
    f_score = calcular_f_score(precisao, sensibilidade)

    print("=== Matriz de Confusão ===")
    print(f"VP (Verdadeiros Positivos): {vp}")
    print(f"VN (Verdadeiros Negativos): {vn}")
    print(f"FP (Falsos Positivos):      {fp}")
    print(f"FN (Falsos Negativos):      {fn}")
    print(f"Total de elementos (N):     {vp + vn + fp + fn}\n")

    print("=== Métricas de Avaliação ===")
    print(f"Sensibilidade (Recall): {sensibilidade:.4f} ({sensibilidade * 100:.2f}%)")
    print(f"Especificidade:         {especificidade:.4f} ({especificidade * 100:.2f}%)")
    print(f"Acurácia:               {acuracia:.4f} ({acuracia * 100:.2f}%)")
    print(f"Precisão:               {precisao:.4f} ({precisao * 100:.2f}%)")
    print(f"F-score:                {f_score:.4f} ({f_score * 100:.2f}%)")


if __name__ == "__main__":
    # Valores arbitrários para a matriz de confusão
    VP = 85
    VN = 70
    FP = 15
    FN = 10

    exibir_relatorio(VP, VN, FP, FN)