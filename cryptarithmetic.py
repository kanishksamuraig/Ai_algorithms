from itertools import permutations

def cryptarithm(words,result):

    letters=[]
    for word in words+[result]:
        for ch in word:
            if ch not in letters:
                letters.append(ch)

    if len(letters)>10:
        return []
    
    leadingletters=[]
    for word in words+[result]:
        if len(word)>1:
            if word[0] not in leadingletters:
                leadingletters.append(word[0])
    

    digits="0123456789"
    solutions=[]

    for perm in permutations(digits,len(letters)):
        assign={}
        for i,ch in enumerate(letters):
            assign[ch]=perm[i]
        
        bad=False
        for ch in leadingletters:
            if assign[ch]=='0':
                bad=True
                break
        if bad:
            continue
        
        def wordvalue(word):
            string=""
            for ch in word:
                string+=assign[ch]
            return int(string)
        

        total=0
        for word in words:
            total+=wordvalue(word)
        
        if total==wordvalue(result):
            sol={}
            for ch in letters:
                sol[ch]=int(assign[ch])
            print(sol)
            solutions.append(sol)
    return solutions

words=["send","more"]
result="money"

sols=cryptarithm(words,result)
print(f"There are {len(sols)} solutions showing the first one")


