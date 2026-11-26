programa {
    funcao inicio() {
        cadeia nome [5], n2
        logico achou = falso
        para(inteiro i = 0; i <= 4; i++){
            escreva("Digite os nomes do vetor: ")
            leia(nome [i])
        }
        escreva("Digite o nome que deseja: ")
        leia(n2)
        para(inteiro i = 0; i <= 4; i++){
            se(nome[i] == n2){
                achou = verdadeiro
             }
            }
            se(achou){
                escreva("ACHEI !!!")
            }
            senao{
                escreva("NÃO ACHEI ...")
            }
        }
    }
