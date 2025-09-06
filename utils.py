# @title utils
# menvgValidate data
def validate_data(nilai, dari, ke):
  validity = "valid"
  if dari == "k" and nilai < 0:
    validity = "tidak valid"
  if ke != "c" and ke != "k" and ke != "f":
    validity = "not valid"
  if dari != "c" and dari != "k" and dari != "f":
    validity = "not valid"
  if dari == ke:
    validity = "not valid"
  return validity

def Convert(nilai, dari, ke):
  if dari == "c":
    if ke == "f":
      Res = CF(nilai)
      return Res

    elif ke == "k":
      Res = CK(nilai)
      return Res

  if dari == "f":
    if ke == "c":
      Res = FC(nilai)
      return Res

    elif ke == "k":
      Res = FK(nilai)
      return Res

  if dari == "k":
    if ke == "c":
      Res = KC(nilai)
      return Res

    elif ke == "f":
      Res = KF(nilai)
      return Res


def CF(Celsius):
  Fahrenheit = (Celsius*9/5)+32
  return Fahrenheit

def CK(Celsius):
  Kelvin = Celsius + 273.15
  return Kelvin

def FC(Fahrenheit):
  Celsius = (Fahrenheit-32)*5/9
  return Celsius

def FK(Fahrenheit):
  Kelvin = (Fahrenheit-32)*5/9 + 273.15
  return Kelvin

def KC(Kelvin):
  Celsius = Kelvin - 273.15
  return Celsius

def KF(Kelvin):
  Fahrenheit = (Kelvin-273.15)*9/5 + 32
  return Fahrenheit