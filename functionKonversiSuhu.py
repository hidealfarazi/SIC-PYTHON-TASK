from utils import (
    Convert, validate_data
)


print("=== KONVERSI SUHU ===")
nilai = int(input("Masukkan nilai suhu: "))
dari = input("dari satuan (c/f/k): ")
ke = input("ke satuan (c/f/k): ")


# Validate data
validity = "check"
validity = validate_data(nilai, dari, ke)

if validity == "valid":
  hasil = Convert(nilai, dari, ke)
  print(f"Hasilnya konversi: {nilai}{dari} = {hasil}{ke}")
else:
  print("input data not valid")

