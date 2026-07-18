# 🌱 Garden Environmental CRM

Sistema de gestão comercial ambiental desenvolvido em **Python + Streamlit** para controle de licenças ambientais (CETESB).

---

## 📋 Funcionalidades

- **Cadastro** de clientes com cálculo automático de datas de renovação e entrega
- **Controle** com tabela colorida por status de vencimento
- **Dashboard** com métricas e gráficos em tempo real
- **Alertas automáticos por e-mail** para os responsáveis
- **Edição e exclusão** de registros diretamente pelo painel
- **Persistência de dados** em JSON local

---

## 🖥️ Interface

| Página | Descrição |
|--------|-----------|
| 🏠 Home | Visão geral com métricas e acesso rápido |
| 📋 Cadastro | Formulário com validação e preview de datas |
| 📑 Controle | Tabela com cores por status + edição e exclusão |
| 📊 Dashboard | Gráficos de dias restantes e distribuição por tipo |
| 📧 Alertas | Configuração e disparo de e-mails automáticos |

---

## 🚦 Status de licenças

| Status | Critério |
|--------|----------|
| 🟢 Ativa | Mais de 365 dias para o vencimento |
| 🟡 Atenção | Entre 181 e 365 dias |
| 🔴 Urgente | 180 dias ou menos |

---


## 📁 Estrutura do projeto

```
sigma-crm/
│
├── main.py              # Entrada do app e roteamento
├── dados.py             # Persistência em JSON
├── estilo.py            # CSS global e tema ambiental
│
├── pagina_home.py       # Página Home
├── Cadastro.py          # Página de Cadastro
├── controle.py          # Página de Controle
├── dash.py              # Página de Dashboard
├── pagina_alertas.py    # Página de Alertas por e-mail
├── emails.py            # Lógica de envio de e-mails
│
└── clientes.json        # Dados persistidos (gerado automaticamente)
```

---

## 📧 Alertas por e-mail

O sistema usa **Gmail + Senha de App** para envio automático.

---

## 🛠️ Tecnologias

- [Python 3.9+](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- [Pandas](https://pandas.pydata.org/)
- [python-dateutil](https://dateutil.readthedocs.io/)
- `smtplib` + `email` (biblioteca padrão do Python)

---
