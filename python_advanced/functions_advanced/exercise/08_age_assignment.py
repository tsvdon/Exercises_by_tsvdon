def age_assignment(*args, **kwargs):
    final_dict = {}
    results = []
    for name in args:
        first_letter = name[0]
        if first_letter in kwargs:
            final_dict[name] = kwargs[first_letter]
    for name, age in sorted(final_dict.items(), key=lambda pair: pair[0]):
        results.append(f"{name} is {age} years old.")
    return "\n".join(results)

print(age_assignment("Peter", "George", G=26, P=19))

print(age_assignment("Amy", "Bill", "Willy", W=36, A=22, B=61))