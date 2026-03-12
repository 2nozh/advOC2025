import sympy as sp
import numpy as np
from itertools import product
import pulp

def solve_mod2_all_solutions(M, b):
    print("solving")
    print(M)
    print(b)
    """
    Решает систему Mx = b по mod 2.
    Возвращает список ВСЕХ решений (все 2^k комбинаций свободных переменных).
    """
    M = np.array(M, dtype=int) % 2
    b = np.array(b, dtype=int) % 2
    rows, cols = M.shape

    # создаем расширенную матрицу
    A = np.hstack([M, b.reshape(-1,1)])

    # Позиции ведущих переменных
    pivots = [-1] * rows
    r = 0

    # Прямой ход Гаусса по mod 2
    for c in range(cols):
        # ищем строку с 1 в колонке c
        pivot = None
        for r2 in range(r, rows):
            if A[r2, c] == 1:
                pivot = r2
                break

        if pivot is None:
            continue

        # меняем строки
        A[[r, pivot]] = A[[pivot, r]]
        pivots[r] = c

        # обнуляем внизу
        for r2 in range(r+1, rows):
            if A[r2, c] == 1:
                A[r2] ^= A[r]

        r += 1

    # Проверка на противоречия
    for i in range(rows):
        if pivots[i] == -1 and A[i, -1] == 1:
            return []  # нет решений

    # Находим свободные переменные
    leading = {p for p in pivots if p != -1}
    free_vars = [j for j in range(cols) if j not in leading]
    k = len(free_vars)

    # Если свободных нет -> решение единственное
    if k == 0:
        x = np.zeros(cols, dtype=int)
        # обратный ход
        for i in reversed(range(rows)):
            if pivots[i] == -1:
                continue
            col = pivots[i]
            s = A[i, -1]
            # sum(M[i][j] * x[j])
            for j in range(col+1, cols):
                s ^= (A[i, j] & x[j])
            x[col] = s
        return [x]

    # Если свободные есть → все 2^k решений
    results = []
    for combination in product([0,1], repeat=k):
        x = np.zeros(cols, dtype=int)
        # задаем свободные переменные
        for idx, val in zip(free_vars, combination):
            x[idx] = val

        # обратный ход
        for i in reversed(range(rows)):
            if pivots[i] == -1:
                continue
            col = pivots[i]
            s = A[i, -1]
            for j in range(col+1, cols):
                s ^= (A[i, j] & x[j])
            x[col] = s

        results.append(x.copy())

    return results

def integer_min_solution(M_list, b_list, max_val=500):
    M = sp.Matrix(M_list)
    b = sp.Matrix(b_list)
    m, n = M.shape

    # --- создаем задачу ---
    prob = pulp.LpProblem("int_solve", pulp.LpMinimize)

    # --- переменные (целые, >=0) ---
    x = [pulp.LpVariable(f"x{i}", 0, max_val, cat="Integer") for i in range(n)]

    # --- ограничения M*x == b ---
    for i in range(m):
        prob += (pulp.lpSum(M[i, j] * x[j] for j in range(n)) == b[i])

    # --- минимизация суммы ---
    prob += pulp.lpSum(x)

    # --- решаем ---
    prob.solve(pulp.PULP_CBC_CMD(msg=False))

    if pulp.LpStatus[prob.status] != "Optimal":
        return None

    return [int(v.value()) for v in x]

def integer_solutions_from_sympy(M_list, b_list, free_range=range(0,3), max_sols=None):
    print("solve_mod2_all_solutions")
    print(M_list)
    print(b_list)
    """
    M_list: list of rows (m x n) of integers
    b_list: list length m of integers
    free_range: iterable of integer values to try for each free var (default 0,1,2)
    max_sols: optional, stop after this many solutions (None -> all within explored grid)
    Returns: list of integer solution lists x of length n
    """
    M = sp.Matrix(M_list)
    b = sp.Matrix(b_list)
    m, n = M.shape
    vars = sp.symbols(f'x0:{n}')
    sol_general = sp.solve_linear_system(M.row_join(b), *vars)  # over rationals
    if sol_general is None:
        # either no solution or unexpected; check consistency via RREF
        rref = M.row_join(b).rref()
        # if inconsistent:
        raise ValueError("No solution (inconsistent system).")
    # sol_general is dict mapping some xi -> expr (in terms of free symbols like t0, t1 or other xj)
    # find free symbols in expressions (SymPy may use the same var names)
    # Determine which variables are expressed and which are free
    exprs = [sol_general.get(v, v) for v in vars]  # expression for each variable (free vars stay as symbol)
    # find symbols used as parameters (they will be SymPy symbols other than x0..xn-1)
    param_syms = sorted({s for e in exprs for s in e.free_symbols if s not in set(vars)}, key=lambda s: s.name)
    # If SymPy used some xk as free var (it might leave some xj unassigned), treat those as free too
    free_vars = [v for i,v in enumerate(vars) if v not in sol_general]
    # Build mapping for substitution: param_syms + free_vars will be assigned integer values
    all_params = param_syms + free_vars

    solutions = []
    for values in product(free_range, repeat=len(all_params)):
        subs = dict(zip(all_params, values))
        concrete = []
        valid_integer = True
        for e in exprs:
            val = sp.simplify(e.subs(subs))
            # require integer value nonnegative!
            if (not val.is_integer) or val < 0:
                valid_integer = False
                break
            concrete.append(int(val))
        if valid_integer:
            solutions.append(concrete)
            if max_sols is not None and len(solutions) >= max_sols:
                break
    return solutions
def parse_machine(items):
    machine = [[], [], []]
    for item in items:
        if item[0] == "[":
            lights=[]
            for s in item[1:-1]:
                if s=="#":
                    lights.append(1)
                else:
                    lights.append(0)
            machine[0]=lights
        elif item[0]=="(":
            buttons=[int(i) for i in item[1:-1].split(",")]
            machine[1].append(buttons)
        elif item[0]=="{":
            joltage=[int(i) for i in item[1:-1].split(",")]
            machine[2]=joltage
    return machine
def get_minimal_presses(lights_required,buttons):
    M1=[]
    V1=[]
    for idx,light in enumerate(lights_required):
        koef_line=[]
        for button in buttons:
            if idx in button:
                koef_line.append(1)
            else:
                koef_line.append(0)
        M1.append(koef_line)
        V1.append(light)
    #V1=[2,1,1,0]
    sols = solve_mod2_all_solutions(M1, V1)
    min=sols[0]
    for s in sols:
        if s.sum()<min.sum():
            min=s
    print(min,min.sum())
    return min.sum()

def get_minimal_joltage_presses(joltage_required,buttons):
    M1=[]
    V1=[]
    for idx,light in enumerate(joltage_required):
        koef_line=[]
        for button in buttons:
            if idx in button:
                koef_line.append(1)
            else:
                koef_line.append(0)
        M1.append(koef_line)
        V1.append(light)
    '''
    max_range = 150
    min_range=0
    sols = integer_solutions_from_sympy(M1, V1,free_range=range(min_range,max_range))
    print(sols)
    while len(sols)==0:
        max_range+=20
        print("!!no solution found? expending range ",min_range,max_range)
        sols = integer_solutions_from_sympy(M1, V1,free_range=range(min_range,max_range))
    min=sols[0]
    for s in sols:
        if np.sum(s)<np.sum(min):
            min=s
    print(min,np.sum(min))   
    '''
    sol=integer_min_solution(M1,V1)
    print(sol,np.sum(sol))
    return np.sum(sol)

if __name__ == '__main__':
    file=open("res/day_10")
    machines=[]
    for line in file:
        items=line.strip().split(" ")
        machines.append(parse_machine(items))
    sum=0
    sum2=0
    for i,machine in enumerate(machines):
        print(i,machine)
        #presses_count=get_minimal_presses(machine[0],machine[1])
        #sum+=presses_count
        presses_joltage_count=get_minimal_joltage_presses(machine[2],machine[1])
        sum2+=presses_joltage_count
    print(sum)
    print(sum2)
