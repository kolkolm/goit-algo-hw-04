def total_salary(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            list_datas = file.readlines()
    except:
        print("File not found or corrupted")
        return (None,None)

    salaries = []
    
    for data in list_datas:
        _,salarie = data.strip().split(",")
        salaries.append(int(salarie))
        
    total_salaries = sum(salaries)
    avg_salaries = total_salaries/len(salaries)

    return (total_salaries, avg_salaries)

total, average = total_salary("exercise1/salary_file.txt")
print(f"Total salary: {total}, avg salary: {average}")