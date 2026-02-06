import math

def mean(data):
    """Mengembalikan rata-rata (mean) dari data list."""
    if len(data) == 0:
        return 0
    return sum(data) / len(data)

def var(data):
    """Mengembalikan variansi dari data list."""
    if len(data) == 0:
        return 0
    mu = mean(data)
    # Rumus: sigma((xi - mean)^2) / n
    jumlah_kuadrat_selisih = sum((x - mu) ** 2 for x in data)
    return jumlah_kuadrat_selisih / len(data)

def std(data):
    """Mengembalikan standar deviasi (akar kuadrat dari variansi)."""
    return math.sqrt(var(data))

def median(data):
    """Mengembalikan nilai median dari data list."""
    if len(data) == 0:
        return 0
    
    # Sortir data terlebih dahulu
    data_sorted = sorted(data)
    n = len(data_sorted)
    
    if n % 2 == 1:
        # Ganjil: ambil nilai tengah
        return data_sorted[n // 2]
    else:
        # Genap: rata-rata dua nilai tengah
        tengah1 = data_sorted[(n // 2) - 1]
        tengah2 = data_sorted[n // 2]
        return (tengah1 + tengah2) / 2