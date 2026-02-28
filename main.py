# main.py
from src.report_builder import ReportBuilder
from src.get_dfs import GetDfs
from src.exceptions import DataFrameException
from src.validators import df_validator
from datetime import date

def main():
    """
    Execute the full data processing and report generation workflow.

    Downloads email attachments, generates the DataFrames,
    validates their structure, and creates the final Excel report file
    for the current day.

    Validation errors in intermediate or final DataFrames are printed,
    but execution continues to allow report generation.
    """
    maker = GetDfs()
    maker.download_att()
    sales = maker.make_sales_df()
    try:
        df_validator(['Unidade', 'Faturamento (por unidade)'], sales)
    except DataFrameException as e:
        print("PLANILHA FINAL: Faturamento")
        print (e)

    purchase = maker.make_purchase_df()
    try:
        df_validator(['Item', 'Quantidade'], purchase)
    except DataFrameException as e:
        print("PLANILHA FINAL: Lista de Compras")
        print (e)
    report_builder = ReportBuilder(sales, purchase)
    report_builder.write_file(f"Arquivo Final - {date.today().day}")


if __name__ == "__main__":
    main()