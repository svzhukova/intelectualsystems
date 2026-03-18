import math

def T(n):
    if n <= 1:
        return 1
    cost = n        # стоимость текущего уровня O(n)
    
    return cost + T(n // 3) + T(2 * n // 3)


def experiment():
    print("n\tT(n)\tn*log(n)\tT(n)/(n log n)")
    
    for n in [10, 30, 90, 270, 810, 2430]:
        t = T(n)
        rate = n * math.log(n)
        sootnoschenie = t / rate
        
        print(f"{n}\t{t}\t{int(rate)}\t\t{round(sootnoschenie, 3)}")


def T_debug(n, level=0): # рекуррентное дерево
    if n <= 1:
        print("  " * level + f"n = {n} (base)")
        return 1
    
    print("  " * level + f"n = {n}")
    
    cost = n
    left = T_debug(n // 3, level + 1)
    right = T_debug(2 * n // 3, level + 1)
    
    return cost + left + right


print("Эксперимент")
experiment()

print("\nРекуррентное дерево")
T_debug(27)


# Каждый уровень имеет стоимость O(n), а высота дерева равна O(log n),
# поэтому итоговая сложность алгоритма составляет O(n log n).
# T(n)=O(nlogn)