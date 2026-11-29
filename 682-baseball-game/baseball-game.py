class Solution(object):
    def calPoints(self, operations):
        record = []
        result = 0
        for i in range(len(operations)):
            if operations[i] == "C":
                record.pop()
            elif operations[i] == "D":
                a = record[-1]*2
                record.append(a)
            elif operations[i] == "+":
                add = record[-1] +record[-2]
                record.append(add)
            else:
                record.append(int(operations[i]))
        for j in range(len(record)):
            result += record[j]
        return result