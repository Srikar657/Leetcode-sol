class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """
        n=len(chars)
        res=[]
        i=0
        j=0
        while i<len(chars):
            c=1
            j=i+1
            while j<(len(chars)) and chars[i]==chars[j]:
                    c+=1
                    j+=1
            if c == 1:
                res.append(str(chars[i]))
            elif c >9:
                res.append(str(chars[i]))
                for i in str(c):
                    res.append(i)
            else:
                res.extend([str(chars[i]),str(c)])
            i=j
        chars+=res
        for i in range(n):
            chars.pop(0)
