#  包含s的t字符串的最短子串
def min_windows(s, t):
    need = {}
    for char in s:
        need[char] = need.get(char, 0) + 1

    window = {}
    left = 0
    right = 0
    valid = 0
    start = 0
    length = float('inf')

    while right < len(t):
        char = t[right]
        right += 1
        if char in need:
            window[char] = window.get(char, 0) + 1
            if window[char] == need[char]:
                valid += 1

        # 右边界收缩
        while valid == len(need):
            if right - left < length:
                start = left
                length = right - left
            # 左边界收缩
            d = t[left]
            left += 1

            if d in need:
                if window[d] == need[d]:
                    valid -= 1
                window[d] -= 1
    return t[start: start + length]

s = "adda"
t = "deabdadea"
result = min_windows(s, t)
print(result)


