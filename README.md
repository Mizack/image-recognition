# Busca de Imagem em Imagem

Aplicação Python para procurar uma imagem (template) dentro de outra imagem (base) usando processamento de imagens e template matching.

## 📋 Descrição

Esta aplicação utiliza técnicas de visão computacional para localizar uma imagem menor (template) dentro de uma imagem maior (base). O algoritmo compara padrões visuais entre as duas imagens e retorna `True` se encontrar uma correspondência com o nível de confiança especificado, ou `False` caso contrário.

## 🛠️ Ferramentas Utilizadas

### OpenCV (opencv-python)
**Para que serve:**
- **Processamento de Imagens**: Carrega e processa imagens em diferentes formatos (PNG, JPG, etc.)
- **Conversão de Cores**: Converte imagens coloridas para escala de cinza, otimizando o processamento
- **Template Matching**: Implementa o algoritmo `cv2.matchTemplate()` que utiliza correlação normalizada para encontrar padrões visuais
- **Método TM_CCOEFF_NORMED**: Usa correlação de coeficiente normalizado, que é robusto a variações de brilho e contraste

**Como é usado:**
- `cv2.imread()`: Carrega as imagens do disco
- `cv2.cvtColor()`: Converte imagens BGR para escala de cinza
- `cv2.matchTemplate()`: Realiza a busca do template na imagem base
- `cv2.minMaxLoc()`: Encontra a melhor correspondência e seu valor de confiança

### NumPy
**Para que serve:**
- **Manipulação de Arrays**: OpenCV utiliza arrays NumPy para representar imagens como matrizes multidimensionais
- **Operações Matemáticas**: Suporta operações matemáticas eficientes necessárias para o template matching
- **Estrutura de Dados**: Fornece a base de dados para armazenar pixels e informações de dimensão das imagens

**Como é usado:**
- Arrays NumPy são retornados por `cv2.imread()` representando as imagens
- A propriedade `.shape` é usada para obter dimensões (altura, largura) das imagens

## 🚀 Instalação

1. Certifique-se de ter Python 3.7+ instalado

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

Ou instale manualmente:
```bash
pip install opencv-python numpy
```

## 📖 Como Usar

### Função Principal

```python
encontrar_imagem(
    imagem_base: str,
    imagem_template: str,
    confidence: float = 0.9
) -> bool
```

### Parâmetros

- **imagem_base** (str): Caminho para a imagem maior onde será feita a busca
- **imagem_template** (str): Caminho para a imagem menor que será procurada
- **confidence** (float, opcional): Nível de confiança mínimo (0.0 a 1.0). Padrão: 0.9
  - Valores mais altos (ex: 0.95) = correspondência mais exata, mas pode perder correspondências válidas
  - Valores mais baixos (ex: 0.7) = mais tolerante, mas pode retornar falsos positivos

### Retorno

- **True**: Se a imagem template foi encontrada na imagem base com confiança >= `confidence`
- **False**: Se não foi encontrada ou se a imagem base é menor que o template

### Exemplo de Uso

```python
from app import encontrar_imagem

# Exemplo 1: Busca básica
resultado = encontrar_imagem("base.png", "template.png")
if resultado:
    print("Imagem encontrada!")
else:
    print("Imagem não encontrada.")

# Exemplo 2: Com nível de confiança personalizado
resultado = encontrar_imagem(
    imagem_base="foto_grande.jpg",
    imagem_template="logo_pequeno.png",
    confidence=0.85
)

# Exemplo 3: Verificação de existência
if encontrar_imagem("screenshot.png", "botao.png", 0.8):
    print("Botão detectado na tela!")
```

## ⚙️ Como Funciona

1. **Carregamento**: As duas imagens são carregadas do disco usando OpenCV
2. **Validação**: Verifica se a imagem base é maior ou igual ao template (requisito do algoritmo)
3. **Conversão**: Ambas as imagens são convertidas para escala de cinza para otimizar o processamento
4. **Template Matching**: O algoritmo desliza o template sobre a imagem base calculando a correlação em cada posição
5. **Análise**: O valor máximo de correlação é comparado com o threshold de confiança
6. **Resultado**: Retorna `True` se a confiança for suficiente, `False` caso contrário

## ⚠️ Requisitos e Limitações

- A imagem base **deve ser maior ou igual** ao template em ambas as dimensões (largura e altura)
- Formatos suportados: PNG, JPG, JPEG, BMP, TIFF e outros formatos suportados pelo OpenCV
- O algoritmo funciona melhor com imagens que têm boa qualidade e contraste
- Variações significativas de escala, rotação ou distorção podem afetar a precisão

## 📝 Notas Técnicas

- **Método de Matching**: `TM_CCOEFF_NORMED` (Template Matching - Coeficiente de Correlação Normalizado)
- **Vantagens**: Robusto a variações de brilho e contraste
- **Desvantagens**: Não é invariante a rotação ou escala

## 🔧 Troubleshooting

**Erro: "Imagem base não pôde ser carregada"**
- Verifique se o caminho do arquivo está correto
- Confirme que o arquivo existe e está acessível
- Verifique se o formato da imagem é suportado

**Erro: "Assertion failed" (dimensões)**
- Certifique-se de que a imagem base é maior que o template
- A função agora retorna `False` automaticamente nesses casos

**Resultados inesperados:**
- Ajuste o parâmetro `confidence` para valores mais baixos (0.7-0.8) se estiver perdendo correspondências válidas
- Aumente para valores mais altos (0.95) se estiver obtendo falsos positivos

