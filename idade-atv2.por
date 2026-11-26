programa {
    funcao inicio() {
      inteiro idade, cont20 =  0, cont170 = 0, soma_id170 = 0
      real altura, soma_alt20 = 0.0
      caracter resp = 'S'
      
      enquanto (resp == 'S' ou resp == 'S')
      {
        escreva("Idade: ")
        leia(idade)
        escreva("Altura (ex : 1.75): ")
        leia(altura)
        se (idade > 20)
        {
            soma_alt20 = soma_alt20 + altura
            cont20 = cont20 + 1
        }
        se (altura < 1.70)
        {
            soma_id170 = cont170 + idade
            cont170 = cont170 + 1
        }
        escreva("Continuar? (S/N): ")
        leia(resp)
        escreva("\n")
      
      escreva("=== RESULTADOS ===\n")
      se (cont20 > 0)
      {
        escreva("Média da altura (>20 anos): ", soma_alt20 / cont20, "\n")
      }
      senao
      {
        escreva("Ninguém com mais de 20 anos. \n")
      }
      se (cont170 > 0)
      {
        escreva("Média da idade (<1.70m): ", soma_id170 / cont170, " anos\n")
      }
      senao{
        escreva("Ninguém com menos de 1.70. \n")
     }
    }
    }
 }
