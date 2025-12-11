import pulp

# Ми створюємо задачу лінійного програмування на максимізацію (LpMaximize)
model = pulp.LpProblem("Maximize_Production", pulp.LpMaximize)

# lowBound=0 гарантує, що ми не виробляємо від'ємну кількість
# cat='Integer' вказує, що кількість продуктів має бути цілим числом
lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat='Integer')
fruit_juice = pulp.LpVariable("Fruit_Juice", lowBound=0, cat='Integer')

# Ми хочемо максимізувати загальну кількість продуктів (Лимонад + Сік)
model += lemonade + fruit_juice, "Total_Products"

# Обмеження на Воду (2 на Лимонад, 1 на Сік)
model += 2 * lemonade + 1 * fruit_juice <= 100, "Water_Constraint"

# Обмеження на Цукор (1 на Лимонад)
model += 1 * lemonade <= 50, "Sugar_Constraint"

# Обмеження на Лимонний сік (1 на Лимонад)
model += 1 * lemonade <= 30, "Lemon_Juice_Constraint"

# Обмеження на Фруктове пюре (2 на Сік)
model += 2 * fruit_juice <= 40, "Fruit_Puree_Constraint"

model.solve()

print(f"Статус розв'язання: {pulp.LpStatus[model.status]}")
print("-" * 30)
print(f"Кількість 'Лимонаду': {pulp.value(lemonade)}")
print(f"Кількість 'Фруктового соку': {pulp.value(fruit_juice)}")
print("-" * 30)
print(f"Всього вироблено продуктів: {pulp.value(model.objective)}")