import networkx as nx
from networkx.algorithms.flow import edmonds_karp
from collections import defaultdict

G = nx.DiGraph()

edges = [
    ("T_1", "W_1", 25),
    ("T_1", "W_2", 20),
    ("T_1", "W_3", 15),
    ("T_2", "W_3", 15),
    ("T_2", "W_4", 30),
    ("T_2", "W_2", 10),
    ("W_1", "S_1", 15),
    ("W_1", "S_2", 10),
    ("W_1", "S_3", 20),
    ("W_2", "S_4", 15),
    ("W_2", "S_5", 10),
    ("W_2", "S_6", 25),
    ("W_3", "S_7", 20),
    ("W_3", "S_8", 15),
    ("W_3", "S_9", 10),
    ("W_4", "S_10", 20),
    ("W_4", "S_11", 10),
    ("W_4", "S_12", 15),
    ("W_4", "S_13", 5),
    ("W_4", "S_14", 10),
]

for u, v, c in edges:
    G.add_edge(u, v, capacity=c)

# джерело і стік
SS = "Source"
TT = "Sink"
INF = 10**9

terminals = ["T_1", "T_2"]
shops = [f"S_{i}" for i in range(1, 15)]
warehouses = [f"W_{i}" for i in range(1, 5)]

for t in terminals:
    G.add_edge(SS, t, capacity=INF)

for s in shops:
    G.add_edge(s, TT, capacity=INF)

# max flow
flow_value, flow_dict = nx.maximum_flow(G, SS, TT, flow_func=edmonds_karp)
print("Max flow =", flow_value)

# inflow[w][t] = потік з терміналу t у склад w
inflow = defaultdict(lambda: defaultdict(int))
for t in terminals:
    for w in warehouses:
        inflow[w][t] = flow_dict.get(t, {}).get(w, 0)

# outflow[w][s] = потік зі складу w в магазин s
outflow = defaultdict(lambda: defaultdict(int))
for w in warehouses:
    for s in shops:
        outflow[w][s] = flow_dict.get(w, {}).get(s, 0)

# alloc[t][s] = скільки з терміналу t фактично дійшло до магазину s
# Розкладаємо потік по складах: спочатку "витрачаємо" T_1, потім T_2.
alloc = defaultdict(lambda: defaultdict(int))

for w in warehouses:
    supply = {
        "T_1": inflow[w]["T_1"],
        "T_2": inflow[w]["T_2"],
    }
    for s in shops:
        need = outflow[w][s]
        if need <= 0:
            continue

        take1 = min(need, supply["T_1"])
        if take1:
            alloc["T_1"][s] += take1
            supply["T_1"] -= take1
            need -= take1

        take2 = min(need, supply["T_2"])
        if take2:
            alloc["T_2"][s] += take2
            supply["T_2"] -= take2
            need -= take2

# Друк таблиці як у вимогах
print("\nТермінал\tМагазин\tФактичний Потік")
for t in terminals:
    for s in shops:
        print(f"{t}\t\t{s}\t{alloc[t][s]}")

# Підсумки (для аналізу)
sum_term = {t: sum(alloc[t][s] for s in shops) for t in terminals}
sum_shop = {s: sum(alloc[t][s] for t in terminals) for s in shops}

print("\nПідсумок по терміналах:", sum_term)
print(
    "Магазини з мінімальним потоком:",
    [s for s, v in sum_shop.items() if v == min(sum_shop.values())],
    "мінімум =",
    min(sum_shop.values()),
)


# 1. Які термінали забезпечують найбільший потік товарів до магазинів?
# Термінал 1 - 60 одиниць

# 2. Які маршрути мають найменшу пропускну здатність і як це впливає на загальний потік?
# Найменші пропускні здатності мають маршрути:
# W₄ → S₁₃ (5 одиниць)
# W₁ → S₂, W₂ → S₅, W₃ → S₉, W₄ → S₁₁, W₄ → S₁₄ (10 одиниць)
# Ці маршрути обмежують постачання конкретних магазинів, однак не зменшують загальний максимальний потік, оскільки головне обмеження знаходиться раніше — на рівні терміналів.

# 3. Які магазини отримали найменше товарів і чи можна збільшити їх постачання, збільшивши пропускну здатність певних маршрутів?
# Магазини, які отримали 0 одиниць товару:
# S₃, S₉, S₁₂, S₁₃, S₁₄
# Причина:
# Обмежений або повністю вичерпаний потік у відповідні склади.
# Пріоритет віддано іншим маршрутам з більшими пропускними здатностями.
# Можливі покращення:
# Збільшення пропускної здатності ребер Термінал → Склад
# Додавання альтернативних маршрутів до цих магазинів

# 4. Чи є вузькі місця, які можна усунути для покращення ефективності логістичної мережі?
# Так, основні вузькі місця знаходяться на ребрах від терміналів до складів:
# Усі ребра:
# T₁ → W₁, W₂, W₃
# T₂ → W₂, W₃, W₄
# були повністю насичені.
# Це означає, що:
# Склади та магазини потенційно можуть прийняти більше товару
# Але термінали фізично не можуть передати більше через обмеження пропускної здатності
# ➡ Для збільшення загального потоку необхідно розширювати саме ці маршрути.
