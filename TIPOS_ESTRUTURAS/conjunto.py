# CONJUNTO

conjunto_a = {1,3,5,7,9}
conjunto_b = {2,4,6,8,10}
#uniao (juntar os dois conjuntos)
uniao = conjunto_a | conjunto_b
print(uniao)

#interseccao (junta elementos em comum INNER JOIN)
inter = conjunto_a & conjunto_b

print(inter)

# DIFERENCA (ELEMENTOS QUE ESTAO NO CONJUNTO_A, MAS NAO NO CONJUNTO_B ( LEFT JOIN ))

difer = conjunto_a - conjunto_a
print(difer)

# diferenca simetrica (elementos que estao em ambos, nao sao exibidos (FULL ALTER JOIN))
difer_sim = conjunto_a ^ conjunto_b
print(difer_sim)