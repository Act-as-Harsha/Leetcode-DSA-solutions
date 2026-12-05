class Solution:
    def decryptMessage(self, s: str) -> str:
        ans=[]
        for token in s.split(" "):
            word, k = token.split("#")
            k = int(k)%26
            dec ="".join(chr((ord(c)-97-k)%26+97) for c in word)
            ans.append(dec)
        return " ".join(ans)
            
    
        
