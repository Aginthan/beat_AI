
# def printpattern(n):
#     result = []
#     for i in range(n, 0, -1):
#         for j in range(n, 0, -1):
#             result.extend([j]*i)
#         result.append(-1)
#     print(result)


def printpattern(n):
    result = []
    for i in range(n, 0, -1):
        for j in range(n, 0, -1):
            result.extend([j]*i)
        result.append(-1)
    return result


verify = printpattern(3)
print(verify)
