import functools
from timeit import default_timer
@functools.lru_cache()
def get_paths_all(paths,start):
    next=machines[start]
    if mem_TT.get(start):
        paths+=mem_TT.get(start)
        return paths
    if len(next)==1 and next[0]=='out':
        mem_TT[start]=1
        paths+=1
        return paths
    for next_machine in next:
        paths=get_paths_all(paths,next_machine)
        if mem_TT.get(start):
            mem_TT[start]+=mem_TT[next_machine]
        else:
            mem_TT[start]=mem_TT[next_machine]
    return paths
@functools.lru_cache
def get_paths_till(paths,start,end):
    if start==end:
        mem_TT[start] = 1
        paths+=1
        return paths
    next=machines[start]
    if mem_TT.get(start):
        paths+=mem_TT.get(start)
        return paths
    if len(next)==1 and next[0]==end:
        mem_TT[start]=1
        paths+=1
        return paths
    if len(next)==1 and next[0]=='out':
        mem_TT[start] = 0
        return paths
    for next_machine in next:
        paths=get_paths_till(paths,next_machine,end)
        if mem_TT.get(start):
            mem_TT[start]+=mem_TT[next_machine]
        else:
            mem_TT[start]=mem_TT[next_machine]
    return paths

if __name__ == '__main__':
    file=open("res/day_11")
    global machines
    global mem_TT
    machines = dict()
    mem_TT = dict()
    start='svr'
    end='out'
    for line in file:
        [machine,outs]=line.strip().split(":")
        machines[machine]=outs.strip().split(" ")
    print(machines)
    paths = get_paths_all(0,start)
    print("paths_all",paths)
    print("paths_all", mem_TT['svr'])

    mem_TT = {}
    paths_svr_out = get_paths_till(0, 'svr','out')
    print("svr out",paths_svr_out)

    print("svr-fft-dac-out")
    mem_TT = {}
    paths_svr_ftt = get_paths_till(0, 'svr','fft')
    print("svr fft",paths_svr_ftt)

    mem_TT = {}
    paths_fft_dac = get_paths_till(0, 'fft','dac')
    print("ftt dac",paths_fft_dac)

    mem_TT = {}
    paths_dac_out = get_paths_till(0, 'dac','out')
    print("dac out",paths_dac_out)
    print()

    print("svr-dac-fft-out")
    mem_TT = {}
    paths_svr_dac = get_paths_till(0, 'svr','dac')
    print("svr dac",paths_svr_dac)
    mem_TT = {}
    paths_dac_fft = get_paths_till(0, 'dac','fft')
    print("dac fft",paths_dac_fft)
    mem_TT = {}
    paths_fft_out = get_paths_till(0, 'fft','out')
    print("fft out",paths_fft_out)


    print()
    print("svr-fft-dac-out")
    print("svr fft",paths_svr_ftt)
    print("ftt dac",paths_fft_dac)
    print("dac out",paths_dac_out)
    print("svr-fft-dac-out",paths_svr_ftt*paths_fft_dac*paths_dac_out)

    print()
    print("svr-dac-fft-out")
    print("svr dac",paths_svr_dac)
    print("dac fft",paths_dac_fft)
    print("fft out",paths_fft_out)
    print("svr-dac-fft-out",paths_svr_dac*paths_dac_fft*paths_fft_out)
