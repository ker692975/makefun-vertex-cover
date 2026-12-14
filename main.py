import sys
import os

def solve():
    input_dir = "/input"
    output_dir = "/output"
    
    os.makedirs(output_dir, exist_ok=True)
    
    input_files = [f for f in os.listdir(input_dir) if f.endswith('.in')]
    if not input_files:
        return
    
    input_file = input_files[0]
    input_path = os.path.join(input_dir, input_file)
    output_path = os.path.join(output_dir, os.path.splitext(input_file)[0] + '.out')
    
    with open(input_path, 'r') as f:
        data = f.read()
    
    it = iter(map(int, data.split()))
    T = next(it)
    results = []
    
    for _ in range(T):
        N = next(it)
        M = next(it)
        adj = [0] * N
        for _ in range(M):
            u = next(it)
            v = next(it)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        
        memo = {}
        
        def greedy_matching_lower_bound(alive_mask):
            count = 0
            used = 0
            for v in range(N):
                if (alive_mask >> v) & 1 and not (used >> v) & 1:
                    nbrs = adj[v] & alive_mask
                    if nbrs:
                        u = (nbrs & -nbrs).bit_length() - 1
                        used |= (1 << v) | (1 << u)
                        count += 1
            return count
        
        def dfs(alive_mask, current_cover):
            if alive_mask == 0:
                return current_cover
            
            cached = memo.get(alive_mask)
            if cached is not None:
                return cached + current_cover
            
            lb = greedy_matching_lower_bound(alive_mask)
            if current_cover + lb >= memo.get(alive_mask, float('inf')):
                return float('inf')
            
            v = -1
            max_deg = -1
            for i in range(N):
                if (alive_mask >> i) & 1:
                    deg = (adj[i] & alive_mask).bit_count()
                    if deg > max_deg:
                        max_deg = deg
                        v = i
            
            if max_deg == 0:
                memo[alive_mask] = 0
                return current_cover
            
            nbrs = adj[v] & alive_mask
            
            take_v = dfs(alive_mask & ~(1 << v), current_cover + 1)
            
            exclude_mask = alive_mask & ~(1 << v) & ~nbrs
            take_nbrs = dfs(exclude_mask, current_cover + nbrs.bit_count())
            
            best = min(take_v, take_nbrs)
            memo[alive_mask] = best - current_cover
            return best
        
        full_mask = (1 << N) - 1
        result = dfs(full_mask, 0)
        results.append(str(result))
    
    with open(output_path, 'w') as f:
        f.write('\n'.join(results) + '\n')

if __name__ == "__main__":
    solve()