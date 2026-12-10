import numpy as np
def hole_list(b,T):
    by=np.frombuffer(b.to_bytes((T+8)//8+1,'little'),np.uint8)
    miss=np.unpackbits(~by & 0xFF,bitorder='little')
    idx=np.flatnonzero(miss)
    return idx[idx<=T].tolist()
