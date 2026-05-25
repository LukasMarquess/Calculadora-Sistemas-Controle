import streamlit as st
import sympy as sp
import time

# Configuração da interface e ícone da aba
st.set_page_config(page_title="Sistemas de Controle - DCA3701", page_icon="🚀", layout="wide")

# --- IMPORTAÇÃO DO CSS EXTERNO ---
try:
    with open("style.css", "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    st.warning("Arquivo style.css não encontrado. O site funcionará sem a estilização personalizada.")

# Menu Lateral com ícones
st.sidebar.title("🧭 Navegação")
pagina = st.sidebar.radio("Selecione o tipo de questão:", [
    "📊 Matrizes Diretas", 
    "🔄 FT para Espaço de Estados"
])

# Função para construir as matrizes na tela
def ui_matrix(name, rows, cols_count, default_val):
    st.markdown(f"<div style='text-align: center; font-weight: bold; margin-bottom: 5px; color: #1e3c72;'>Matriz {name}</div>", unsafe_allow_html=True)
    matrix_data = []
    for i in range(rows):
        cols_ui = st.columns(cols_count)
        row_data = []
        for j, col_ui in enumerate(cols_ui):
            try:
                val = default_val[i][j]
            except (IndexError, TypeError):
                val = "0"
            with col_ui:
                res = st.text_input(label=f"{name}_{i}_{j}", value=str(val), label_visibility="collapsed", key=f"input_{name}_{i}_{j}")
                row_data.append(res)
        matrix_data.append(row_data)
    return matrix_data

# Função para converter a grade de volta para SymPy
def parse_matrix_grid(matrix_list):
    return sp.Matrix([[sp.sympify(str(c).strip()) for c in r] for r in matrix_list])

def show_characteristic_polynomial(A, n):
    s = sp.Symbol('s')
    I_mat = sp.eye(n)
    st.header(r"🔢 1. Polinômio Característico e Estabilidade")
    sI = s * I_mat
    st.markdown(r"**Passo 1.1: Matriz $sI$ e $A$**")
    st.latex(r"sI = " + sp.latex(sI) + r", \quad A = " + sp.latex(A))
    
    sI_A = sI - A
    st.markdown(r"**Passo 1.2: Matriz $(sI - A)$**")
    st.latex(r"sI - A = " + sp.latex(sI_A))
    
    char_poly = sI_A.det()
    st.markdown(r"**Passo 1.3: Determinante (Polinômio Característico)**")
    st.latex(r"\det(sI - A) = " + sp.latex(sp.expand(char_poly)) + " = 0")
    
    roots = sp.solve(char_poly, s)
    st.info(r"**Passo 1.4: Raízes (Pólos de Malha Aberta)**")
    st.latex(r"\text{Pólos: } " + sp.latex(roots))

def show_controllability_detailed(A, B, n, prefix="2"):
    st.header(f"🎛️ {prefix}. Matriz de Controlabilidade ($\mathcal{{C}}$)")
    st.markdown(r"$\mathcal{C} = \begin{bmatrix} B & AB & A^2B & \dots & A^{n-1}B \end{bmatrix}$")
    
    U_cols = [B]
    st.latex(r"B = " + sp.latex(B))
    for i in range(1, n):
        term = sp.simplify((A**i)*B)
        U_cols.append(term)
        st.latex(f"A^{i}B = " + sp.latex(term))
        
    U = U_cols[0]
    for col in U_cols[1:]: U = U.row_join(col)
        
    st.markdown(r"**Montando a Matriz de Controlabilidade:**")
    st.latex(r"\mathcal{C} = " + sp.latex(U))
    det_U = sp.simplify(U.det()) if U.shape[0] == U.shape[1] else 0
    st.latex(r"\det(\mathcal{C}) = " + sp.latex(det_U))
    
    if det_U != 0: 
        st.success(r"✅ Como $\det(\mathcal{C}) \neq 0$, o sistema é **Controlável**.")
    else: 
        st.error(r"❌ Como $\det(\mathcal{C}) = 0$, o sistema **NÃO é Controlável**.")
    return U, det_U

def show_observability_detailed(A, C, n, prefix="3"):
    st.header(f"👁️ {prefix}. Matriz de Observabilidade ($\mathcal{{O}}$)")
    st.markdown(r"$\mathcal{O} = \begin{bmatrix} C \\ CA \\ CA^2 \\ \dots \\ CA^{n-1} \end{bmatrix}$")
    
    V_rows = [C]
    st.latex(r"C = " + sp.latex(C))
    for i in range(1, n):
        term = sp.simplify(C*(A**i))
        V_rows.append(term)
        st.latex(f"CA^{i} = " + sp.latex(term))
        
    V = V_rows[0]
    for row in V_rows[1:]: V = V.col_join(row)
        
    st.markdown(r"**Montando a Matriz de Observabilidade:**")
    st.latex(r"\mathcal{O} = " + sp.latex(V))
    det_V = sp.simplify(V.det()) if V.shape[0] == V.shape[1] else 0
    st.latex(r"\det(\mathcal{O}) = " + sp.latex(det_V))
    
    if det_V != 0: 
        st.success(r"✅ Como $\det(\mathcal{O}) \neq 0$, o sistema é **Observável**.")
    else: 
        st.error(r"❌ Como $\det(\mathcal{O}) = 0$, o sistema **NÃO é Observável**.")
    return V, det_V

def show_ackermann_detailed(A, n, matriz_base, poles_str, is_K):
    s = sp.Symbol('s')
    I_mat = sp.eye(n)
    poles = [sp.sympify(p.strip()) for p in poles_str.split(',')]
    
    st.markdown(r"**Passo 1: Polinômio Desejado $\Delta_d(s)$ a partir dos pólos**")
    st.latex(r"\text{Pólos: } " + sp.latex(poles))
    desired_poly = 1
    for p in poles: desired_poly = desired_poly * (s - p)
    
    st.latex(r"\Delta_d(s) = " + sp.latex(desired_poly))
    desired_poly = sp.expand(desired_poly)
    st.latex(r"\Delta_d(s) \text{ (expandido)} = " + sp.latex(desired_poly))
    
    st.markdown(r"**Passo 2: Teorema de Cayley-Hamilton para $q(A)$**")
    coeffs = sp.Poly(desired_poly, s).all_coeffs()
    
    qA_expr_str = r"q(A) = "
    for i, c in enumerate(coeffs):
        power = n - i
        if power == 0: qA_expr_str += f"{sp.latex(c)}I"
        elif power == 1: qA_expr_str += f"{sp.latex(c)}A + "
        else: qA_expr_str += f"{sp.latex(c)}A^{power} + "
    st.latex(qA_expr_str)
    
    qA = sp.zeros(n, n)
    for i, c in enumerate(coeffs):
        power = n - i
        if power > 0: qA += c * (A**power)
        else: qA += c * I_mat
            
    st.latex(r"q(A) = " + sp.latex(sp.simplify(qA)))
    
    matriz_inv = sp.simplify(matriz_base.inv())
    
    st.markdown(r"**Passo 3: Aplicação da Fórmula de Ackermann**")
    if is_K:
        st.info(r"Fórmula: $K = - \begin{bmatrix} 0 & \dots & 1 \end{bmatrix} \mathcal{C}^{-1} q(A)$")
        st.latex(r"\mathcal{C}^{-1} = " + sp.latex(matriz_inv))
        last_row = sp.Matrix([[0]*(n-1) + [1]])
        K = -last_row * matriz_inv * qA
        st.latex(r"K = -" + sp.latex(last_row) + sp.latex(matriz_inv) + sp.latex(qA))
        st.success("Resposta Final:")
        st.latex(r"K = " + sp.latex(sp.simplify(K)))
    else:
        st.info(r"Fórmula: $L = q(A) \mathcal{O}^{-1} \begin{bmatrix} 0 \\ \dots \\ 1 \end{bmatrix}$")
        st.latex(r"\mathcal{O}^{-1} = " + sp.latex(matriz_inv))
        last_col = sp.Matrix([[0]*(n-1) + [1]]).T
        L = qA * matriz_inv * last_col
        st.latex(r"L = " + sp.latex(qA) + sp.latex(matriz_inv) + sp.latex(last_col))
        st.success("Resposta Final:")
        st.latex(r"L = " + sp.latex(sp.simplify(L)))

# ==========================================
# LÓGICA DAS PÁGINAS
# ==========================================

if pagina == "📊 Matrizes Diretas":
    st.title("🧮 Calculadora de Espaço de Estados")
    st.markdown(r"### Resolução Passo a Passo Detalhada")

    with st.expander("📝 Inserir Dados do Sistema", expanded=True):
        ordem = st.number_input("Dimensão do Sistema (n)", min_value=2, max_value=6, value=3)
        st.markdown("<br>", unsafe_allow_html=True)
        
        if ordem == 3:
            def_A = [["-4", "3", "0"], ["-1", "-4", "-1"], ["0", "0", "-2"]]
            def_B = [["0"], ["3"], ["0"]]
            def_C = [["1", "-2", "3"]]
        else:
            def_A = [["0"]*ordem for _ in range(ordem)]
            def_B = [["0"] for _ in range(ordem)]
            def_C = [["0"]*ordem]

        colA, col_space1, colB, col_space2, colC = st.columns([3, 0.5, 1, 0.5, 3])
        
        with colA: A_list = ui_matrix("A", ordem, ordem, def_A)
        with colB: B_list = ui_matrix("B", ordem, 1, def_B)
        with colC: C_list = ui_matrix("C", 1, ordem, def_C)

        st.divider()
        poles_input = st.text_input("Pólos Desejados (separados por vírgula, use 'I' para imaginário)", "-2+I, -2-I, -10")

    if st.button("🚀 Resolver Passo a Passo"):
        with st.spinner('Matemática a acontecer... Por favor aguarde! ⏳'):
            time.sleep(0.5)
            try:
                A = parse_matrix_grid(A_list)
                B = parse_matrix_grid(B_list)
                C = parse_matrix_grid(C_list)
                n = A.shape[0]
                
                show_characteristic_polynomial(A, n)
                st.divider()
                U, det_U = show_controllability_detailed(A, B, n, "2")
                st.divider()
                V, det_V = show_observability_detailed(A, C, n, "3")
                
                if poles_input:
                    st.divider()
                    st.header(r"🎯 4. Projeto por Fórmula de Ackermann")
                    if det_U != 0:
                        st.subheader(r"⚡ Realimentação de Estados (K)")
                        show_ackermann_detailed(A, n, U, poles_input, True)
                    if det_V != 0:
                        st.divider()
                        st.subheader(r"📡 Observador de Estados (L)")
                        show_ackermann_detailed(A, n, V, poles_input, False)
                
                st.toast('Cálculos efetuados com sucesso!', icon='✅')
                st.balloons()

            except Exception as e:
                st.error(f"Erro ao processar as matrizes. Verifique se digitou a matemática corretamente. Detalhes: {e}")

elif pagina == "🔄 FT para Espaço de Estados":
    st.title("🔄 FT para Espaço de Estados")
    st.markdown(r"### Conversão e Projeto Detalhado")

    with st.expander("📝 Inserir Polinômios e Pólos", expanded=True):
        st.markdown("<div style='text-align: center; font-weight: bold; color: #1e3c72; font-size: 22px; margin-bottom: 5px;'>G(s) =</div>", unsafe_allow_html=True)
        
        # Estrutura visual em fração vertical (Numerador sobre Denominador)
        col_f1, col_f2, col_f3 = st.columns([2, 3, 2])
        with col_f2:
            st.markdown("<div style='text-align: center; font-size: 12px; color: #666; margin-bottom: 2px;'>Numerador</div>", unsafe_allow_html=True)
            num_input = st.text_input("Numerador", "3*s**2 + 4*s - 2", label_visibility="collapsed", key="num_input")
            
            # Barra horizontal espessa simulando a fração
            st.markdown("<div style='border-top: 3px solid #1e3c72; margin: 8px 0;'></div>", unsafe_allow_html=True)
            
            st.markdown("<div style='text-align: center; font-size: 12px; color: #666; margin-bottom: 2px;'>Denominador</div>", unsafe_allow_html=True)
            den_input = st.text_input("Denominador", "s**3 + 3*s**2 + 7*s + 5", label_visibility="collapsed", key="den_input")

        st.markdown("<br>", unsafe_allow_html=True)
        col_l, col_k = st.columns(2)
        with col_l:
            poles_l_input = st.text_input("Pólos para o Observador L", "-1, -1, -2")
        with col_k:
            poles_k_input = st.text_input("Pólos para Realimentação K", "-4, -4, -5")

    if st.button("🚀 Resolver Questão 4 Passo a Passo"):
        with st.spinner('A converter a Função de Transferência... ⏳'):
            time.sleep(0.5)
            try:
                s = sp.Symbol('s')
                num_expr = sp.sympify(num_input)
                den_expr = sp.sympify(den_input)

                num_poly = sp.Poly(num_expr, s)
                den_poly = sp.Poly(den_expr, s)

                num_coeffs = num_poly.all_coeffs()
                den_coeffs = den_poly.all_coeffs()

                n = len(den_coeffs) - 1
                if den_coeffs[0] != 1:
                    norm = den_coeffs[0]
                    den_coeffs = [c / norm for c in den_coeffs]
                    num_coeffs = [c / norm for c in num_coeffs]

                while len(num_coeffs) < n + 1: num_coeffs.insert(0, 0)
                
                b_coeffs = num_coeffs[1:] 
                a_coeffs = den_coeffs[1:]

                st.header(r"🏗️ a) Representação na Forma Canónica Controlável")
                st.markdown(r"A partir dos coeficientes do denominador ($a_i$) e do numerador ($b_i$), montamos as matrizes:")
                
                A = sp.zeros(n, n)
                for i in range(n-1): A[i, i+1] = 1
                for i in range(n): A[n-1, i] = -a_coeffs[n-1-i]

                B = sp.zeros(n, 1)
                B[n-1, 0] = 1

                C = sp.zeros(1, n)
                for i in range(n): C[0, i] = b_coeffs[n-1-i]

                st.info("Resultado das Matrizes A, B e C:")
                st.latex(r"A = " + sp.latex(A) + r", \quad B = " + sp.latex(B) + r", \quad C = " + sp.latex(C))
                st.divider()

                U, det_U = show_controllability_detailed(A, B, n)
                st.divider()
                V, det_V = show_observability_detailed(A, C, n)

                if poles_l_input:
                    st.divider()
                    st.header(r"📡 b) Projeto do Observador de Estados (L)")
                    if det_V != 0: show_ackermann_detailed(A, n, V, poles_l_input, False)
                    else: st.error("❌ O sistema não é observável.")

                if poles_k_input:
                    st.divider()
                    st.header(r"⚡ c) Projeto de Realimentação de Estados (K)")
                    if det_U != 0: show_ackermann_detailed(A, n, U, poles_k_input, True)
                    else: st.error("❌ O sistema não é controlável.")
                
                st.toast('Conversão e projeto finalizados!', icon='✅')
                st.balloons()

            except Exception as e:
                st.error(f"Erro ao processar: {e}")