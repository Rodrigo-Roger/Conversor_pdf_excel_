# conversor.py
import pdfplumber
import pandas as pd

def pdf_para_excel(caminho_pdf, caminho_excel):
    linhas_excel = []

    with pdfplumber.open(caminho_pdf) as pdf:
        for i, pagina in enumerate(pdf.pages, start=1):
            # Pegar palavras com posição
            palavras = pagina.extract_words(
                keep_blank_chars=True,
                x_tolerance=2,
                y_tolerance=3
            )

            # Agrupar por linha (Y próximo)
            linhas = {}
            for w in palavras:
                y = round(w["top"], -1)  # arredonda para juntar linhas próximas
                if y not in linhas:
                    linhas[y] = []
                linhas[y].append((w["x0"], w["text"]))

            # Adicionar separador da página
            linhas_excel.append([f"--- Página {i} ---"])

            # Montar cada linha na ordem correta
            for y in sorted(linhas.keys()):
                linha_textos = [texto for _, texto in sorted(linhas[y], key=lambda x: x[0])]
                linhas_excel.append(linha_textos)

            # Linha em branco entre páginas
            linhas_excel.append([])

    if not linhas_excel:
        raise ValueError("Nenhum dado foi encontrado no PDF.")

    # Converter lista para DataFrame
    df_final = pd.DataFrame(linhas_excel)

    # Exportar para Excel
    df_final.to_excel(caminho_excel, index=False, header=False)
