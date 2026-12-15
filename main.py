#!/usr/bin/env python3
import sys
import os
import glob

def solve():
    input_files = glob.glob('/input/*.in')
    if not input_files:
        return
    input_file = input_files[0]
    stem = os.path.splitext(os.path.basename(input_file))[0]
    
    data = open(input_file, 'rb').read().split()
    if not data:
        return
    it = iter(data)
    T = int(next(it))
    out_lines = []
    
    for _ in range(T):
        N = int(next(it))
        M = int(next(it))
        adj = [0] * N
        for _ in range(M):
            u = int(next(it))
            v = int(next(it))
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        
        def greedy_upper_bound(mask):
            cnt = 0
            deg = [0] * N
            m = mask
            while m:
                lsb = m & -m
                v = (lsb.bit_length() - 1)
                deg[v] = (adj[v] & mask).bit_count()
                m -= lsb
            while mask:
                max_deg = -1
                v = -1
                m = mask
                while m:
                    lsb = m & -m
                    i = (lsb.bit_length() - 1)
                    if deg[i] > max_deg:
                        max_deg = deg[i]
                        v = i
                    m -= lsb
                if max_deg == 0:
                    break
                cnt += 1
                mask &= ~(1 << v)
                nbrs = adj[v] & mask
                m = nbrs
                while m:
                    lsb = m & -m
                    u = (lsb.bit_length() - 1)
                    deg[u] -= 1
                    m -= lsb
            return cnt
        
        full_mask = (1 << N) - 1
        best = greedy_upper_bound(full_mask)
        memo = {}
        
        def strip_isolated(mask):
            m = mask
            while m:
                lsb = m & -m
                v = (lsb.bit_length() - 1)
                if (adj[v] & mask) == 0:
                    mask &= ~lsb
                m -= lsb
            return mask
        
        def dfs(mask, cost):
            nonlocal best
            if cost >= best:
                return
            mask = strip_isolated(mask)
            if mask == 0:
                best = cost
                return
            if mask in memo and memo[mask] <= cost:
                return
            memo[mask] = cost
            
            max_deg = -1
            branch_v = -1
            matching = 0
            used = 0
            m = mask
            while m:
                lsb = m & -m
                v = (lsb.bit_length() - 1)
                if not (used >> v) & 1:
                    deg = (adj[v] & mask).bit_count()
                    if deg > max_deg:
                        max_deg = deg
                        branch_v = v
                    u_mask = adj[v] & mask & ~used
                    if u_mask:
                        u_lsb = u_mask & -u_mask
                        u = (u_lsb.bit_length() - 1)
                        matching += 1
                        used |= (1 << v) | (1 << u)
                m -= lsb
            
            if cost + matching >= best:
                return
            
            v = branch_v
            v_bit = 1 << v
            nbrs = adj[v] & mask
            
            dfs(mask & ~v_bit, cost + 1)
            dfs(mask & ~(v_bit | nbrs), cost + nbrs.bit_count())
        
        dfs(full_mask, 0)
        out_lines.append(str(best))
    
    os.makedirs('/output', exist_ok=True)
    with open(f'/output/{stem}.out', 'w') as f:
        f.write('\n'.join(out_lines) + '\n')

if __name__ == "__main__":
    solve()