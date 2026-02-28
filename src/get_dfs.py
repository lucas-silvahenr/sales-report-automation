from pathlib import Path
from datetime import date

from imap_tools import MailBox
from imap_tools import AND, OR, NOT, A, H, U
import pandas as pd

from src.read_json import read_json
from src.validators import df_validator
from src.exceptions import DataFrameException

class GetDfs:
    """
    Initialize the GetDfs class by loading configuration settings
    and creating the base directory structure for the current date.
    """
    def __init__(self):
        self.settings = read_json()
        self.path = self.make_dir()
    
    def make_dir(self):
        """
        Create and return a directory path based on the base directory
        defined in the settings and the current date (year/month/day).

        The directory structure is created if it does not already exist.

        Returns:
            pathlib.Path: The full path to the created directory.
        """
        base_path = self.settings.get("base_dir")
        today = date.today()
        path = Path(base_path) / str(today.year) / str(today.month) / str(today.day)
        Path(path).mkdir(parents=True, exist_ok=True)
        return (path)
    
    def download_att(self):
        """
        Download email attachments that match specific subject and sender
        criteria and save them as Excel files in the current directory path.

        Attachments are filtered by subject and authorized sender emails
        defined in the configuration settings.
        """
        emails = self.settings.get("emails")
        with MailBox('imap.gmail.com').login(self.settings["your_email"], self.settings["key"]) as mailbox:
            subject_criteria = AND(subject="Planilha loja unidade")
            from_criteria = OR(from_=[email for email in emails])
            final_criteria = AND(subject_criteria, from_criteria)
            for msg in mailbox.fetch(criteria=final_criteria):
                for att in msg.attachments:
                    name = f'{msg.subject[14:21].capitalize()}{msg.subject[21:]}'
                    with open(rf'{self.path}\{name}.xlsx', 'wb') as f:
                        f.write(att.payload)
    
    def make_sales_df(self):
        """
        Generate a sales summary DataFrame by processing Excel files
        in the current directory.

        For each file, validates the "Vendas" sheet structure and computes
        the total sales amount per unit. Files with invalid structure are skipped.

        Returns:
            pandas.DataFrame: A DataFrame containing total revenue per unit.
        """
        total = 0
        expected_cols = ["unidade", "faturamento (por unidade)"]
        sales_dict = {key.capitalize(): [] for key in expected_cols}
        for arquivo in Path(self.path).iterdir():
            if arquivo.suffix == ".xlsx":
                df = pd.read_excel(fr'{self.path}\{arquivo.name}', sheet_name="Vendas")
                try:
                    df_validator(['Produto', 'Quantidade', 'Valor Unitario', 'Valor Total'], df)
                except DataFrameException as e:
                    print("PLANILHA: ", arquivo.name)
                    print(e, "\n")
                    continue
                total = int(df["Valor Total"].sum())
                sales_dict["Unidade"].append(arquivo.name[:-5])
                sales_dict["Faturamento (por unidade)"].append(total)

        sales_df = pd.DataFrame(sales_dict)
        return (sales_df)

    def make_purchase_df(self):
        """
        Generate a consolidated purchase DataFrame by processing Excel files
        in the current directory.

        For each file, validates the "Pedidos" sheet structure, extracts
        relevant columns, and aggregates the total quantity purchased per item.
        Files with invalid structure are skipped.

        Returns:
            pandas.DataFrame: A grouped DataFrame containing total quantity per item.
        """
        dfs = []
        expected_cols = ["item", "quantidade"]
        for arquivo in Path(self.path).iterdir():
            if arquivo.suffix == ".xlsx":
                df = pd.read_excel(arquivo, sheet_name="Pedidos")
                try:
                    df_validator(expected_cols, df)
                except DataFrameException as e:
                    print("PLANILHA: ", arquivo.name)
                    print(e)
                    continue
                dfs.append(df[["Item", "Quantidade"]])

        if not dfs:
            return pd.pd.DataFrame(columns=["Item", "Quantidade"])
        raw_purchase_df = pd.concat(dfs, ignore_index=True)
        grouped_purchase_df = (
            raw_purchase_df
            .groupby("Item", as_index=False)["Quantidade"]
            .sum()
        )
        return (grouped_purchase_df)