import pandas as pd

DEFAULT_RATES = {
    'partner': 975,
    'associate': 575,
    'staff_attorney': 260,
    'vendor': 145,
}

def load_phase_plan(path='data/sample_phase_plan.csv'):
    return pd.read_csv(path)

def calculate_hourly_cost(plan: pd.DataFrame, rates: dict) -> pd.DataFrame:
    df = plan.copy()
    df['hourly_cost'] = (
        df['partner_hours'] * rates['partner'] +
        df['associate_hours'] * rates['associate'] +
        df['staff_attorney_hours'] * rates['staff_attorney'] +
        df['vendor_hours'] * rates['vendor']
    )
    return df

def scenario_summary(plan: pd.DataFrame, rates: dict, fee_discount: float, cap_amount: float | None):
    df = calculate_hourly_cost(plan, rates)
    hourly_total = float(df['hourly_cost'].sum())
    blended_total = round(hourly_total * (1 - fee_discount), 2)
    capped_total = min(blended_total, cap_amount) if cap_amount else blended_total
    return {
        'hourly_total': round(hourly_total, 2),
        'blended_total': blended_total,
        'capped_total': round(capped_total, 2),
        'estimated_savings': round(hourly_total - capped_total, 2)
    }
