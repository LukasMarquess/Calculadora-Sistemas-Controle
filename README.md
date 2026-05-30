# 🚀 Calculadora de Sistemas de Controle (DCA3701)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit)
![SymPy](https://img.shields.io/badge/SymPy-F1502F?style=for-the-badge)

Uma aplicação web interativa e matemática desenvolvida para facilitar a análise e o projeto de **Sistemas de Controle Moderno**. O foco principal é a resolução passo a passo de problemas envolvendo o Espaço de Estados e Funções de Transferência.

---

## ✨ Funcionalidades

A ferramenta é dividida em dois módulos principais:

### 1. 📊 Matrizes Diretas (Espaço de Estados)
* **Entrada Dinâmica:** Inserção das matrizes do sistema ($A$, $B$ e $C$) através de uma grade interativa que se ajusta automaticamente à dimensão do sistema (n).
* **Análise de Estabilidade:** Cálculo do polinômio característico e obtenção dos polos de malha aberta.
* **Verificações:** Cálculo detalhado das matrizes de **Controlabilidade** ($\mathcal{C}$) e **Observabilidade** ($\mathcal{O}$), incluindo seus determinantes.
* **Projeto de Controladores:** Aplicação do Teorema de Cayley-Hamilton e da **Fórmula de Ackermann** para encontrar o vetor de ganhos de realimentação de estados ($K$) e o vetor de ganhos do observador ($L$).

### 2. 🔄 FT para Espaço de Estados
* **Conversão Automática:** Transforma qualquer Função de Transferência ($G(s)$) para a sua representação em Espaço de Estados (Forma Canônica Controlável).
* **Interface Fracionária:** Entradas visuais separadas para o numerador e denominador, simulando a notação matemática real.
* **Análise Completa:** Realiza automaticamente todas as validações e cálculos de projeto ($K$ e $L$) logo após a conversão matemática.

---

## 🛠️ Tecnologias Utilizadas

* **[Python](https://www.python.org/):** Linguagem base para estruturação da lógica.
* **[Streamlit](https://streamlit.io/):** Framework principal utilizado para construir a interface web reativa e amigável.
* **[SymPy](https://www.sympy.org/):** Biblioteca essencial de computação algébrica para resolução matricial, cálculo de determinantes e expansão simbólica de polinômios.
* **CSS3:** Estilização injetada nativamente para uma UI com temática *Clean Tech* focada em legibilidade acadêmica.

---

## ⚙️ Como Executar o Projeto Localmente

Siga o passo a passo abaixo para rodar a aplicação na sua máquina:

**1. Clone o repositório:**
```bash
git clone [https://github.com/](https://github.com/)<seu-usuario>/Calculadora-Sistemas-Controle.git
cd Calculadora-Sistemas-Controle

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

---

## 📂 Estrutura do Repositório

* `app.py` - Arquivo principal contendo toda a lógica do Streamlit, matemática do SymPy e renderização em LaTeX.
* `style.css` - Folha de estilo externa responsável pela estética e padronização visual da interface.
* `.streamlit/config.toml` - Configurações de tema global da aplicação (forçando o *Light Mode* e paleta de cores corporativa).

---

## 📝 Licença

Este projeto é de uso livre para fins acadêmicos e educacionais. Sinta-se à vontade para clonar, modificar e utilizar nos seus estudos de Engenharia de Controle e Automação!

Observações técnicas
- A aplicação usa `sympy` para manipulação simbólica e cálculo exato.
- O dimensionamento máximo permitido pela interface é `n` entre 2 e 6 (configuração no código).
- Se `style.css` não for encontrado, a aplicação funciona sem estilo personalizado.
