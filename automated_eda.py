"""Create automated EDA reports for sales_data.csv."""

from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from packaging.version import Version


REQUIRED_VERSIONS = {
    "pandas": ("pandas", "2.0.0"),
    "ydata-profiling": ("ydata-profiling", "4.6.0"),
    "sweetviz": ("sweetviz", "2.3.0"),
}


def verify_library_versions() -> bool:
    """Print installed versions and return whether all minimums are met."""
    all_versions_ok = True

    for package_name, (distribution_name, minimum_version) in REQUIRED_VERSIONS.items():
        try:
            installed_version = version(distribution_name)
        except PackageNotFoundError:
            print(f"Missing required library: {package_name} >= {minimum_version}")
            all_versions_ok = False
            continue

        if Version(installed_version) < Version(minimum_version):
            print(
                f"{package_name} {installed_version} is too old; "
                f"install version >= {minimum_version}."
            )
            all_versions_ok = False
        else:
            print(f"Verified {package_name} {installed_version}.")

    return all_versions_ok


def main() -> None:
    """Load sales data and write YData Profiling and Sweetviz HTML reports."""
    if not verify_library_versions():
        print(
            'Install/update packages with: python -m pip install '
            '"pandas>=2.0.0" "ydata-profiling>=4.6.0" "sweetviz>=2.3.0"'
        )
        return

    # Import report libraries only after confirming their installed versions.
    import pandas as pd
    import sweetviz as sv
    from ydata_profiling import ProfileReport

    data_path = Path("sales_data.csv")

    try:
        data = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Dataset not found: {data_path.resolve()}")
        return
    except (OSError, ValueError) as error:
        print(f"Could not load {data_path}: {error}")
        return

    print(f"Loaded {len(data):,} rows and {len(data.columns)} columns from {data_path}.")

    try:
        profile = ProfileReport(
            data,
            title="Sales Data EDA Report",
            minimal=True,
        )
        profile.to_file("ydata_report.html")
        print("YData Profiling report saved as ydata_report.html.")
    except Exception as error:
        print(f"Could not create the YData Profiling report: {error}")
        return

    if "revenue" not in data.columns:
        print("Cannot create Sweetviz report: the 'revenue' column is missing.")
        return

    # Revenue is missing when price is missing; Sweetviz target analysis needs
    # target values, so use rows where revenue is available for this report.
    sweetviz_data = data.dropna(subset=["revenue"])
    if sweetviz_data.empty:
        print("Cannot create Sweetviz report: no non-missing revenue values found.")
        return

    try:
        report = sv.analyze(sweetviz_data, target_feat="revenue")
        report.show_html("sweetviz_report.html", open_browser=False)
        print(
            "Sweetviz report saved as sweetviz_report.html "
            f"({len(sweetviz_data):,} rows with known revenue)."
        )
    except Exception as error:
        print(f"Could not create the Sweetviz report: {error}")
        return

    print("Automated EDA completed successfully.")


if __name__ == "__main__":
    main()
