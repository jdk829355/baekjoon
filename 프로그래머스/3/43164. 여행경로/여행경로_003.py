def solution(tickets):
    from collections import deque, defaultdict

    N = len(tickets)

    adj = defaultdict(
        list
    )
    
    remaining = {
        tuple(ticket): 0 for ticket in tickets
    }

    for ticket in tickets:
        adj[ticket[0]].append(ticket[1])
        remaining[tuple(ticket)] += 1
    
    for ticket in tickets:
        adj[ticket[0]] = sorted(list(set(adj[ticket[0]])))

    route = deque()
    route.append("ICN")
    


    def solve(v):

        if len(route) == N+1:
            return True

        for u in adj[v]:
            if remaining[(v, u)]:
                route.append(u)
                remaining[(v, u)] -= 1
                if solve(u): 
                    return True 
                remaining[(v, u)] += 1
                route.pop()

    solve("ICN")

    return list(route)