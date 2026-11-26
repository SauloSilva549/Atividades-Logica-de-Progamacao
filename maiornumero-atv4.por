programa {
    funcao inicio() {
        inteiro i = 1, n, maior = 0, menor = 0
        real soma = 0.0
        enquanto( i <= 10){
            escreva("Digite o ", i, " número: ")
            leia(n)
            soma = soma + n 
            se (i == 1){
                maior = n
                menor = n
            } senao {
                se (n > maior){
                    maior = n
                }
                se (n < menor){
                    menor = n
                }
            }
            i++
        }
        escreva("Média: ", soma /10, "\n")
        escreva("Maior: ", maior, "\n")
        escreva("Menor: ", menor, "\n")
    }
}
