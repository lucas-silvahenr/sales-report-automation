# report_builder.py

import pandas as pd
from xlsxwriter.utility import xl_range

from src.styles import ExcelStyles

class ReportBuilder:
    """
    Initialize the ReportBuilder with sales and purchase DataFrames.

    Args:
        sales_df (pandas.DataFrame): DataFrame containing sales totals per unit.
        purchase_df (pandas.DataFrame): DataFrame containing aggregated purchase data per item.
    """
    def __init__(self, sales_df, purchase_df):
        self.sales_df = sales_df
        self.purchase_df = purchase_df

    def write_purchase_sheet(self, writer, style):
        """
        Write the purchase report sheet ("Lista de Compras") to the Excel file.

        Exports the purchase DataFrame starting at a fixed position, applies
        custom header and body formatting, adjusts column widths and number
        formats, and inserts a report title using the provided style object.

        Args:
            writer (pandas.ExcelWriter): Active Excel writer using the xlsxwriter engine.
            style (ExcelStyles): Object containing predefined cell formats and
                helper methods for report styling.
        """
        self.purchase_df.to_excel(writer, 
                    index=False, 
                    sheet_name="Lista de Compras",
                    startrow=3,
                    startcol=1
                    )
        workbook = writer.book
        worksheet = writer.sheets["Lista de Compras"]

        start_row = 3
        last_row = len(self.purchase_df) + start_row
        start_col = 1
        items_col = self.purchase_df.columns.get_loc("Item") + start_col
        qty_col = self.purchase_df.columns.get_loc("Quantidade") + start_col
        


        # Formataco dos titulos
        header_format = style.header
        for col_num, col_name in enumerate(self.purchase_df.columns):
            worksheet.write(start_row, col_num + start_col, col_name, header_format)

        worksheet.set_column(qty_col, qty_col, 20, workbook.add_format({"num_format": '#,##0 "und"', "align": 'center'}))
        worksheet.set_column(items_col, items_col, 20, workbook.add_format({"align": 'center'}))

        # Formatacao do corpo da tabela
        body_format = style.body

        worksheet.conditional_format(
            start_row + 1,           # primeira linha do corpo
            items_col,               # primeira coluna
            last_row,                # última linha do corpo
            qty_col,               # última coluna
            {
                "type": "no_errors",    
                "format": body_format
            }
        )

        # Escrita Relatorio
        style.report("Lista de Compra", worksheet)

    def write_sales_sheet(self, writer, style):
        """
        Write the sales report sheet ("Total Vendido") to the Excel file.

        Exports the sales DataFrame starting at a fixed position, applies
        custom header and body formatting, formats currency columns,
        adds a subtotal row with a dynamic Excel formula, and inserts
        a report title using the provided style object.

        Args:
            writer (pandas.ExcelWriter): Active Excel writer using the xlsxwriter engine.
            style (ExcelStyles): Object containing predefined cell formats and
                helper methods for report styling.
        """
        self.sales_df.to_excel(writer, 
                    index=False, 
                    sheet_name="Total Vendido",
                    startrow=3,
                    startcol=1
                    )
        workbook = writer.book
        worksheet = writer.sheets["Total Vendido"]
        
        # Rows e Cols
        start_row = 3
        start_col = 1
        last_row = start_row + len(self.sales_df)
        total_row = last_row + 1
        store_col = self.sales_df.columns.get_loc("Unidade") + start_col
        price_col = self.sales_df.columns.get_loc("Faturamento (por unidade)") + start_col


        # Formataco dos titulos
        header_format = style.header
        for col_num, col_name in enumerate(self.sales_df.columns):
            worksheet.write(start_row, col_num + start_col, col_name, header_format)

        # Formatacao do corpo da tabela
        base_body_format = style.body
        store_col_format = style.store_col
        price_col_format = style.price_col

        worksheet.conditional_format(
            start_row + 1,           # primeira linha do corpo
            store_col,               # primeira coluna
            last_row,                # última linha do corpo
            price_col,               # última coluna
            {
                "type": "no_errors",    
                "format": base_body_format
            }
        )
        worksheet.set_column(store_col, store_col, 30, store_col_format)
        worksheet.set_column(price_col, price_col, 30, price_col_format)

        # Formatacao da linha de total
        total_row_format = style.total_row
        worksheet.write(total_row, store_col, "Faturamento Total", total_row_format)
        formula = f"=SUBTOTAL(109, {xl_range(start_row + 1, price_col, last_row, price_col)})"
        worksheet.write_formula(total_row, price_col, formula, total_row_format)

        # Escrita Relatorio
        style.report("Relatório de Vendas", worksheet)

    def write_file(self, file_name):
        """
        Generate the final Excel report file.

        Creates an Excel file using the xlsxwriter engine, initializes
        the styling configuration, and writes all sheets into the same workbook.

        Args:
            file_name (str): Name of the output file (without extension).
        """
        with pd.ExcelWriter(f'{file_name}.xlsx', engine='xlsxwriter') as writer:
            styles = ExcelStyles(writer.book)
            self.write_sales_sheet(writer, styles)
            self.write_purchase_sheet(writer, styles)