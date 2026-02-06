import math

def luas(alas, tinggi):
    """Mengembalikan luas segitiga siku-siku."""
    return 0.5 * alas * tinggi

def keliling(alas, tinggi):
    """Mengembalikan keliling segitiga siku-siku."""
    sisi_miring = math.sqrt((alas ** 2) + (tinggi ** 2))
    return alas + tinggi + sisi_miring