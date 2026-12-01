"""Unduh dan ekstrak data penjualan ritel bulanan U.S. Census Bureau MRTS (NAICS 444)."""

from __future__ import annotations

import io
from pathlib import Path
import openpyxl
import pandas as pd
import requests

CENSUS_URL = "https://www.census.gov/retail/mrts/www/mrtssales92-present.xls"
TARGET_CATEGORY = "Building mat. and garden equip. and supplies dealers"
MONTH_MAP = {
    "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6,
    "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12,
}


def download_and_extract(
    output_dir: Path | None = None,
    start_year: int = 2010,
    end_year: int = 2026,
    exclude_preliminary: bool = True,
) -> Path:
    """Unduh file MRTS resmi dan simpan seri bulanan NAICS 444 ke format CSV."""
    if output_dir is None:
        output_dir = Path(__file__).resolve().parent
    output_dir.mkdir(parents=True, exist_ok=True)

    raw_path = output_dir / "mrtssales92-present.xls"
    resp = requests.get(CENSUS_URL, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
    resp.raise_for_status()
    raw_path.write_bytes(resp.content)

    wb = openpyxl.load_workbook(io.BytesIO(resp.content), data_only=True)
    records: list[tuple[pd.Timestamp, int, int, float]] = []

    for yr in range(start_year, end_year + 1):
        sheet_name = str(yr)
        if sheet_name not in wb.sheetnames:
            continue
        rows = list(wb[sheet_name].iter_rows(values_only=True))
        hdr_idx = next(
            i for i, rw in enumerate(rows[:10]) if rw[2] and "Jan" in str(rw[2])
        )
        hdr_row = rows[hdr_idx]

        in_nsa = False
        for rw in rows[hdr_idx + 1 :]:
            kind = str(rw[1]).strip() if rw[1] else ""
            if kind == "NOT ADJUSTED":
                in_nsa = True
                continue
            if kind == "ADJUSTED(2)":
                break
            if in_nsa and kind == TARGET_CATEGORY:
                for col_i in range(2, len(hdr_row)):
                    col_hdr = str(hdr_row[col_i] or "").strip()
                    if not col_hdr or "CUM" in col_hdr:
                        continue
                    if exclude_preliminary and "(p)" in col_hdr:
                        continue
                    m_abbr = col_hdr[:3]
                    if m_abbr not in MONTH_MAP:
                        continue
                    val = rw[col_i]
                    if val is None or str(val).strip() in ("", "(S)", "(NA)"):
                        continue
                    month_num = MONTH_MAP[m_abbr]
                    records.append(
                        (pd.Timestamp(yr, month_num, 1), yr, month_num, float(val))
                    )
                break

    df = (
        pd.DataFrame(records, columns=["date", "year", "month", "sales_musd"])
        .sort_values("date")
        .reset_index(drop=True)
    )
    csv_path = output_dir / "us_building_materials_retail_sales_2010_2026.csv"
    df.to_csv(csv_path, index=False)
    return csv_path


if __name__ == "__main__":
    out = download_and_extract()
    df_out = pd.read_csv(out)
    print(f"Tersimpan: {out} ({len(df_out)} baris, {df_out['date'].min()} s.d. {df_out['date'].max()})")
