def grocery_store(**kwargs):
    results = []
    for name, quantity in sorted(kwargs.items(), key=lambda pair: (-pair[1], -len(pair[0]), pair[0])):
        results.append(f"{name}: {quantity}")
    return "\n".join(results)

print(grocery_store(
    bread=5,
    pasta=12,
    eggs=12,
))

print(grocery_store(
    bread=2,
    pasta=2,
    eggs=20,
    carrot=1,
))