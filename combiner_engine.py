import pandas as pd
import io

def combine_dataframes(dfs_dict):
    tagged_dfs=[]
    for filename,df in dfs_dict.items():
        df_copy=df.copy()
        df_copy["Source_File"]=filename

        tagged_dfs.append(df_copy)
    combined_df=pd.concat(tagged_dfs,ignore_index=True)
    return combined_df
def validate_columns(dfs_dict):
    if len(dfs_dict) <= 1:
        return True, []

    filenames = list(dfs_dict.keys())
    first_file = filenames[0]
    reference_cols = set(dfs_dict[first_file].columns)

    warnings = []

    for filename, df in dfs_dict.items():
        current_cols = set(df.columns)
        if current_cols != reference_cols:
            missing = reference_cols - current_cols
            extra = current_cols - reference_cols
            
            if missing:
                warnings.append(f"'{filename}' is missing columns: {list(missing)}")
            if extra:
                warnings.append(f"'{filename}' has unexpected extra columns: {list(extra)}")

    is_valid = len(warnings) == 0
    return is_valid, warnings
def export_to_excel(df):
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Combined_Data")
    buffer.seek(0)
    return buffer
