arq = open('arqText.txt', 'w')

arq.write('Curso de Python\n')
arq.write('Aula Prática\n')

arq.close()

escrever = open('arqText.txt', 'a')
escrever.write('Adicionando mais uma linha\n')
escrever.close()


ler = open('arqText.txt', 'r')
print(ler.read())
ler.close()