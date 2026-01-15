# code to calculate roman number
def romanToInt(romanInput):
 roman = {"m":1000,"D":500,"c":100,"l":50,"x":10,"v":5,"i":1}
 resultInteger = 0
 for i in range (0,len(romanInput)-1):
    if roman[romanInput[i]] < [romanInput[i + 1]]:
      resultInteger -= [romanInput[i]]
    else : 
      resultInteger += [romanInput[i]]
 return resultInteger + [romanInput[-1]]
roman = input("input the roman num :")
print("integer equivalent :" , romanToInt(roman))
