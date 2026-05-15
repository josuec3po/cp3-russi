temperaturas = [[28, 31, 34, 33], [25, 27, 29, 28], [32, 35, 36, 34], [24, 26, 25, 27]]

temperatura_maior_risco = 0
for c in range(0, len(temperaturas)):
    temperatura_sala = 0
    registros_criticos = 0
    for j in range(0, len(temperaturas[c])):
        temperatura_sala += temperaturas[c][j]
        if temperaturas[c][j] >= 33:
                registros_criticos += 1
                temperatura_maior_risco = c + 1
    print(f"Sala {c + 1}\n"
          f"Média:{temperatura_sala/4}\n"
          f"Registros críticos: {registros_criticos}")
    print("="*30)
print(f"Sala com maior risco: {temperatura_maior_risco}")
