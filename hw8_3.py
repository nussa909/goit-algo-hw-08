'''
Завдання 3

Уявіть, що вам на технічному інтерв'ю дають наступну задачу, яку треба розв'язати за допомогою купи.
Є декілька мережевих кабелів різної довжини, їх потрібно об'єднати по два за раз в один кабель, використовуючи з'єднувачі, у порядку, який призведе до найменших витрат. Витрати на з'єднання двох кабелів дорівнюють їхній сумі довжин, а загальні витрати дорівнюють сумі з'єднання всіх кабелів.
Завдання полягає в тому, щоб знайти порядок об'єднання, який мінімізує загальні витрати.'''

import heapq

def connect_cables(cables):
    heap = cables.copy()
    heapq.heapify(heap)
    print(f"cables:{heap}")

    count = 1
    while len(heap) > 1:
        cable1 = heapq.heappop(heap)
        cable2 = heapq.heappop(heap)
        print(f'connection, step #{count} : {cable1} + {cable2}')
        heapq.heappush(heap, cable1 + cable2)
        print(f"cables:{heap}")
        count+=1

    return heapq.heappop(heap)

#cables = [12, 11, 13, 5, 6, 7]
cables = [10, 20, 30, 25, 28, 27, -1]

expences = connect_cables(cables)
print(expences)