import smtplib
import json
import os
from emails.py import MIMEText
from emails.py import MIMEMultipart
from datetime import datetime

ARQUIVO_CONFIG = "email_config.json"
ARQUIVO_LOG    = "email_log.json"


# ==================================
# CONFIGURAÇÃO
# ==================================

def salvar_config_email(remetente, senha, dias_alerta):
    with open(ARQUIVO_CONFIG, "w", encoding="utf-8") as f:
        json.dump({
            "remetente": remetente,
            "senha": senha,
            "dias_alerta": dias_alerta
        }, f, ensure_ascii=False, indent=2)


def carregar_config_email():
    if not os.path.exists(ARQUIVO_CONFIG):
        return None
    with open(ARQUIVO_CONFIG, "r", encoding="utf-8") as f:
        return json.load(f)


# ==================================
# LOG — evita reenvio duplicado
# ==================================

def carregar_log():
    if not os.path.exists(ARQUIVO_LOG):
        return []
    with open(ARQUIVO_LOG, "r", encoding="utf-8") as f:
        return json.load(f)


def salvar_log(log):
    with open(ARQUIVO_LOG, "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)


def _chave_log(empresa, tipo_alerta):
    """Chave única por empresa + tipo + mês atual — reenvia todo mês."""
    mes = datetime.now().strftime("%Y-%m")
    return f"{empresa}|{tipo_alerta}|{mes}"


# ==================================
# ENVIO
# ==================================

def _enviar_email(remetente, senha, destinatario, assunto, corpo):
    msg = MIMEMultipart("alternative")
    msg["Subject"] = assunto
    msg["From"]    = remetente
    msg["To"]      = destinatario
    msg.attach(MIMEText(corpo, "html", "utf-8"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(remetente, senha)
        server.sendmail(remetente, destinatario, msg.as_string())


def _corpo_email(empresa, responsavel, tipo_alerta, data, dias):

    cores = {
        "renovacao": ("#fff8e1", "#f9a825", "🔔 Renovação"),
        "entrega":   ("#e3f2fd", "#1565c0", "📦 Entrega"),
        "vencimento":("#ffebee", "#c62828", "🚨 Vencimento"),
    }

    bg, cor, titulo = cores[tipo_alerta]
    data_fmt = data.strftime("%d/%m/%Y")

    return f"""
    <div style="font-family:Inter,sans-serif; max-width:560px; margin:auto;">

        <div style="background:#0f2b1f; padding:1.5rem 2rem; border-radius:12px 12px 0 0;">
            <div style="color:#e8f5e9; font-size:1.3rem; font-weight:700;">
                🌱 SIGMA Environmental CRM
            </div>
            <div style="color:#a5d6a7; font-size:0.8rem; margin-top:0.2rem;">
                Alerta automático de licença ambiental
            </div>
        </div>

        <div style="background:{bg}; border:1.5px solid {cor};
                    border-top:none; padding:2rem; border-radius:0 0 12px 12px;">

            <div style="font-size:1.1rem; font-weight:700; color:{cor};
                        margin-bottom:1rem;">
                {titulo} em {dias} dias
            </div>

            <p style="color:#37474f; margin:0 0 0.5rem 0;">
                Olá, <strong>{responsavel}</strong>
            </p>
            <p style="color:#37474f; margin:0 0 1.5rem 0;">
                A licença da empresa <strong>{empresa}</strong> possui
                uma data importante se aproximando:
            </p>

            <div style="background:white; border-radius:10px;
                        padding:1rem 1.5rem; margin-bottom:1.5rem;
                        border-left:4px solid {cor};">
                <div style="font-size:0.75rem; color:#4a7c59;
                            text-transform:uppercase; letter-spacing:0.08em;">
                    {titulo}
                </div>
                <div style="font-size:1.5rem; font-weight:700; color:{cor};">
                    {data_fmt}
                </div>
                <div style="font-size:0.85rem; color:#546e7a; margin-top:0.2rem;">
                    {dias} dias restantes
                </div>
            </div>

            <p style="color:#78909c; font-size:0.8rem; margin:0;">
                Este é um alerta automático do SIGMA Environmental CRM.
            </p>
        </div>
    </div>
    """


def verificar_e_enviar(clientes):
    """
    Verifica todos os clientes e envia alertas quando necessário.
    Retorna lista de resultados para exibir na interface.
    """
    config = carregar_config_email()
    if not config:
        return [], "Configuração de e-mail não encontrada."

    remetente   = config["remetente"]
    senha       = config["senha"]
    dias_alerta = config["dias_alerta"]

    log       = carregar_log()
    resultados = []
    hoje      = datetime.now().date()

    alertas = [
        ("renovacao",  "🔔 Renovação"),
        ("entrega",    "📦 Entrega"),
        ("vencimento", "🚨 Vencimento"),
    ]

    for cliente in clientes:

        empresa     = cliente["empresa"]
        responsavel = cliente["responsavel"]
        email       = cliente["email"]

        for campo, label in alertas:

            data = cliente[campo]
            if hasattr(data, "date"):
                data = data.date()

            dias = (data - hoje).days

            if dias < 0 or dias > dias_alerta:
                continue

            chave = _chave_log(empresa, campo)

            if chave in log:
                resultados.append({
                    "empresa": empresa,
                    "tipo": label,
                    "dias": dias,
                    "status": "⏭️ Já enviado este mês"
                })
                continue

            try:
                assunto = f"[SIGMA] {label} em {dias} dias — {empresa}"
                corpo   = _corpo_email(empresa, responsavel, campo, data, dias)
                _enviar_email(remetente, senha, email, assunto, corpo)
                log.append(chave)
                resultados.append({
                    "empresa": empresa,
                    "tipo": label,
                    "dias": dias,
                    "status": "✅ Enviado"
                })

            except Exception as e:
                resultados.append({
                    "empresa": empresa,
                    "tipo": label,
                    "dias": dias,
                    "status": f"❌ Erro: {e}"
                })

    salvar_log(log)
    return resultados, None

