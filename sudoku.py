import copy
P=[[5,3,0,0,7,0,0,0,0],[6,0,0,1,9,5,0,0,0],[0,9,8,0,0,0,0,6,0],
   [8,0,0,0,6,0,0,0,3],[4,0,0,8,0,3,0,0,1],[7,0,0,0,2,0,0,0,6],
   [0,6,0,0,0,0,2,8,0],[0,0,0,4,1,9,0,0,5],[0,0,0,0,8,0,0,7,9]]
def show(g):
    for y in range(9):
        r=""
        for x in range(9):
            if x%3==0 and x>0: r+="|"
            r+=f" {g[y][x] or '.'} "
        print(f"  {r}")
        if y%3==2 and y<8: print("  "+"-"*31)
def solve(g):
    best,bc=None,set(range(10))
    for y in range(9):
        for x in range(9):
            if g[y][x]==0:
                c=set(range(1,10))-set(g[y])-{g[r][x] for r in range(9)}
                bx,by=(x//3)*3,(y//3)*3
                for r in range(by,by+3):
                    for cc in range(bx,bx+3): c.discard(g[r][cc])
                if len(c)<len(bc): best,bc=(y,x),c
    if not best: return True
    y,x=best
    for n in sorted(bc):
        g[y][x]=n
        if solve(g): return True
        g[y][x]=0
    return False
def main():
    g=copy.deepcopy(P); print("SUDOKU SOLVER")
    e=sum(1 for r in g for c in r if c==0)
    print(f"Empty: {e}"); show(g)
    if solve(g): print("\nSolved!"); show(g)
    else: print("No solution!")
if __name__=="__main__": main()
