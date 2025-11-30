
from energy_analyzer import (
    load_energy_data,
    compute_total_energy,
    compute_average_daily_energy,
    find_peak_day,
    estimate_monthly_bill,
)


def get_float_input(prompt, default=None):
    """
    Get a float value from user with optional default.
    """
    while True:
        text = input(prompt).strip()
        if text == "" and default is not None:
            return default
        try:
            value = float(text)
            if value < 0:
                print("Please enter a non-negative value.")
                continue
            return value
        except ValueError:
            print("Invalid number, try again.")


def main():
    print("===============================================")
    print("     HOME ENERGY CONSUMPTION ANALYZER ⚡       ")
    print("===============================================\n")

    csv_path = input(
        "Enter path to CSV file [press Enter for 'sample_data.csv']: "
    ).strip()
    if csv_path == "":
        csv_path = "sample_data.csv"

    print("\nLoading data from:", csv_path)
    records = load_energy_data(csv_path)

    if not records:
        print("No valid data found. Please check the CSV file format.")
        return

    total_kwh = compute_total_energy(records)
    avg_daily_kwh = compute_average_daily_energy(records)
    peak_day_record = find_peak_day(records)

    print("\nBasic analysis for {} days:".format(len(records)))
    print("  • Total energy used   : {:.2f} kWh".format(total_kwh))
    print("  • Average per day     : {:.2f} kWh/day".format(avg_daily_kwh))

    if peak_day_record is not None:
        print(
            "  • Highest usage day   : {} ({:.2f} kWh)".format(
                peak_day_record["date"], peak_day_record["energy_kwh"]
            )
        )

    print("\nNow let's estimate your bill.")
    tariff = get_float_input(
        "Enter your electricity tariff (₹ per kWh) [e.g. 8]: ", default=8.0
    )

    estimated_bill = estimate_monthly_bill(total_kwh, tariff)
    print("\n========== ESTIMATED BILL ==========")
    print("Total energy (kWh) : {:.2f}".format(total_kwh))
    print("Tariff (₹/kWh)     : {:.2f}".format(tariff))
    print("Estimated bill     : ₹{:.2f}".format(estimated_bill))
    print("====================================\n")

    print("Notes:")
    print("- This assumes the CSV covers one full billing period.")
    print("- Actual bills may differ due to fixed charges, taxes, slabs, etc.")
    print("\nThank you for using the Home Energy Analyzer ⚡")


if __name__ == "__main__":
    main()
