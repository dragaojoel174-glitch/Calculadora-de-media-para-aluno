print('-----------------SISTEMA DE NOTAS --------------------')
while True:
 try:

    nome_aluno=(input("nome do aluno:"))
    
    n1=float(input('nota do primeiro bimestre:'))
    n2=float(input('nota do segundo bimestre:'))
    n3=float(input('nota do terceiro bimestre:'))
    n4=float(input('nota do quarto bimestre:'))
    me= (n1+n2+n3+n4) / 4
    print(f'aluno:{nome_aluno}\nmedia:{me:.1f}')
    continuar= input('deseja continuar?.\n se sim digite s e se nao digite outra coisa:').lower()

    if continuar != 's':
     break
 except ValueError:
   print('!!!!ERRO!!! ')