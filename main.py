# Job Tracker - Layer 1
print("Welcome to Mntz Job-Tracker!")

# One job application
company = "Google"
position = "Junior Backend Developer"
salary = 1800
remote = True
status = "applied"
rating = 4.5

print(f"{company} - {position} - {salary}$ - status:{status} - rating:{rating}")

# Companies I applied to 
companies =["Google", "Microsoft", "Workable"]

print(companies)
print(companies[0])
print(len(companies))

companies.append("Skroutz")
print(companies)

for company in companies:
    print(f"Applied to {company}")

# Salaries of the companies I applied to 
salaries = [1800, 2000, 1500, 2500]

for salary in salaries:
    print(f"Salary: {salary}$")

total = sum(salaries)
average = total / len(salaries)
Max = max(salaries)
Min = min(salaries)

print(f"Total: {total}$")
print(f"Average: {average}$")
print(f"Max Salary: {Max}$")
print(f"Min Salary: {Min}$")
