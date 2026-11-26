def maior (a ,b ,c):
   if a > b and a > c:
        return " o maior é o A"
   if b > a and b > c:
       return " o maior é o B"
   if c > a and c > b:
        return "o maior é o C"
a = int(input("Qual o número A: "))
b = int(input("Qual o número B: "))
c = int(input("Qual o número C: "))
print(maior(a,b,c))