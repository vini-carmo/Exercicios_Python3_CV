times = ('Flamengo', 'Palmeiras', 'Cruzeiro', 'Fluminense', 'Bahia', 'Athletico', 'Santos',         # Tabela do Brasileirão 2026
'Bragantino', 'Vasco', 'Atlético', 'São Paulo', 'Corinthians', 'Coritiba', 'Vitória',
'Mirassol', 'Grêmio', 'Botafogo', 'Internacional', 'Remo', 'Chapecoense')

print(f'\nTabela Brasileirão 2026: {times}')                # Aqui mostra a tabela com os times
print(f'\nOs 5 primeiros times: {times[0:5]}.')             # Aqui mostra os 5 primeiros times
print(f'\nOs 4 ultimos times: {times[-4:]}.')               # Aqui mostra os 4 últimos times
print(f'\nOs times em ordem alfabetica: {sorted(times)}.')              # Aqui mostra os times em ordem alfabética
print(f'\nPosição Chapecoense: {times.index('Chapecoense') + 1}.')          # Aqui mostra em que posição a Chapecoense está
