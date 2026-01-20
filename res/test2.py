try:
    import pandas as pd
    pd.read_excel(r"C:\zip\EXP_MULTI_641774_697d6b4f-cb29-48c6-8924-14bd8e78ad94_20250826013859\1.xlsx")
except Exception as e:
    print("该文件可能已加密")