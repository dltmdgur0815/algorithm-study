def thue_morse(index):
    if index < 0:
        raise ValueError('index must be nonnegative')
    if index == 0:
        return 0
    if index % 2 == 0:
        return thue_morse(index // 2)
    return 1 - thue_morse(index // 2)

def morse_part(start, length):
    if start < 0 or length < 0:
        raise ValueError('start and length must be nonnegative')
    result = []
    for index in range(start, start + length):
        result.append(str(thue_morse(index)))
    return ''.join(result)
