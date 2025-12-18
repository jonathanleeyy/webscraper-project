from datetime import datetime

from config.sources import SOURCES
from utils.logger import setup_logger
from exporters.outputs import export_csv_excel, export_sqlite

# IMPORTANT:
# Import scrapers package so that scrapers/__init__.py runs,
# which imports individual scraper modules and registers them.
import scrapers  # noqa: F401

from scrapers.registry import SCRAPERS


def run() -> None:
    logger = setup_logger()
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S")

    logger.info("Run ID: %s", run_id)
    logger.info("Starting run with %d sources", len(SOURCES))

    for src in SOURCES:
        logger.info("Running source: %s (%s)", src.name, src.type)

        try:
            # 1) Find scraper for this source
            scraper = SCRAPERS.get(src.name)
            if scraper is None:
                logger.error(
                    "No scraper registered for source '%s'. "
                    "Did you forget to add @register('%s') or import the module in scrapers/__init__.py?",
                    src.name,
                    src.name,
                )
                continue

            # 2) Collect data
            df = scraper(src)

            # Add run traceability metadata
            df["run_id"] = run_id
            df["collected_at"] = datetime.now().isoformat(timespec="seconds")
            df["source_name"] = src.name
            df["source_url"] = src.url

            # 3) Basic sanity checks
            logger.info(
                "Collected %d rows, %d cols for %s",
                len(df),
                len(df.columns),
                src.name,
            )

            # Optional schema validation if you added expected_cols to Source
            if hasattr(src, "expected_cols") and src.expected_cols:
                missing = [c for c in src.expected_cols if c not in df.columns]
                if missing:
                    logger.error(
                        "Schema mismatch for %s. Missing columns: %s. Got columns: %s",
                        src.name,
                        missing,
                        list(df.columns),
                    )
                    continue

            # 4) Export
            csv_path, xlsx_path = export_csv_excel(df, src.name)
            db_path = export_sqlite(
                df,
                db_name="research_data.db",
                table_name=src.table_name,
                mode="replace",  # change to "append" if you want to accumulate over time
            )

            logger.info("Exported %s -> CSV: %s", src.name, csv_path)
            logger.info("Exported %s -> Excel: %s", src.name, xlsx_path)
            logger.info(
                "Exported %s -> SQLite DB: %s (table=%s)",
                src.name,
                db_path,
                src.table_name,
            )

        except Exception as e:
            logger.exception("FAILED source %s: %s", src.name, e)

    logger.info("Run complete.")


if __name__ == "__main__":
    run()

