def sorting_cheeses(**kwargs: list[int]) -> str:
    sorted_list = sorted(kwargs.items(), key=lambda pair: (-len(pair[1]), pair[0]))
    result = ""
    for name, quantities_list in sorted_list:
        result += f"{name}\n"
        for quantity in sorted(quantities_list, reverse=True):
            result += f"{quantity}\n"
    return result

print(
	sorting_cheeses(
		Parmesan=[102, 120, 135],
		Camembert=[100, 100, 105, 500, 430],
		Mozzarella=[50, 125],
	)
)

print(
	sorting_cheeses(
		Parmigiano=[165, 215],
		Feta=[150, 515],
		Brie=[150, 125]
	)
)