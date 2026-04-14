def sort_trends_by_heat_increase(trends):
    """按热度涨幅排序"""
    return sorted(trends, key=lambda x: (float(x.get("heat_1h_increase", 0)) if x.get("heat_1h_increase") is not None else 0, float(x.get("heat_current", 0)) if x.get("heat_current") is not None else 0), reverse=True)

def sort_trends_by_absolute_heat(trends):
    """按绝对热度排序"""
    return sorted(trends, key=lambda x: float(x.get("heat_current", 0)) if x.get("heat_current") is not None else 0, reverse=True)