programa {
    funcao inicio() {
       real n[5], soma = 0.0, media
       inteiro cont = 0
       para (inteiro i = 0; i <= 4; i++){
        escreva("Nota do aluno" , i + 1, ":  " )
        leia(n[i])
        soma = soma + n[i]
       }
       media = soma/5
       para(inteiro i = 0; i <= 4; i++){
        se(n[i] > media){
            cont++
        }
       }
       escreva("Média da turma: ", media, "\n")
       escreva("Alunos acima da média: ", cont)
    }
}
