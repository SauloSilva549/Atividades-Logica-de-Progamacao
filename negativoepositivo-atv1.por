programa {
    funcao inicio() {
       inteiro x = 1, n, s = 0, j = 0
       enquanto(x <= 5){
        escreva("Digite o número: ")
        leia(n)
        x++
        se(n > 0 ){
            s = s + n
        }
        senao{
            j = j + 1
        }
       }
       escreva("a soma dos números positivos é: ",s,"\n")
       escreva("temos ",j," números negativos","\n")
    }
}
