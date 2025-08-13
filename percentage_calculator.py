print("Enter Marks Obtained in 4 Subjects")
math = int(input("maths :"))
english = int(input("english :"))
science = int(input("science :"))
social_studies = int(input("social studies :"))

sum = math+english+science+social_studies
print("Sum of math, english, science, and social studies = ", sum)

perc = (sum/400)*100

print(end="Percentage Mark = ")
print(perc)