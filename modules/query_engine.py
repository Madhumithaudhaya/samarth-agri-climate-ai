
def compare_rain(df, s1, s2, n):
    data = df[df["state"].isin([s1, s2])].groupby(["state","year"])["rainfall"].mean().tail(n)
    return data, "IMD Rainfall Dataset"

def top_crops(df, state, crop_type, n):
    data = df[(df["state"]==state) & (df["crop"]==crop_type)].groupby("district")["production"].sum().nlargest(n)
    return data, "Agri Crop Production Dataset"
