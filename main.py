import pandas as pd

planilhai = pd.read_excel('PlanilhaVendas.xlsx')
receita_total = quant_total = 0
norte = nordeste = sul = sudeste = centro_oeste = 0
dias = {}
ids_quant = {}
ids_total = {}
for linha in range(len(planilhai)):
    preço = planilhai['Preço unitário'][linha]
    quant = planilhai['Quantidade'][linha]
    total = preço * quant
    quant_total += quant
    receita_total += total
    match planilhai['Região'][linha]:
        case 'Norte':
            norte += planilhai['Quantidade'][linha]
        case 'Nordeste':
            nordeste += planilhai['Quantidade'][linha]
        case 'Sul':
            sul += planilhai['Quantidade'][linha]
        case 'Sudeste':
            sudeste += planilhai['Quantidade'][linha]
        case 'Centro-Oeste':
            centro_oeste += planilhai['Quantidade'][linha]
    dia = planilhai['Data da venda'][linha]
    if dia not in dias:
        dias[dia] = 0
    dias[dia] += planilhai['Quantidade'][linha]
    id1 = planilhai['ID do produto'][linha]
    if id1 not in ids_quant:
        ids_quant[id1] = 0
    ids_quant[id1] += planilhai['Quantidade'][linha]
    id2 = planilhai['ID do produto'][linha]
    if id2 not in ids_total:
        ids_total[id2] = 0
    ids_total[id2] += planilhai['Preço unitário'][linha] * planilhai['Quantidade'][linha]

#Informações:
print(20 * '=', 'Informações', 20 * '=')

#Receita total
print(f'Receita Total: R${receita_total:.2f}')

#Produto mais vendido (em termos de quantidade)
prod_mais_vend = (planilhai['ID do produto'].value_counts().idxmax())
print(f'ID do produto mais vendido: {prod_mais_vend}')

#Receita total por região
print(f'Norte: {norte}')
print(f'Nordeste: {nordeste}')
print(f'Sul: {sul}')
print(f'Sudeste: {sudeste}')
print(f'Centro-Oeste: {centro_oeste}')

#Dia com o maior número de vendas
dia_maior_venda = max(dias, key=dias.get)
print(f'Dia com maior número de vendas: {dia_maior_venda}')
print(53 * '=')

data = {
    'ID do produto': ids_quant.keys(),
    'Quantidade Total Vendida': ids_quant.values(),
    'Total': ids_total.values()
} 


relatorio_vendas = pd.DataFrame(data)

relatorio_vendas.to_excel('relatorio_vendas.xlsx', sheet_name='Dados Produtos', index=False)

temporario = pd.read_excel('relatorio_vendas.xlsx')

print(temporario)