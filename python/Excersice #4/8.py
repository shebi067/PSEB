
# Ex: Student Profile

def make_profile(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

    return len(info)



count = make_profile(name="Sara", city="Multan", course="Python")
print(f"Returned count: {count}")