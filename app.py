import streamlit as st
import pandas as pd
from combiner_engine import combine_dataframes, validate_columns, export_to_excel

# 1. Page Configuration
st.set_page_config(page_title="Nokia Excel Combiner", page_icon="📊", layout="wide")

# 2. Main Title and Subtitle
st.title("📊 Excel Sheet Combiner")
st.write("Upload multiple Excel files or sheets with compatible structures to validate, merge, and export them.")
# 3. File Uploader Component
uploaded_files = st.file_uploader(
    "Drop or upload your Excel files here",
    type=["xlsx"],
    accept_multiple_files=True
)
# 4. If the user has uploaded files:
if uploaded_files:
    st.info(f"📁 {len(uploaded_files)} file(s) uploaded successfully.")
    
    # Read each uploaded file into our dictionary: {filename: dataframe}
    dfs_dict = {}
    for file in uploaded_files:
        dfs_dict[file.name] = pd.read_excel(file)
    # 5. Schema Validation
    is_valid, warnings = validate_columns(dfs_dict)
    
    if not is_valid:
        st.warning("⚠️ Column Structure Warning: Some files have mismatched column names.")
        for warning in warnings:
            st.caption(f"- {warning}")

        # Smart Column Alignment Resolver
        with st.expander("🛠️ Resolve Column Mismatches (Column Mapper)", expanded=True):
            st.write("Match columns that represent the same data under different names:")
            
            first_file = list(dfs_dict.keys())[0]
            reference_cols = list(dfs_dict[first_file].columns)

            for filename, df in dfs_dict.items():
                current_cols = set(df.columns)
                missing = [c for c in reference_cols if c not in current_cols]
                extra = [c for c in df.columns if c not in reference_cols]

                if missing and extra:
                    for m_col in missing:
                        # Auto-suggest match if names are similar (e.g. State in State_Name)
                        suggested = next((e for e in extra if m_col.lower() in e.lower() or e.lower() in m_col.lower()), None)
                        options = ["(Skip / Leave Empty)"] + extra
                        default_idx = options.index(suggested) if suggested in options else 0

                        chosen = st.selectbox(
                            f"Map target column '{m_col}' in {filename} from:",
                            options=options,
                            index=default_idx,
                            key=f"{filename}_{m_col}"
                        )
                        if chosen != "(Skip / Leave Empty)":
                            dfs_dict[filename] = dfs_dict[filename].rename(columns={chosen: m_col})
    else:
        st.success("✅ All files have identical column structures!")    

        # 6. Combine DataFrames
    combined_df = combine_dataframes(dfs_dict)

    # Add a clean 1-based Serial Number column as the very first column
    combined_df.insert(0, "Sr_No", range(1, len(combined_df) + 1))

    # 7. Preview the Combined Table (hide_index=True removes the 0-based index)
    st.subheader(f"📋 Combined Data Preview ({len(combined_df)} Total Rows)")
    st.dataframe(combined_df, hide_index=True)
        # 8. Export to In-Memory Excel
    excel_file = export_to_excel(combined_df)

    # 9. Download Button
    st.download_button(
        label="📥 Download Consolidated Excel File",
        data=excel_file,
        file_name="Consolidated_Report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )