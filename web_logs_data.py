import pandas as pd
import glob
import os
import logging

def web_data(mode: str = None, file_count: int = -1, folder: str = "/DMML/web_logs") -> pd.DataFrame | None:
    """
    Reads web log data from local CSV files.

    Parameters:
        mode:
            "latest" → only the most recent file
            "batch" → last `file_count` files (if -1, take all)
            None → prompts user for choice
        file_count:
            Number of recent files to include (ignored if mode="latest")
        folder:
            Directory where 'Web_log_*.csv' files are stored
    """
    try:
        # If mode is not provided, ask user interactively
        if mode is None:
            choice = input("Select mode: (1) Latest [default]  (2) Batch: ").strip()
            if choice == "2":
                mode = "batch"
                file_count_input = input("Enter number of latest files (-1 for all): ").strip()
                file_count = int(file_count_input) if file_count_input else -1
            else:
                mode = "latest"

        logging.info(f"Initiating data acquisition from Web Logs source. Mode: {mode}")

        # Search for matching files
        search_path = os.path.join(folder, "Web_log_*.csv")
        files = glob.glob(search_path)

        if not files:
            logging.error(f"No web log files found in '{folder}'.")
            return None

        # Sort files by timestamp in filename (descending)
        files.sort(reverse=True)

        # Select files based on mode
        if mode == "latest":
            selected_files = [files[0]]
        elif mode == "batch":
            selected_files = files if file_count == -1 else files[:file_count]
        else:
            logging.error("Invalid mode. Choose 'latest' or 'batch'.")
            return None

        logging.info(f"Selected files for ingestion: {selected_files}")

        # Combine all selected CSV files
        df_list = [pd.read_csv(f) for f in selected_files]
        dfw = pd.concat(df_list, ignore_index=True)

        # Drop duplicate CustomerID rows if needed
        if "CustomerID" in dfw.columns:
            dfw = dfw.drop_duplicates(subset=["CustomerID"])
            logging.info(f"Removed duplicates. Final row count: {len(dfw)}")

        logging.info(f"Acquisition successful. Ingested {len(dfw)} records from Web Logs.")
        return dfw

    except Exception as e:
        logging.error(f"An error occurred during Web Logs ingestion: {e}")
        return None
