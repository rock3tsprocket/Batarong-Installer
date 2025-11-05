import os
import platform

"""Helper script for BatarongOS install script"""

if os.getuid() != 0:
    print("You are not root!")
    exit(1)

with open("/ascii.txt", 'w') as f:
    f.write("""                   $1-:+=+
                  ::-===+
                 -:----+=+
   $2 -=-$1         -:-----=+=+
   $2-==:=$1       -:-+=-:-+=-=+
$2---+****$1     =-+$2%%+$1+=$2%%*$1++++#%%%%##
$2-:-****#$1%%%%#=--++++=++++++#%%#%%%%%%
$2===**+*#$1%%%%+===-========++++==  *++=-:.
 $2=++ -+$1   **+=--:::::::---==+== ::=*+:.:
         ***+==============+===--++$2**=..$1
        ==++++===---======++++==== $2=++-:$1
       ---=======+=+=========+==== :$2=++=$1
       ++++=*##**++++==============:$2-=+=$1
           *#%%%   #***#%%#***+++=+====
           %%%%       %%%%%
          $3*##%%%##    $1 %%%%%
       $3*++*##%%%###   *##****##
      *+-=#%%%%%#### #++*#######
      -:=*###%%%%%%**+-=*##%%####
                   *-:-+*###%%%%#""")
try: os.makedirs("/usr/local/bin")
except FileExistsError:: pass
with open("/usr/local/bin/batarongos-welcome", 'w') as f:
    f.write("""#!/bin/bash
FLAG="$HOME/.batarongos_first_login_done"
if [ ! -f "$FLAG" ]; then
  clear
  cat /ascii.txt
  echo ""
  echo "Welcome to BatarongOS!!!! :D"
  echo "Github: https://github.com/batarong"
  touch "$FLAG"
fi""")

with open(f"{os.getenv('HOME')}/.profile", 'a') as f:
    f.write("\n/usr/local/bin/batarongos-welcome")

os.system("cp -r themes/TWM-fonts /usr/share/fonts") if os.path.exists("themes/TWM-fonts") else print("warning: TWM-fonts not found")
os.system("cp -r themes/TWM-icons /usr/share/icons") if os.path.exists("themes/TWM-icons") else print("warning: TWM-icons not found")
os.system("cp -r themes/TWM-theme /usr/share/themes") if os.path.exists("themes/TWM-theme") else print("warning: TWM-theme not found")

os.chmod("/usr/local/bin/batarongos-welcome", 775)

