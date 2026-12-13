import sys


def conf(a, b):
    a = a.split("(")
    b = b.split('(')
    type_a = a[0]
    type_b = b[0]
    item_a = a[1][:-1]
    item_b = b[1][:-1]
    return item_a == item_b and (type_a == "WRITE" or type_b == "WRITE")


def is_cyclic(graph):
    n = len(graph)
    lst = [0 for i in range(n)]

    def dfs(v):
        lst[v] = 1
        for adj in graph[v]:
            if lst[adj] == 1:
                return True
        if lst[adj] == 0:
            if (dfs(adj)):
                return True
        lst[v] = 2
        return False

    for k in range(n):
        if lst[k] == 0:
            if dfs(k):
                return True
    return False


transaction_table = sys.stdin.read().strip().splitlines()

transactions = []
transaction = []

for row in transaction_table:
    if row == "T":
        if len(transaction) != 0:
            transactions.append(transaction)
            transaction = []
    else:
        t, op = row.split(",")
        transaction.append((int(t), op))
if len(transaction) != 0:
    transactions.append(transaction)
n = len(transactions)
graph = [set() for k in range(n)]
for i in range(n):
    for j in range(i + 1, n):
        for inst1 in transactions[i]:
            for inst2 in transactions[j]:
                if conf(inst1[1], inst2[1]):
                    graph[i].add(j) if inst1[0] < inst2[0] else graph[j].add(i)

print(transactions)
i = 1
for transaction in transactions:
    print("transaction ", i, sep=" ")
    i += 1
    for op in transaction:
        print(op[0], op[1], sep=" ")

print(graph)
print(0 if is_cyclic(graph) else 1)
