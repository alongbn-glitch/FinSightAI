import json
from typing import Type, Dict, Any

import pandas as pd
from pydantic import BaseModel, Field
from crewai.tools import BaseTool


class LoadExcelInput(BaseModel):
    file_path: str = Field(..., description="Path to the restaurant Excel (.xlsx) file")


class LoadRestaurantExcelTool(BaseTool):
    name: str = "load_restaurant_excel"
    description: str = (
        "Loads a restaurant financial Excel workbook and returns compact JSON: "
        "assumptions, yearly P&L summary, key monthly trends, last 12 months KPIs, "
        "last 12 months cashflow, and balance sheet snapshots."
    )
    args_schema: Type[BaseModel] = LoadExcelInput

    def _run(self, file_path: str) -> str:
        sheets = pd.read_excel(file_path, sheet_name=None)

        def clean_dates(df: pd.DataFrame) -> pd.DataFrame:
            df = df.copy()
            for c in df.columns:
                if pd.api.types.is_datetime64_any_dtype(df[c]):
                    df[c] = df[c].dt.strftime("%Y-%m-%d")
            return df

        out: Dict[str, Any] = {}

        if "Assumptions" in sheets:
            a = clean_dates(sheets["Assumptions"])
            out["assumptions"] = dict(zip(a["Assumption"], a["Value"]))

        if "P&L Yearly" in sheets:
            y = clean_dates(sheets["P&L Yearly"])
            out["pl_yearly"] = y.to_dict(orient="records")

        if "P&L Monthly" in sheets:
            m = clean_dates(sheets["P&L Monthly"])
            key_cols = [
                "MonthName", "Total sales", "Total COGS", "Gross profit",
                "Total labor", "Total OPEX", "EBITDA", "Net income",
                "Covers/day", "Avg check"
            ]
            key_cols = [c for c in key_cols if c in m.columns]
            out["pl_monthly_key"] = m[key_cols].to_dict(orient="records")

        if "KPIs" in sheets:
            k = clean_dates(sheets["KPIs"])
            out["kpis_last_12m"] = k.tail(12).to_dict(orient="records")

        if "Cash Flow" in sheets:
            cf = clean_dates(sheets["Cash Flow"])
            out["cashflow_last_12m"] = cf.tail(12).to_dict(orient="records")

        if "Balance Sheet" in sheets:
            bs = clean_dates(sheets["Balance Sheet"])
            out["balance_sheet"] = bs.to_dict(orient="records")

        return json.dumps(out, ensure_ascii=False)

