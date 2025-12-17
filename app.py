import streamlit as st
import pandas as pd
import json

def convert_json_to_csv(json_file):
    try:
        data = json.load(json_file)
        # If data is a list, use it directly; if it's a dict, wrap it in a list
        if isinstance(data, list):
            df = pd.DataFrame(data)
        else:
            df = pd.DataFrame([data])
        return df
    except Exception as e:
        st.error(f"Error converting JSON to CSV: {e}")
        return None

def main():
    st.title("JSON to CSV Converter")

    st.sidebar.header("Upload JSON File")
    uploaded_file = st.sidebar.file_uploader("Choose a JSON file", type="json")

    if uploaded_file is not None:
        st.sidebar.success("File uploaded successfully!")

        # Convert JSON to CSV
        df = convert_json_to_csv(uploaded_file)

        if df is not None:
            st.subheader("Preview of JSON Data")
            st.write(df)

            # Convert DataFrame to CSV
            csv_data = df.to_csv(index=False).encode('utf-8')

            # Download button for CSV
            st.download_button(
                label="Download CSV",
                data=csv_data,
                file_name="converted_file.csv",
                mime="text/csv"
            )

if __name__ == "__main__":
    main()