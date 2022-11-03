import numpy as np
def calculate_cbam_tax(product_emissions_t, eu_ets_price, origin_carbon_price, import_volume):
    net_price = max(0, eu_ets_price - origin_carbon_price)
    tax_per_unit = product_emissions_t * net_price
    total_tax = tax_per_unit * import_volume
    pct_impact = tax_per_unit / max(1, eu_ets_price * product_emissions_t) * 100
    return {"tax_per_unit": round(tax_per_unit, 2), "total_tax": round(total_tax, 0), "effective_rate": round(pct_impact, 1), "net_carbon_price_gap": round(net_price, 2)}
if __name__=="__main__":
    print(calculate_cbam_tax(2.5, 90, 15, 10000))
