import random
digits=list('1234567890')
random.shuffle(digits)
ans=''.join(digits[:4])

while ans[0]=='0':
    random.shuffle(digits)
    ans=''.join(digits[:4])

n=int(input("要猜幾次:"))

for _ in range(n):
    guess=input().strip()
    if len(guess) != 4 or not guess.isdigit() or len(set(guess)) != 4:
        print("輸入不合法，請重新輸入")
        continue
    
    A=0
    for i in range(4):
        if ans[i]==guess[i]:
            A+=1
    common=0
    for i in guess:
        if i in ans:
            common+=1
    B=common-A
    if(A==4):
        print("success")
        break
    else:
        print(f"{A}A{B}B")
else:
    print(f"the answer is:{ans}")