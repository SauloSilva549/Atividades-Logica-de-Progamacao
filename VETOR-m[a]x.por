programa {
    funcao inicio() {
        real a[5],m[5],x
        para(inteiro i = 0; i <= 4; i++){
            escreva("Digite o valor de A[", i ,"]: ")
            leia(a[i])
        }
        escreva("Digite o valor de X: ") 
        leia(x)
        para(inteiro i = 0; i <= 4; i++){
            m[i] = a[i] * x
        }
        para(inteiro i = 0; i <= 4; i++){
            escreva("m[", i ,"]  = ", m[i], "\n")
        }
    }
}
