import cv2


def encontrar_imagem(
    imagem_base: str,
    imagem_template: str,
    confidence: float = 0.9
) -> bool:
    """
    Procura uma imagem (template) dentro de outra imagem (base) usando OpenCV.
    
    :param imagem_base: Caminho para a imagem base (onde procurar)
    :param imagem_template: Caminho para a imagem template (o que procurar)
    :param confidence: Nível de confiança mínimo (0.0 a 1.0) para considerar uma correspondência
    :return: True se a imagem foi encontrada, False caso contrário
    """
    # Carrega as imagens
    base = cv2.imread(imagem_base, cv2.IMREAD_COLOR)
    if base is None:
        raise FileNotFoundError(f"Imagem base não pôde ser carregada: {imagem_base}")
    
    template = cv2.imread(imagem_template, cv2.IMREAD_COLOR)
    if template is None:
        raise FileNotFoundError(f"Template não pôde ser carregado: {imagem_template}")
    
    # Verifica se a imagem base é maior ou igual ao template
    base_height, base_width = base.shape[:2]
    template_height, template_width = template.shape[:2]
    
    if base_height < template_height or base_width < template_width:
        # A imagem base é menor que o template, não é possível encontrar
        return False
    
    # Converte para escala de cinza
    base_gray = cv2.cvtColor(base, cv2.COLOR_BGR2GRAY)
    template_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)
    
    # Realiza o matching
    res = cv2.matchTemplate(base_gray, template_gray, cv2.TM_CCOEFF_NORMED)
    _, maxVal, _, _ = cv2.minMaxLoc(res)
    print(maxVal)
    
    # Retorna True se encontrou com confiança suficiente, False caso contrário
    return maxVal >= confidence

print(encontrar_imagem("base.png", "template.png", 0.8))
