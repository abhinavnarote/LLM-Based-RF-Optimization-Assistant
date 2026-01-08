#!/usr/bin/env python
# coding: utf-8

# In[4]:


import google.generativeai as genai
import os

# 1. Setup API Key
os.environ["GOOGLE_API_KEY"] = "AIzaSyDyGBuitjlr3T9bkamrSX4gn7iIDA04ZiY"
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

def analyze_rf_data(df):
    # 2. Use the current active model (Gemini 2.5 Flash)
    try:
        model = genai.GenerativeModel(
            model_name='gemini-2.5-flash',  # <--- CHANGED HERE
            system_instruction="You are a Senior RF Optimization Engineer. Be concise, technical, and data-driven."
        )

        # 3. Your Data
        csv_data=df
        #csv_data = """
        #"Cell, rsrp_dbm, rsrq_db, sinr_db, prb_util_pct, ho_success_pct, drop_rate_pct"
        #"Cell_001, -95, -10, 6, 75, 98, 0.9"
        #"Cell_002, -114, -13, 1, 92, 72, 5.4"
        #"Cell_003, -105, -12, 3, 88, 85, 2.1"
        #"Cell_004, -120, -15, 0, 95, 70, 6.2"
        #"Cell_005, -98, -9, 5, 80, 95, 1.0"
        #"""

        prompt = f"""
        Analyze the following aggregated KPI table:
        {csv_data}

        Provide:
        1) Top 5 worst-performing cells ranked by severity.
        2) Possible root causes (e.g., coverage hole, interference, congestion).
        3) Specific optimization actions for the worst cell.
        """

        response = model.generate_content(prompt)
        #print(response.text)
        return response.text

    except Exception as e:
        print(f"\nError: {e}")
        print("Tip: Run the 'Check Available Models' script below to see valid names.")

if __name__ == "__main__":
    analyze_rf_data()



# In[ ]:




