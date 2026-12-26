# Problem 4: Leap Year

**Question:** Given a year, determine whether it is a leap year.  
**Input:** 2024 | **Output:** Leap year

~~~python
year = 2024
if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")
~~~

**Dry run:** 2024 is not divisible by 400 or 100, but is divisible by 4. Therefore it is a leap year.

**Complexity:** O(1) time, O(1) space.  
**Important tests:** 2000 is leap; 1900 is not; 2024 is leap; 2023 is not.
