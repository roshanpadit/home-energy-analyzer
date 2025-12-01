
import csv
from datetime import datetime


def load_energy_data(csv_path):
    """
    Load energy data from a CSV file.
    yeah chota data hi rehan chaiye 
    Expected columns:
        date        -> string, e.g. '2025-11-01'
        energy_kwh  -> float, daily energy in kWh
    """
    records = []

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                date_obj = datetime.strptime(row["date"], "%Y-%m-%d").date()
                energy = float(row["energy_kwh"])
                records.append({"date": date_obj, "energy_kwh": energy})
            except (ValueError, KeyError):
                # Skip invalid rows (jaddu)
                continue

    return records


def compute_total_energy(records):
    return sum(r["energy_kwh"] for r in records)


def compute_average_daily_energy(records):
    if not records:
        return 0.0
    return compute_total_energy(records) / len(records)


def find_peak_day(records):
    """
    Returns the record with the highest daily energy.
    If no data, returns None.
    """
    if not records:
        return None
    return max(records, key=lambda r: r["energy_kwh"])


def estimate_monthly_bill(total_kwh, tariff_rs_per_kwh):
    """
    Simple bill = total_kwh * tariff.
    """
    return total_kwh * tariff_rs_per_kwh
