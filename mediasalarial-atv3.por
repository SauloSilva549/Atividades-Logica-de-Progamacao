programa {
    funcao inicio() {
        inteiro qtd, i = 1
        cadeia nome
        real salario, soma = 0.0, maior = 0.0, menor = 0.0
        escreva("Quantidade de funcionários: ")
        leia(qtd)
        enquanto (i <= qtd){
            escreva("Nome do funcionário", i , ":")
            leia(nome)
            escreva("Salário: ")
            leia(salario)
            soma = soma + salario
            se(i == 1){
                maior = salario
                menor = salario
            } 
            senao {
                se(salario > maior){
                    maior = salario
                }
                se (salario < menor){
                    menor = salario
                }
            }
        i++
        }
    escreva("Média salarial: ",soma / qtd, "\n")
    escreva("Maior salário: ", maior, "\n")
    escreva("Menor salário: ", menor, "\n")
    }
}
