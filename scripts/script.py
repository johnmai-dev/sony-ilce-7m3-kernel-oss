#!/usr/bin/python
import os,re,sys

#get the system files which are modified
var=os.system("git diff --name-only | grep -v -e '.pc\|patches' > file_m.txt")

#find the .c files
#dump the .c files in file_c.txt and .h in file_h.txt in this case
fp=open("file_m.txt","r")
fp1=open("file_c.txt","w")
fp2=open("file_h.txt","w")
fp3=open("file_h_only.txt","w")
for line in fp:
        if ".c" in line:
                fp1.write(line)
        elif ".h" in line:
                fp2.write(line)
fp.close()
fp1.close()
fp2.close()
fp2=open("file_h.txt","r")
#dump the header name in file_h_only.txt.
for line in fp2:
        fp3.write(os.path.basename(line))
fp2.close()
fp3.close()
fp3=open("file_h_only.txt","r")
for line in fp3:
        line=line.lstrip().rstrip()
        line="grep --include=*.c --exclude-dir=.pc "+line+" -r . >> file_h_c0.txt"
        var1=os.system(line)
fp3.close()
#get the .c files of corresponding .h files.
fp4=open("file_h_c0.txt","r")
fp1=open('file_c.txt','w')
for line in fp4:
        line=line.lstrip().rstrip()
        line=line.split(":")[0].split("./")[1]
fp1.write("%s\n" % line)
fp1.close()
fp4.close()

#replace .c with .o to do a make.
fp1=open("file_c.txt","r")

for line in fp1:
        var2=os.system("sed 's/c$/o/g' file_c.txt > file_o.txt")
fp1.close()

#read the .o files and do a make.
fp4=open("file_o.txt","r")
for line in fp4:
        var3=os.system("make %s" % line )
fp4.close()

