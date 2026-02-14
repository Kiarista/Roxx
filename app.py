import streamlit as st
import numpy as np
import plotly.graph_objects as go
import time

# --- CONFIGURAZIONE PAGINA ---
st.set_page_config(
    page_title="The Roxana Theorem",
    page_icon="❤️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- STATO DELL'APP ---
if 'stage' not in st.session_state:
    st.session_state.stage = 0
# Stati per gli indizi
if 'hint_1' not in st.session_state:
    st.session_state.hint_1 = 0
if 'hint_2' not in st.session_state:
    st.session_state.hint_2 = 0
if 'hint_3' not in st.session_state:
    st.session_state.hint_3 = 0

# --- CSS PERSONALIZZATO (Stile Raffinato e Mobile-Friendly) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,700&family=Lora:ital,wght@0,400;0,500;1,400&family=JetBrains+Mono:wght@400&display=swap');

    /* Sfondo delicato */
    .stApp {
        background-color: #fffbfb;
        background-image: radial-gradient(#f8bbd0 0.5px, transparent 0.5px);
        background-size: 20px 20px;
    }

    /* Animazioni */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(15px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* Applichiamo l'animazione ai contenitori principali per un effetto fluido */
    .stMarkdown, .stButton, .stSlider, .stSelectbox, .stTextInput, .stNumberInput, .stAlert {
        animation: fadeIn 0.6s ease-out forwards;
    }

    /* Tipografia responsiva */
    h1, h2, h3 {
        font-family: 'Playfair Display', serif;
        color: #880e4f;
        font-weight: 700;
        text-align: center;
    }

    p, li, span, label, div {
        font-family: 'Lora', serif;
        color: #2c2c2c;
    }

    /* Titoli */
    .main-title {
        font-size: clamp(2rem, 8vw, 3.5rem);
        color: #880e4f;
        margin-bottom: 20px;
        border-bottom: 2px solid #f8bbd0;
        padding-bottom: 10px;
        text-align: center;
        line-height: 1.2;
    }

    .section-title {
        font-size: clamp(1.4rem, 5vw, 2rem);
        margin-top: 20px;
        margin-bottom: 15px;
        color: #ad1457;
        text-align: center;
        font-style: italic;
    }

    /* Stile generale bottoni */
    .stButton > button {
        width: 100%;
        border: none;
        padding: 14px;
        font-family: 'Playfair Display', serif;
        font-size: 1.1rem;
        border-radius: 12px;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        letter-spacing: 1px;
    }

    /* Pulsante CONFERMA (Primary) */
    div[data-testid="stBaseButton-primary"] > button {
        background: linear-gradient(135deg, #ad1457 0%, #d81b60 100%) !important;
        color: #ffffff !important;
        box-shadow: 0 4px 15px rgba(173, 20, 87, 0.3) !important;
        text-transform: uppercase !important;
    }

    div[data-testid="stBaseButton-primary"] > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(173, 20, 87, 0.4) !important;
        background: linear-gradient(135deg, #c2185b 0%, #e91e63 100%) !important;
    }

    /* Pulsante INDIZIO (Secondary) */
    div[data-testid="stBaseButton-secondary"] > button {
        background: #fff3e0 !important;
        color: #e65100 !important;
        border: 1px solid #ffb74d !important;
        text-transform: none !important;
        font-size: 1rem !important;
    }

    div[data-testid="stBaseButton-secondary"] > button:hover {
        background: #ffe0b2 !important;
        box-shadow: 0 2px 8px rgba(230, 81, 0, 0.2) !important;
        border-color: #e65100 !important;
    }

    /* Animazione battito cardiaco per il finale */
    @keyframes heartbeat {
        0% { transform: scale(1); }
        15% { transform: scale(1.1); }
        30% { transform: scale(1); }
        45% { transform: scale(1.15); }
        60% { transform: scale(1); }
    }

    .heart-beat {
        display: inline-block;
        animation: heartbeat 1.5s infinite;
    }

    /* Miglioramenti Input */
    .stTextInput input, .stNumberInput input {
        border-radius: 10px !important;
        border: 1px solid #f8bbd0 !important;
        padding: 10px !important;
    }

    /* Info boxes più belle */
    .stAlert {
        border-radius: 15px !important;
        border: none !important;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }

    /* Rimuovi bordi inutili */
    [data-testid="stHeader"] {
        background: rgba(0,0,0,0);
    }
    
    /* Mobile Adjustments */
    @media (max-width: 640px) {
        .stButton > button {
            padding: 10px;
            font-size: 0.95rem;
        }
        .stMarkdown p {
            font-size: 1rem !important;
        }
    }
</style>
""", unsafe_allow_html=True)


# --- FUNZIONE GRAFICA MATEMATICA (CUORE PERFETTO) ---
def get_math_art():
    # Formula migliorata: (x^2 + 9/4y^2 + z^2 - 1)^3 - x^2z^3 - 9/80y^2z^3 = 0
    # Nota il 9/80 che rende la forma più aggraziata

    # Risoluzione ottimizzata per mobile (50 è un buon compromesso tra qualità e velocità)
    resolution = 50
    range_val = 1.3
    X, Y, Z = np.mgrid[-range_val:range_val:complex(0, resolution),
    -range_val:range_val:complex(0, resolution),
    -range_val:range_val:complex(0, resolution)]

    # Calcolo dei valori della funzione implicita
    # Parte principale
    A = (X ** 2 + (9 / 4) * Y ** 2 + Z ** 2 - 1) ** 3
    # Termini di sottrazione
    B = X ** 2 * Z ** 3
    C = (9 / 80) * Y ** 2 * Z ** 3

    values = A - B - C

    fig = go.Figure(data=go.Isosurface(
        x=X.flatten(),
        y=Y.flatten(),
        z=Z.flatten(),
        value=values.flatten(),
        isomin=0,
        isomax=0,
        surface_count=1,
        colorscale=[[0, '#D81E5B'], [1, '#D81E5B']],  # Rosso Rubino solido
        showscale=False,
        caps=dict(x_show=False, y_show=False, z_show=False),
        lighting=dict(ambient=0.4, diffuse=0.5, roughness=0.1, specular=0.4, fresnel=0.5),
    ))

    fig.update_layout(
        scene=dict(
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            zaxis=dict(visible=False),
            bgcolor='rgba(0,0,0,0)',
            camera=dict(eye=dict(x=1.5, y=1.5, z=1.5))
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=0, r=0, t=0, b=0),
        height=500,
        showlegend=False
    )
    return fig


# --- STAGE 0: INTRODUZIONE ---
if st.session_state.stage == 0:
    st.markdown('<div class="main-title">Il Teorema di Roxana</div>', unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    Ciao amore.

    Spesso le parole non bastano per descrivere quello che provo, quindi ho deciso di usare l'unico linguaggio che non mente mai: la **matematica**.

    Ho criptato il mio messaggio di San Valentino dietro tre livelli di complessità crescente. Non è un test, ma un viaggio logico che faremo insieme (idealmente, perché dovrai usare carta e penna!).

    Prenditi 30 minuti, rilassati e risolvi l'equazione del mio cuore.
    """)
    st.write("")

    if st.button("INIZIA IL CALCOLO", type="primary"):
        st.session_state.stage = 1
        st.rerun()

# --- STAGE 1: LOGICA ALGEBRICA (DIFFICILE) ---
elif st.session_state.stage == 1:
    st.markdown('<div class="section-title">Livello 1: Costanti Fondamentali</div>', unsafe_allow_html=True)

    st.info("""
    **Obiettivo:** Trovare il codice segreto a 4 cifre $N = ABCD$.

    Le cifre rispettano queste 4 regole interconnesse:
    1. La cifra **A** è l'unico numero primo pari esistente.
    2. La cifra **C** è il fattoriale di $(A + 1)$, ovvero $(A+1)!$.
    3. La cifra **B** è il quadrato perfetto di $A$.
    4. La cifra **D** soddisfa l'equazione: $D / 2 = B$.

    *Qual è il codice ABCD?*
    """)

    ans1 = st.text_input("Inserisci le 4 cifre:", placeholder="####").strip()

    # HINTS LOGIC
    col_hint, col_space = st.columns([1, 2])
    with col_hint:
        if st.button("💡 Dammi un indizio", type="secondary", key="hint1"):
            if st.session_state.hint_1 < 3:
                st.session_state.hint_1 += 1

    if st.session_state.hint_1 >= 1:
        st.warning(
            "**Indizio 1:** Inizia dalla regola 1. Esiste un solo numero primo pari. È il più piccolo dei numeri primi.")
    if st.session_state.hint_1 >= 2:
        st.warning(
            "**Indizio 2:** Se $A=2$, allora $C$ è il fattoriale di 3 ($3!$). Ricordi come si calcola? $3 \cdot 2 \cdot 1$.")
    if st.session_state.hint_1 >= 3:
        st.warning("**Indizio 3:** $B$ è $A^2$ ($2^2$). E $D$ è il doppio di $B$. Metti tutto insieme.")

    st.write("---")
    if st.button("VERIFICA CODICE", type="primary"):
        if ans1 == "2468":
            st.success("Codice confermato. La sequenza è avviata.")
            time.sleep(1.5)
            st.session_state.stage = 2
            st.rerun()
        else:
            st.error("Errore di calcolo. Verifica le definizioni di numero primo e fattoriale.")

# --- STAGE 2: SISTEMA LINEARE (DIFFICILE) ---
elif st.session_state.stage == 2:
    st.markdown('<div class="section-title">Livello 2: Intersezione Spaziale</div>', unsafe_allow_html=True)

    st.info("""
    **Obiettivo:** Trovare le coordinate $x, y, z$.

    Le nostre traiettorie si incontrano in un punto preciso dello spazio definito da questo sistema. 
    Nota: i coefficienti non sono semplici, usa il metodo di sostituzione con attenzione.
    """)

    st.latex(r"""
    \begin{cases}
    2x - 3y + z = 16 \\
    x + 2y - z = 2 \\
    3x - y + 2z = 40
    \end{cases}
    """)

    st.write("Inserisci i risultati (numeri interi):")

    c1, c2, c3 = st.columns(3)
    x = c1.number_input("x =", step=1)
    y = c2.number_input("y =", step=1)
    z = c3.number_input("z =", step=1)

    # HINTS LOGIC
    col_hint, col_space = st.columns([1, 2])
    with col_hint:
        if st.button("💡 Dammi un indizio", type="secondary", key="hint2"):
            if st.session_state.hint_2 < 3:
                st.session_state.hint_2 += 1

    if st.session_state.hint_2 >= 1:
        st.warning(
            "**Indizio 1:** Somma la prima e la seconda equazione. Nota come $+z$ e $-z$ si annullano. Ti resterà un'equazione con solo X e Y.")
    if st.session_state.hint_2 >= 2:
        st.warning("**Indizio 2:** Sommando I e II ottieni: $3x - y = 18$. Da qui puoi isolare la Y: $y = 3x - 18$.")
    if st.session_state.hint_2 >= 3:
        st.warning(
            "**Indizio 3:** Sostituisci tutto nella terza equazione per trovare la X. Il risultato della X è un numero fortunato (spesso associato al 7...).")

    st.write("---")
    if st.button("CONFERMA COORDINATE", type="primary"):
        if x == 7 and y == 3 and z == 11:
            st.session_state.x = x
            st.session_state.y = y
            st.session_state.z = z
            st.success("Coordinate agganciate. Procediamo al Core.")
            time.sleep(1.5)
            st.session_state.stage = 3
            st.rerun()
        else:
            st.error("Traiettoria errata. Prova a ricontrollare i segni quando sommi le equazioni.")

# --- STAGE 3: FORMULA FINALE ---
elif st.session_state.stage == 3:
    st.markdown('<div class="section-title">Livello 3: La Chiave Universale</div>', unsafe_allow_html=True)

    st.info("""
    **Obiettivo Finale:** Calcolare $\Omega$.

    Hai dimostrato tenacia e intelligenza. Ora unisci i dati raccolti in un'unica formula armonica.

    * Codice $ABCD$ (dal livello 1): **2, 4, 6, 8**
    * Coordinate $x, y, z$ (dal livello 2): **7, 3, 11**
    """)

    st.markdown("Inserisci i numeri nella formula finale:")
    st.latex(r"\Omega = (A \cdot x) + (B \cdot z) - (C \cdot y) + D")

    final_ans = st.number_input("Inserisci il valore di Ω:", step=1)

    # HINTS LOGIC
    col_hint, col_space = st.columns([1, 2])
    with col_hint:
        if st.button("💡 Dammi un indizio", type="secondary", key="hint3"):
            if st.session_state.hint_3 < 3:
                st.session_state.hint_3 += 1

    if st.session_state.hint_3 >= 1:
        st.warning("**Indizio 1:** Sostituisci le lettere: $(2 \cdot 7) + (4 \cdot 11) - (6 \cdot 3) + 8$.")
    if st.session_state.hint_3 >= 2:
        st.warning("**Indizio 2:** Attenzione ai segni! Stai sottraendo il terzo blocco.")
    if st.session_state.hint_3 >= 3:
        st.warning("**Indizio 3:** I blocchi sono: $14 + 44 - 18 + 8$.")

    st.write("---")
    if st.button("RIVELA IL RISULTATO", type="primary"):
        if final_ans == 48:
            st.balloons()
            st.session_state.stage = 4
            st.rerun()
        else:
            st.error("Quasi... ricontrolla l'aritmetica finale.")

# --- STAGE 4: FINALE ---
elif st.session_state.stage == 4:
    st.markdown('<div class="main-title">Buon San Valentino</div>', unsafe_allow_html=True)

    # Visualizzazione Cuore 3D
    with st.spinner("Generando superficie parametrica del cuore..."):
        time.sleep(1)
        st.plotly_chart(get_math_art(), use_container_width=True)

    st.markdown("""
    <div style="text-align: center; margin-top: 20px; animation: fadeIn 3s;">
        <p style="font-size: 1.4rem; font-style: italic; color: #555;">
            "Come in questo sistema di equazioni,<br>
            tutte le variabili della mia vita<br>
            convergono verso un'unica soluzione:<br>
            <strong>TU.</strong>"
        </p>
        <h3 style="margin-top: 40px; color: #ad1457; font-size: 2rem;">Ti Amo Roxana <span class="heart-beat">❤️</span></h3>
    </div>
    """, unsafe_allow_html=True)

    st.write("---")
    if st.button("Ricalcola dall'inizio"):
        st.session_state.stage = 0
        # Reset hints
        st.session_state.hint_1 = 0
        st.session_state.hint_2 = 0
        st.session_state.hint_3 = 0
        st.rerun()