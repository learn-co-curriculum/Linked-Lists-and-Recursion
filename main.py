from linked_list import LinkedList

if __name__ == "__main__":
    linked_list = LinkedList()
    ids = [101, 202, 303, 404]

    for employee_id in ids:
        linked_list.insert_at_end(employee_id)

    print("Initial employee IDs:")
    linked_list.display()
    print(f"Sum of IDs: {linked_list.recursive_sum()}")

    target_id = 303
    result = "found" if linked_list.recursive_search(target_id) else "not found"
    print(f"ID {target_id} was {result}.")

    linked_list.recursive_reverse()
    print("Employee IDs after reversing:")
    linked_list.display()
