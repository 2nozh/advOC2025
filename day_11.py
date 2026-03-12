import functools
from timeit import default_timer
from frozendict import frozendict


def freezeargs(func):
    """Convert a mutable dictionary into immutable.
    Useful to be compatible with cache
    """

    @functools.wraps(func)
    def wrapped(*args, **kwargs):
        args = (frozendict(arg) if isinstance(arg, dict) else arg for arg in args)
        kwargs = {k: frozendict(v) if isinstance(v, dict) else v for k, v in kwargs.items()}
        return func(*args, **kwargs)
    return wrapped
def remove_machine(start):
    del machines[start]
    for key in machines.keys():
        if start in machines[key]:
            items=machines[key]
            new_items = ['out' if item == start else item for item in items]
            machines[key]=new_items
    print(len(machines))

def get_paths_pt2(path_state_dac,path_state_fft,paths,start):
    if start=='out':
        return paths
    if start=='dac':
        path_state_dac=True
    if start=='fft':
        path_state_fft=True
    if path_state_dac and path_state_fft:
        paths+=mem_TT[start]
        print("all true",mem_TT[start],"appended from",start)
        print(paths)
        return paths
    next=machines[start]
    if len(next)==1 and next[0]=='out':
        if path_state_dac and path_state_fft:
            return paths
        else:
            remove_machine(start)
            return paths
    for next_machine in next:
        path_state_dac_now=path_state_dac
        path_state_fft_now=path_state_fft
        paths=get_paths_pt2(path_state_dac_now,path_state_fft_now,paths,next_machine)
        paths_before = paths
    return paths
def get_paths_all(path_state_dac,path_state_fft,paths,start):
    if start=='dac':
        path_state_dac=True
    if start=='fft':
        path_state_fft=True
    next=machines[start]
    if mem_TT.get(start):
        return mem_TT.get(start)
    if len(next)==1 and next[0]=='out':
        mem_TT[start]=1
        return paths
    for next_machine in next:
        path_state_dac_now=path_state_dac
        path_state_fft_now=path_state_fft
        paths=get_paths_all(path_state_dac_now,path_state_fft_now,paths,next_machine)
        if mem_TT.get(start):
            mem_TT[start]+=mem_TT[next_machine]
        else:
            mem_TT[start]=mem_TT[next_machine]
    return paths
@functools.lru_cache
def get_paths2(path_state_dac,path_state_fft,paths,start):
    if start=='dac':
        path_state_dac=True
    if start=='fft':
        path_state_fft=True
    next=machines[start]
    if len(next)==1 and next[0]=='out':
        if path_state_dac and path_state_fft:
            print(paths)
            paths+=1
        return paths

       # else:
        #    return []
    for next_machine in next:
        path_state_dac_now=path_state_dac
        path_state_fft_now=path_state_fft
        paths=get_paths2(path_state_dac_now,path_state_fft_now,paths,next_machine)
    return paths
def get_paths(machines,path,paths,start):
    path.append(start)
    next=machines[start]
    if len(next)==1 and next[0]=='out':
        path.append(next[0])
        #if 'dac' in path and 'fft' in path:
        paths.append(path)
        #print(path)
        return paths
       # else:
        #    return []
    for next_machine in next:
        path_now=path.copy()
        find_paths=get_paths(machines,path_now,[],next_machine)
        paths.extend(find_paths)
    return paths

if __name__ == '__main__':
    file=open("res/day_11")
    global machines
    global mem_TT
    global mem_TT2
    global mem_state
    machines = dict()
    mem_TT = dict()
    mem_TT2 = dict()
    mem_state=dict()
    start='svr'
    #start = 'you'
    for line in file:
        [machine,outs]=line.strip().split(":")
        machines[machine]=outs.strip().split(" ")
    print(machines)
    t1 = default_timer()
    paths = get_paths_all(False,False,0,start)
    t2 = default_timer()
    print("time",(t2 - t1)*10000000)
    print(mem_TT[start])
    print()
    '''
    print()
    t1 = default_timer()
    paths2 = get_paths2(False, False, 0, start)
    t2 = default_timer()
    print("time",(t2 - t1) * 10000000)
    print(paths2)    
    '''
    print(mem_state)
    t1 = default_timer()
    paths2 = get_paths_pt2(False, False, 0, start)
    t2 = default_timer()
    print("time",(t2 - t1) * 10000000)
    print(paths2)
    print(machines)
    print(mem_state)