#start
nome=input("Digite seu  nome: ")
idade=int(input ("Digite sua idade: "))
if idade>=18: 
    print=(nome, ", você é maior de idade." )
elif idade<12: #elif=else+if=senão se
    print=(nome, ", você é criança." )
elif idade>=12 and idade<18:
    print=(nome, ", você é adolecente." )
#end