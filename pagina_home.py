
import streamlit as st


def mostrar_home():

    total = len(st.session_state.clientes)

    urgentes = 0
    if total > 0:
        import pandas as pd
        from datetime import datetime
        hoje = pd.Timestamp(datetime.now().date())
        for c in st.session_state.clientes:
            dias = (pd.to_datetime(c["vencimento"]) - hoje).days
            if dias <= 180:
                urgentes += 1

    st.markdown(f"""
    <style>

    .home-wrapper {{
        position: relative;
        background: #ffffff;
        border-radius: 20px;
        border: 2px solid #c8e6c9;
        padding: 3rem 3.5rem;
        overflow: hidden;
        box-shadow: 0 4px 24px rgba(0,0,0,0.06);
    }}

    .home-wrapper::before {{
        content: "";
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 6px;
        background: linear-gradient(90deg, #1b5e20, #66bb6a, #1b5e20);
        border-radius: 20px 20px 0 0;
    }}

    .home-wrapper::after {{
        content: "";
        position: absolute;
        bottom: 0; left: 0; right: 0;
        height: 6px;
        background: linear-gradient(90deg, #1b5e20, #66bb6a, #1b5e20);
        border-radius: 0 0 20px 20px;
    }}

    .home-header {{
        text-align: center;
        margin-bottom: 2.5rem;
    }}

    .home-title {{
        font-size: 2.2rem;
        font-weight: 700;
        color: #0f2b1f;
        letter-spacing: 0.04em;
        margin: 0;
    }}

    .home-subtitle {{
        font-size: 1rem;
        color: #4a7c59;
        margin-top: 0.4rem;
        font-weight: 400;
        letter-spacing: 0.06em;
    }}

    .home-divider {{
        border: none;
        border-top: 1.5px solid #e8f5e9;
        margin: 2rem 0;
    }}

    .metrics-row {{
        display: flex;
        gap: 1.5rem;
        justify-content: center;
        margin-bottom: 2.5rem;
    }}

    .metric-card {{
        background: #f1f8f1;
        border: 1px solid #c8e6c9;
        border-radius: 14px;
        padding: 1.2rem 2rem;
        text-align: center;
        flex: 1;
        max-width: 180px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }}

    .metric-value {{
        font-size: 2.4rem;
        font-weight: 700;
        color: #0f2b1f;
        line-height: 1;
    }}

    .metric-label {{
        font-size: 0.78rem;
        color: #4a7c59;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-top: 0.4rem;
    }}

    .metric-card.urgente .metric-value {{
        color: #c62828;
    }}

    .cards-row {{
        display: flex;
        gap: 1.5rem;
        justify-content: center;
        margin-top: 1rem;
    }}

    .module-card {{
        background: #ffffff;
        border: 1.5px solid #c8e6c9;
        border-radius: 16px;
        padding: 1.8rem 1.4rem;
        text-align: center;
        flex: 1;
        max-width: 200px;
        transition: box-shadow 0.2s, transform 0.2s, border-color 0.2s;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }}

    .module-card:hover {{
        box-shadow: 0 6px 20px rgba(27,94,32,0.12);
        transform: translateY(-3px);
        border-color: #66bb6a;
    }}

    .module-icon {{
        font-size: 2rem;
        margin-bottom: 0.6rem;
    }}

    .module-name {{
        font-size: 0.9rem;
        font-weight: 600;
        color: #1b5e20;
        letter-spacing: 0.04em;
    }}

    /* Rodapé */
    .home-footer {{
        text-align: center;
        margin-top: 2.5rem;
        font-size: 0.75rem;
        color: #a5d6a7;
        letter-spacing: 0.06em;
    }}

    </style>

    <div class="home-wrapper">

        <svg style="position:absolute; left:24px; bottom:20px; opacity:0.13;"
             width="120" height="160" viewBox="0 0 120 160">
            <!-- Árvore grande -->
            <polygon points="60,10 100,80 20,80" fill="#1b5e20"/>
            <polygon points="60,40 95,100 25,100" fill="#2e7d32"/>
            <polygon points="60,70 90,120 30,120" fill="#388e3c"/>
            <rect x="53" y="120" width="14" height="30" fill="#4a7c59"/>
            <!-- Árvore pequena esquerda -->
            <polygon points="20,50 40,90 0,90" fill="#1b5e20"/>
            <polygon points="20,70 38,105 2,105" fill="#2e7d32"/>
            <rect x="15" y="105" width="10" height="20" fill="#4a7c59"/>
        </svg>

        <!-- Árvores decorativas direita -->
        <svg style="position:absolute; right:24px; bottom:20px; opacity:0.13;"
             width="120" height="160" viewBox="0 0 120 160">
            <!-- Árvore grande -->
            <polygon points="60,10 100,80 20,80" fill="#1b5e20"/>
            <polygon points="60,40 95,100 25,100" fill="#2e7d32"/>
            <polygon points="60,70 90,120 30,120" fill="#388e3c"/>
            <rect x="53" y="120" width="14" height="30" fill="#4a7c59"/>
            <!-- Árvore pequena direita -->
            <polygon points="100,50 120,90 80,90" fill="#1b5e20"/>
            <polygon points="100,70 118,105 82,105" fill="#2e7d32"/>
            <rect x="95" y="105" width="10" height="20" fill="#4a7c59"/>
        </svg>

        <!-- Cabeçalho -->
        <div class="home-header">
            <div class="home-title">🌱 SIGMA Environmental CRM</div>
            <div class="home-subtitle">SISTEMA DE GESTÃO COMERCIAL AMBIENTAL</div>
        </div>

        <hr class="home-divider"/>

        <!-- Métricas -->
        <div class="metrics-row">
            <div class="metric-card">
                <div class="metric-value">{total}</div>
                <div class="metric-label">Clientes</div>
            </div>
            <div class="metric-card urgente">
                <div class="metric-value">{urgentes}</div>
                <div class="metric-label">Urgentes</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{total - urgentes}</div>
                <div class="metric-label">Em dia</div>
            </div>
        </div>

        <hr class="home-divider"/>

        <!-- Cards de módulos -->
        <div class="cards-row">
            <div class="module-card">
                <div class="module-icon">📋</div>
                <div class="module-name">Cadastro</div>
            </div>
            <div class="module-card">
                <div class="module-icon">📑</div>
                <div class="module-name">Controle</div>
            </div>
            <div class="module-card">
                <div class="module-icon">📊</div>
                <div class="module-name">Dashboard</div>
            </div>
        </div>

        <!-- Rodapé -->
        <div class="home-footer">
            v1.0.0 · Desenvolvido em Python + Streamlit
        </div>

    </div>
    """, unsafe_allow_html=True)