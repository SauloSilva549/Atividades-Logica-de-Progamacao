##  código que serve para dizer quais são os números positivos e negativos, assim, mostrar quantos negativos tem e a soma dos positivos ##
programa {
    funcao inicio() {
        inteiro q = 0,i,sm = 0,n
        para( i = 1;i <= 5;i++){
        escreva("Digite os números: ")
        leia(n)
        se(n > 0){
            sm = sm + n
        }
        senao{
            q = q + 1
        }
        }
        escreva("A soma dos números positivos é: ",sm,"\n")
        escreva("TEMOS ",q," NÚMEROS NEGATIVOS")
    }
}
