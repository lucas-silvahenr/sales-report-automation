# styles.py

from datetime import date

class ExcelStyles:
    """
    Initialize predefined Excel cell formats used for report generation.

    Creates and stores reusable formatting styles such as headers,
    body cells, total rows, and specific column formats using the
    provided workbook instance.

    Args:
        workbook (xlsxwriter.Workbook): The workbook object used to
            create and register cell formats.
    """
    def __init__(self, workbook):
        self.workbook = workbook
        self.header = self.workbook.add_format({
            "bold": True, 
            "font_size": 14,
            "font_color": "white",
            "bg_color": "#355269",
            "align": 'center'
        })
        self.report_format = self.workbook.add_format({
            "bold": True,
            "italic": True,
            "font_size": 22,
            "font_name": "Arial", 
            "bg_color": "#38844d",
            "valign": "vcenter"
        })
        self.total_row = self.workbook.add_format({
            "bold": True, 
            "font_size": 12,
            "font_name": "Arial",
            "font_color": "white",
            "bg_color": "#355269",
            "num_format": 'R$ #,##0.00'
        })
        self.body = self.workbook.add_format({
            "bg_color": "#b3cac7",
            "border": 1,
            "font_name": "Arial",
            "font_size": 12,
            "border": 1
        })
        self.store_col = self.workbook.add_format({
            "font_size": 12,
            "font_name": "Arial",
            "align": "center"
        })
        self.price_col = self.workbook.add_format({
            "font_size": 12,
            "font_name": "Arial",
            "num_format": "R$ #,##0.00"
        })


    def report(self, name, worksheet):
        """
        Write the report title section at the top of a worksheet.

        Merges the first row across a predefined range, inserts the report
        name along with the current date, and applies the report title format.

        Args:
            name (str): The report title to be displayed.
            worksheet (xlsxwriter.Worksheet): The worksheet where the
                title will be written.
        """
        today = date.today()
        formatted_date = today.strftime("%d/%m/%Y")
        worksheet.merge_range("A1:J1", f'{name} ({formatted_date})')
        worksheet.set_row(0, 45, self.report_format)

