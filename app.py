# app.py
import streamlit as st
import tempfile
import os
import pandas as pd
from conversor import pdf_para_excel

# ---------------- Configuração da página ----------------
st.set_page_config(page_title="📄 Conversor PDF → Excel", layout="wide")
st.markdown("""
<style>
.big-font { font-size:24px !important; color:#1f77b4; font-weight:bold; }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="big-font">Conversor PDF → Excel</p>', unsafe_allow_html=True)
st.markdown("Faça upload de um ou mais arquivos PDF e converta-os em Excel mantendo a estrutura original.")

# ---------------- Upload múltiplo ----------------
uploaded_files = st.file_uploader(
    "Arraste ou clique para enviar PDFs",
    type="pdf",
    accept_multiple_files=True
)

# ---------------- Processamento ----------------
if uploaded_files:
    for uploaded_file in uploaded_files:
        st.markdown(f"### 📄 Processando: {uploaded_file.name}")

        # Salvar temporariamente o PDF
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_pdf:
            tmp_pdf.write(uploaded_file.read())
            caminho_pdf = tmp_pdf.name
            caminho_excel = caminho_pdf.replace(".pdf", ".xlsx")

        try:
            with st.spinner("⏳ Convertendo PDF..."):
                pdf_para_excel(caminho_pdf, caminho_excel)

            st.success(f"✅ Conversão concluída: {uploaded_file.name}")

            # Mostrar pré-visualização do Excel (primeiras 10 linhas)
            st.subheader("Pré-visualização do Excel")
            df_preview = pd.read_excel(caminho_excel, nrows=10, header=None)
            st.dataframe(df_preview)

            # Botão para download
            with open(caminho_excel, "rb") as f:
                st.download_button(
                    label=f"⬇️ Baixar Excel: {uploaded_file.name.replace('.pdf', '.xlsx')}",
                    data=f,
                    file_name=uploaded_file.name.replace(".pdf", ".xlsx"),
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

        except Exception as e:
            st.error(f"❌ Erro durante a conversão de {uploaded_file.name}: {str(e)}")

        finally:
            # Limpar arquivos temporários
            os.remove(caminho_pdf)
            if os.path.exists(caminho_excel):
                os.remove(caminho_excel)
