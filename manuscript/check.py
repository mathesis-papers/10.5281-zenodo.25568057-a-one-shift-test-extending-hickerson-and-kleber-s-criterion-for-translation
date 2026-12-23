"""Compare unrestricted polynomial identities and the bounded numerical test."""
from functools import lru_cache
from itertools import combinations_with_replacement, zip_longest

def splits(a):
    # Put the last occurrence on the right to avoid swapping the two sides.
    for mask in range(1, 1 << (len(a)-1)):
        yield tuple(x for i,x in enumerate(a) if (mask >> i)&1), tuple(
            x for i,x in enumerate(a) if not ((mask >> i)&1))

def square(p):
    out = [0]*(2*len(p)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(p):
            out[i+j] += x*y
    return out

@lru_cache(None)
def squares(a):
    if len(a) == 1:
        return {tuple(square((a[0],1)))}
    out = set()
    for left,right in splits(a):
        for p in squares(left):
            for q in squares(right):
                diff = [x-y for x,y in zip_longest(p,q,fillvalue=0)]
                while len(diff)>1 and not diff[-1]:
                    diff.pop()
                out.add(tuple(square(diff)))
    return out

@lru_cache(None)
def values(a,h):
    if len(a) == 1:
        return {a[0]}
    if len(a) > 2**h:
        return set()
    return {abs(x*x-y*y) for l,r in splits(a)
            for x in values(l,h-1) for y in values(r,h-1)}

def compare(a):
    k = len(a)
    h = k//2
    t = 1+(2*(max(a)-min(a)+1))**(2**max(0,h-1))
    b = tuple(t+x-min(a) for x in a)
    symbolic = (0,) in squares(a)
    numeric = k%2 == 0 and 0 in values(b,h)
    if symbolic != numeric:
        raise ArithmeticError((a,symbolic,numeric))
    return symbolic


def classified(a):
    if len(a) % 2:
        return False
    if a[::2] == a[1::2]:
        return True
    if len(a) != 6 or (a[0]+a[-1]) % 2:
        return False
    center = (a[0]+a[-1])//2
    radius = a[-1]-center
    for d in range(1, radius+1):
        u, rem = divmod(radius, 2*d*d)
        if rem or not u or (u-d) % 2:
            continue
        offsets = [(u+d)//2, (u-d)//2, radius]
        if a == tuple(sorted(center+s*x for s in (-1,1) for x in offsets)):
            return True
    return False

def six_numeric(a):
    # At height three, a child has at most four leaves.
    t = 1+(2*(a[-1]-a[0]+1))**4
    b = tuple(t+x-a[0] for x in a)
    def pairs(w,x,y,z):
        return (abs((w*w-x*x)**2-(y*y-z*z)**2),
                abs((w*w-y*y)**2-(x*x-z*z)**2),
                abs((w*w-z*z)**2-(x*x-y*y)**2))
    def triple(x,y,z):
        return {abs((x*x-y*y)**2-z*z),abs((x*x-z*z)**2-y*y),
                abs((y*y-z*z)**2-x*x)}
    for left,right in splits(b):
        if len(left)==3 and triple(*left) & triple(*right):
            return True
        if len(left) in (2,4):
            (x,y),four = sorted((left,right),key=len)
            if abs(x*x-y*y) in pairs(*four):
                return True
    return False

def run_checks():
    for k in range(1,7):
        cases = []
        for a in combinations_with_replacement(range(-2,3),k):
            value = compare(a)
            if value != classified(a):
                raise ArithmeticError(a)
            cases.append(value)
        print("size",k,"multisets",len(cases),"universal",sum(cases))
    total = paired = exceptional = 0
    for rest in combinations_with_replacement(range(21),5):
        a = (0,)+rest
        value = six_numeric(a)
        if value != classified(a):
            raise ArithmeticError(a)
        total += 1
        if value:
            if a[::2] == a[1::2]:
                paired += 1
            else:
                exceptional += 1
    print("normalized sextuples",total,"paired",paired,"other universal",exceptional)
    for a in [(-6,-2,-1,1,2,6),(0,7,8,12,13,20),(-16,-2,0,0,2,16)]:
        if not (classified(a) and compare(a) and six_numeric(a)):
            raise ArithmeticError(a)
    print("Three examples agree, including the repeated center.")
    def pair_square(x,y):
        return square([x*x-y*y,2*(x-y)])
    def four(a,b,c,d):
        return [p-q for p,q in zip(pair_square(a,b),pair_square(c,d))]
    p,q = four(0,5,1,12),four(3,13,18,20)
    if p != [-x for x in q]:
        raise ArithmeticError((p,q))
    print("Hickerson and Kleber (4.2), opposite coefficients",p,q)

if __name__ == "__main__":
    run_checks()
