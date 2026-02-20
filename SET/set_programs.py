set1={1,2,3,4,5}
set2={4,5,6,7,8}

print("set1:",set1)
print("set2:",set2)

#1. union
print("Union of set1 and set2:",set1.union(set2))

#2. intersection
print("intersection of set1 and set2:",set1.intersection(set2))

#3. difference
print("difference of set1-set2:",set1.difference(set2))
print("difference of set2-set1:",set2.difference(set1))

#4. symmetric differentiation
print("symmetric difference:",set1.symmetric_difference(set2))

#5. Add an element to set1
set1.add(10)
print("After adding 10 to set1:",set1)

#6. update set1 with elements of set2
set1.update(set2)
print("After updating set1 with set2:",set1)

# 7. Remove an element
set1.remove(10)
print("After removing 10 from set1:",set1)

# 8. Discard an element(does not raise error if not found)
set1.discard(100)
print("After discarding 100(not in set):",set1)

# 9. pop an element(does not raise error if not found)
popped_item=set1.pop()
print(f"Popped item:{popped_item}")
print("set1 after pop:",set1)

# 10. clear the set
set1.clear()
print("set1 after clear():",set1)