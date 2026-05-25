# Calculadora de Espaço de Estados (DCA3701)

> Aplicação interativa em Streamlit para análise e projeto de sistemas no espaço de estados.

**Resumo:**
- **O que:** Ferramenta educativa que calcula polinômio característico, controlabilidade, observabilidade e aplica a fórmula de Ackermann para projetar ganhos de realimentação de estados (`K`) e observador (`L`).
- **Tecnologias:** Python, Streamlit, SymPy.

**Arquivos importantes:**
- **Código:** [app.py](app.py)
- **Estilos (opcional):** [style.css](style.css)
- **Dependências:** [requirements.txt](requirements.txt)

**Funcionalidades principais**
- Entrada de matrizes `A`, `B`, `C` via interface (editor em forma de grade).
- Cálculo do polinômio característico e raízes (pólos de malha aberta).
- Montagem e verificação das matrizes de controlabilidade ($\mathcal{C}$) e observabilidade ($\mathcal{O}$).
- Projeto de ganhos por fórmula de Ackermann (tanto `K` quanto `L`).
- Conversão de Função de Transferência $G(s)=\frac{N(s)}{D(s)}$ para forma canónica controlável e projeto associado.

Como executar (passo a passo)
1. Criar/ativar um ambiente virtual Python (recomendado):

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

2. Instalar dependências:

```powershell
pip install -r requirements.txt
```

3. Executar a aplicação:

```powershell
streamlit run app.py
```

4. Acesse a interface no navegador pelo link exibido pelo Streamlit (normalmente `http://localhost:8501`).

Uso rápido
- Na barra lateral escolha o tipo de questão: **Matrizes Diretas** (entrada de `A`,`B`,`C`) ou **FT para Espaço de Estados** (entrada de numerador/denominador).
- Preencha os campos/matrizes e clique em **Resolver** para ver os passos detalhados em notação matemática (renderizada com LaTeX).
- Para projeto por pólos informe os pólos desejados separados por vírgula (ex.: `-2+I, -2-I, -10`). Use `I` para a unidade imaginária.

Observações técnicas
- A aplicação usa `sympy` para manipulação simbólica e cálculo exato.
- O dimensionamento máximo permitido pela interface é `n` entre 2 e 6 (configuração no código).
- Se `style.css` não for encontrado, a aplicação funciona sem estilo personalizado.

Estrutura do código (breve)
- `ui_matrix(...)` — gera inputs em grade para uma matriz.
- `parse_matrix_grid(...)` — converte os valores string para `sympy.Matrix`.
- `show_characteristic_polynomial(...)`, `show_controllability_detailed(...)`, `show_observability_detailed(...)` — funções que exibem os cálculos passo a passo.
- `show_ackermann_detailed(...)` — aplica a fórmula de Ackermann para calcular `K` ou `L` a partir dos pólos desejados.

Melhorias possíveis
- Validadores de entrada mais robustos (mensagens por célula com erro de sintaxe).
- Exportar resultados como PDF/LaTeX.
- Testes automáticos para as rotinas simbólicas.

Contato
- Se quiser que eu gere um `README` com mais detalhes (diagramas, screenshots ou exemplos adicionais), diga quais exemplos prefere.
