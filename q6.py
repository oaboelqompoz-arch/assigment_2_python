
PASS_MARK = 60

courses = []
num_courses = int(input("How many courses? "))

for i in range(num_courses):
    print(f"\nCourse {i + 1}:")
    name = input("Course name: ")
    weight = float(input("Course weight (credit hours): "))
    inclass = float(input("In-class and assignments grade (0-100): "))
    mid = float(input("Mid grade (0-100): "))
    final = float(input("Final grade (0-100): "))

    total_grade = (inclass + mid + final) / 3

    courses.append({
        "name": name,
        "weight": weight,
        "inclass": inclass,
        "mid": mid,
        "final": final,
        "grade": total_grade
    })


sum_of_grades = sum(c["grade"] for c in courses)
print("\nSum of grades for all courses:", round(sum_of_grades, 2))


total_weight = sum(c["weight"] for c in courses)
gpa = sum(c["grade"] * c["weight"] for c in courses) / total_weight
print("GPA:", round(gpa, 2))


passed = [c["name"] for c in courses if c["grade"] >= PASS_MARK]
failed = [c["name"] for c in courses if c["grade"] < PASS_MARK]

print("Passed courses:", passed)
print("Failed courses:", failed)


print("\nNeeded grades to pass failed courses:")
needed_finals = {}
for c in courses:
    if c["grade"] < PASS_MARK:
        needed_final = PASS_MARK * 3 - c["inclass"] - c["mid"]
        needed_final = max(0, min(100, needed_final))
        needed_finals[c["name"]] = needed_final
        print(f"{c['name']}: needs a final grade of at least {needed_final:.1f}")


new_courses = []
for c in courses:
    if c["name"] in needed_finals:
        new_grade = (c["inclass"] + c["mid"] + needed_finals[c["name"]]) / 3
    else:
        new_grade = c["grade"]
    new_courses.append((new_grade, c["weight"]))

new_gpa = sum(g * w for g, w in new_courses) / total_weight
print("\nGPA if failed courses are re-registered and pass with the needed grade:", round(new_gpa, 2))
