import sys

transaction_table= sys.stdin.read().strip().splitlines()

transactions=[]
transaction=[]

for row in transaction_table:
    if row == "T":
        transactions.append(transaction)
        transaction=[]
    else:
        t, op=row.split(",")
        transaction.append((int(t),op))
if transaction:
    transactions.append(transaction)
print(len(transactions))
print(transactions)

