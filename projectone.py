import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# 1. Generate Sample Student Data
# -------------------------------

np.random.seed(42)

students = ["Alice", "Bob", "Charlie", "David", "Eva",
            "Frank", "Grace", "Helen", "Ian", "Julia"]

math_marks = np.random.randint(50, 100, size=10)
science_marks = np.random.randint(50, 100, size=10)

# -------------------------------
# 2. Compute Statistics
# -------------------------------

def compute_average(marks):
    return np.mean(marks)

def find_top_scorer(names, marks):
    index = np.argmax(marks)
    return names[index], marks[index]

math_avg = compute_average(math_marks)
science_avg = compute_average(science_marks)

top_math_name, top_math_score = find_top_scorer(students, math_marks)
top_science_name, top_science_score = find_top_scorer(students, science_marks)

# -------------------------------
# 3. Print Summary
# -------------------------------

print("=== Student Marks Summary ===")
print(f"Average Math Score: {math_avg:.2f}")
print(f"Average Science Score: {science_avg:.2f}")
print(f"Top Math Scorer: {top_math_name} ({top_math_score})")
print(f"Top Science Scorer: {top_science_name} ({top_science_score})")

# -------------------------------
# 4. Plot Results
# -------------------------------

plt.figure(figsize=(10, 6))
plt.plot(students, math_marks, marker='o', label='Math Marks')
plt.plot(students, science_marks, marker='s', label='Science Marks')

plt.title("Student Marks Comparison")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
