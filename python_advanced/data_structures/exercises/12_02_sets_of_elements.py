# input
n_count, m_count = map(int, input().split())

# logic
n_set = set()
m_set = set()

for _ in range(n_count):
    n_set.add(input())

for _ in range(m_count):
    m_set.add(input())

intersection_set = n_set.intersection(m_set)

# output
print(*intersection_set, sep="\n")