def into_binary(n):
    if n==0:
        return ""
    else:
        return into_binary(n//2) + str(n%2)
print(into_binary(13))
