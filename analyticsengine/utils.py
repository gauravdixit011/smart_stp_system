import pandas as pd

def calculate_average_flow(queryset):

    df = pd.DataFrame(list(
        queryset.values()
    ))

    return df['treated_flow'].mean()