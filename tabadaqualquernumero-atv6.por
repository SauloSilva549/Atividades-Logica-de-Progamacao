programa {
    funcao inicio() {
        inteiro i = 1,v
        escreva("Digite um valor entre 1 e 10: ")
        leia(v)
        enquanto(v < 1 ou v > 10 ){
            escreva("Valor inválido! Digite um valor entre 1 e 10: ")
            leia(v)
        }
        enquanto(i <= 10){
            escreva(v, " x ",i," = ",v * i,"\n")
            i++
        }
    }
}
