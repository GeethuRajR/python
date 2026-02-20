ai=("geethu","anjana","amina","akash","ameen")
python=("mithun","aswin","sandeep","pranav")
software=ai+python
print(software)

software_list=list(software)
software_list.sort()
software=tuple(software_list)
print(software)

ai+=python
print(ai)
software_list=list(software)
software_list.sort(reverse=True)
software=tuple(software_list)
print(software)
print(len(ai))

