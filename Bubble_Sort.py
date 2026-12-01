# ==========================================
# ASSESSMENT 3.7: SORTING ALGORITHMS
# Name: Jade Parba
# Algorithm: Bubble Sort
# Order: Ascending (A-Z)
# ==========================================

full_name = "Jade Parba"

# STEP 2: Convert to uppercase and remove spaces and symbols
letters = ''.join(
    character for character in full_name.upper()
    if character.isalpha()
)


unsorted_array = list(dict.fromkeys(letters))

sorted_array = unsorted_array.copy()

# STEP 5: Apply Bubble Sort Algorithm
n = len(sorted_array)

for i in range(n):
    for j in range(0, n - i - 1):

        # Compare adjacent letters
        if sorted_array[j] > sorted_array[j + 1]:

            # Swap letters if they are in the wrong order
            sorted_array[j], sorted_array[j + 1] = (
                sorted_array[j + 1],
                sorted_array[j]
            )

print("====================================")
print("ASSESSMENT 3.7: SORTING ALGORITHMS")
print("====================================")

print("Full Name:", full_name)

print("\nUnsorted Array:")
print(unsorted_array)

print("\nSorted Array:")
print(sorted_array)

print("====================================")
