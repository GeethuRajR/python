actor=("surya","vishal","vikram","karthik","arun","vijay")
# actor_list=list(actor)
# actor_list[5]="dhanush"
# actor=tuple(actor_list)
# print(actor)

actor_list=list(actor)
actor_list.insert(2,"ajith")
actor_list.append("dhanush")
actor_list.remove("vijay")
actor_list.pop(1)
actor_list.pop()
actor=tuple(actor_list)
print(actor)
