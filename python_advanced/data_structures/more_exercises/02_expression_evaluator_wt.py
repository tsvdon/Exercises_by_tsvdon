# worthy_task :)

from collections import deque

# input
queue = deque(input().split())
working_queue = deque()

# logic
while queue:
    current_elem = queue.popleft()
    if (current_elem.isdecimal() or
            (current_elem[0] == "-" and current_elem[1:].isdecimal())):
        working_queue.append(int(current_elem))
    else:
        result = working_queue.popleft()
        if current_elem == "+":
            while working_queue:
                result += working_queue.popleft()
        elif current_elem == "-":
            while working_queue:
                result -= working_queue.popleft()
        elif current_elem == "*":
            while working_queue:
                result *= working_queue.popleft()
        elif current_elem == "/":
            while working_queue:
                result //= working_queue.popleft()
        working_queue.append(result)

# output
print(working_queue.popleft())