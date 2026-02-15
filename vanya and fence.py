    n, h = map(int, input().split())
    heights = list(map(int, input().split()))
    width = sum(1 if x <= h else 2 for x in heights)
    print(width)
